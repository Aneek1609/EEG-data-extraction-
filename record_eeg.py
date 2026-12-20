"""
Record NeuroSky (MindWave / TGAM) EEG data to CSV using the ThinkGear serial protocol.

Setup:
    pip install pyserial

Pair the headset over Bluetooth first, then find its serial port:
    Windows: Device Manager > Ports (COM & LPT), e.g. COM5
    Mac:     ls /dev/tty.*   (e.g. /dev/tty.MindWaveMobile-SerialPo)
    Linux:   /dev/rfcomm0  (after: sudo rfcomm bind 0 <headset MAC address>)

Usage:
    python record_eeg.py --port COM5 --name yatri_reel --seconds 180
    python record_eeg.py --port /dev/tty.MindWaveMobile-SerialPo --name pari_chess

Output CSV columns (same as your existing files):
    timestamp, signal, attention, meditation, delta, theta,
    lowAlpha, highAlpha, lowBeta, highBeta, lowGamma, midGamma

Note: signal = 0 means good contact, 200 means no contact.
"""
import argparse
import csv
import time
from datetime import datetime

import serial

BAUD = 57600  # MindWave Mobile default
BAND_NAMES = ["delta", "theta", "lowAlpha", "highAlpha",
              "lowBeta", "highBeta", "lowGamma", "midGamma"]


def read_packets(ser):
    """Yield payload bytes of each valid ThinkGear packet."""
    while True:
        # look for two sync bytes 0xAA 0xAA
        if ser.read(1) != b"\xaa":
            continue
        if ser.read(1) != b"\xaa":
            continue

        # packet length (must be < 170)
        plen = ser.read(1)
        if not plen:
            continue
        plen = plen[0]
        while plen == 0xAA:  # extra sync byte
            plen = ser.read(1)[0]
        if plen > 169:
            continue

        payload = ser.read(plen)
        chk = ser.read(1)
        if len(payload) != plen or not chk:
            continue

        # checksum = inverted lowest 8 bits of the sum of payload bytes
        if (~sum(payload)) & 0xFF != chk[0]:
            continue

        yield payload


def parse_payload(payload):
    """Return a dict of whatever values this payload contains."""
    out = {}
    i = 0
    while i < len(payload):
        while i < len(payload) and payload[i] == 0x55:  # excode, skip
            i += 1
        if i >= len(payload):
            break

        code = payload[i]
        i += 1

        if code >= 0x80:  # multi-byte value
            vlen = payload[i]
            i += 1
            value = payload[i:i + vlen]
            i += vlen

            if code == 0x83 and vlen == 24:  # EEG band powers, 8 x 3 bytes
                for k, name in enumerate(BAND_NAMES):
                    b = value[k * 3:k * 3 + 3]
                    out[name] = (b[0] << 16) | (b[1] << 8) | b[2]
            # 0x80 = raw wave (512 Hz), ignored here; add if you need raw data
        else:  # single-byte value
            value = payload[i]
            i += 1
            if code == 0x02:
                out["signal"] = value
            elif code == 0x04:
                out["attention"] = value
            elif code == 0x05:
                out["meditation"] = value
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", required=True, help="Serial port, e.g. COM5 or /dev/rfcomm0")
    ap.add_argument("--name", default="eeg_recording", help="Output file name (without .csv)")
    ap.add_argument("--seconds", type=int, default=180, help="Recording length in seconds")
    ap.add_argument("--baud", type=int, default=BAUD)
    args = ap.parse_args()

    columns = ["timestamp", "signal", "attention", "meditation"] + BAND_NAMES
    ser = serial.Serial(args.port, args.baud, timeout=1)
    print(f"Connected to {args.port}. Recording {args.seconds}s -> {args.name}.csv")

    state = {"signal": 200, "attention": "", "meditation": ""}
    start = time.time()
    rows = 0

    with open(f"{args.name}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(columns)

        try:
            for payload in read_packets(ser):
                data = parse_payload(payload)

                # keep latest slow values
                for k in ("signal", "attention", "meditation"):
                    if k in data:
                        state[k] = data[k]

                # a band-power packet arrives about once per second: write one row
                if "delta" in data:
                    row = [datetime.now().isoformat(timespec="seconds"),
                           state["signal"], state["attention"], state["meditation"]]
                    row += [data[b] for b in BAND_NAMES]
                    writer.writerow(row)
                    f.flush()
                    rows += 1
                    print(f"\r{rows:4d} rows | signal={state['signal']} "
                          f"att={state['attention']} med={state['meditation']}", end="")

                if time.time() - start >= args.seconds:
                    break
        except KeyboardInterrupt:
            print("\nStopped early.")
        finally:
            ser.close()

    print(f"\nSaved {rows} rows to {args.name}.csv")


if __name__ == "__main__":
    main()
