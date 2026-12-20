# EEG-Based Cognitive Activity Analysis System

## Overview

The **EEG-Based Cognitive Activity Analysis System** is a Python-based project developed to collect, process, and analyze EEG signals to study variations in brain activity during different cognitive and recreational activities.

The project uses the **NeuroSky MindWave EEG headset** to capture real-time brainwave measurements from participants while they perform four activities:

- Reading
- Chess
- Song Listening
- Reel Watching

The collected EEG data is processed and analyzed to compare attention, relaxation, and cognitive engagement across different activities.

## Objectives

- Collect real-time EEG measurements using the NeuroSky MindWave headset.
- Extract attention, meditation, and brainwave power metrics.
- Analyze cognitive responses across different activities.
- Compare participant-wise and activity-wise EEG patterns.
- Generate visualizations to understand variations in brain activity.

## Technologies Used

- **Programming Language:** Python
- **EEG Hardware:** NeuroSky MindWave
- **Data Processing:** Pandas, NumPy
- **Data Visualization:** Matplotlib
- **Data Format:** CSV
- **Communication:** Python Socket Programming

## EEG Features Extracted

The system records and analyzes the following EEG-derived metrics:

| Feature | Description |
|---|---|
| Attention | Attention-level measurement provided by the headset |
| Meditation | Meditation-level measurement provided by the headset |
| Delta | Delta brainwave power |
| Theta | Theta brainwave power |
| Alpha | Low Alpha and High Alpha power |
| Beta | Low Beta and High Beta power |
| Gamma | Low Gamma and High Gamma power |
| Signal | EEG signal-quality indicator |

## Project Workflow

### 1. EEG Data Collection

- Connected the NeuroSky MindWave headset to collect real-time EEG measurements.
- Recorded data while participants performed Reading, Chess, Song Listening, and Reel Watching activities.
- Captured timestamps, attention, meditation, signal quality, and brainwave power values.

### 2. Data Acquisition and CSV Storage

- Developed a Python script using socket communication to receive EEG data.
- Connected to the local EEG data service.
- Received EEG measurements in JSON format.
- Extracted relevant fields and stored the measurements in timestamped CSV files.

### 3. Data Processing and Feature Extraction

- Processed and cleaned the collected EEG datasets.
- Extracted Attention, Meditation, Delta, Theta, Alpha, and Beta measurements.
- Calculated average brainwave activity for each participant and activity.
- Organized the extracted information for comparative analysis.

### 4. Statistical Analysis and Visualization

- Compared EEG measurements across the four activities.
- Analyzed participant-specific cognitive patterns.
- Generated comparative charts for Attention, Meditation, and brainwave frequency bands.
- Examined variations in focus, relaxation, and mental engagement.

## Results and Observations

The analysis revealed the following patterns in the collected dataset:

- **Reading and Chess:** Showed comparatively higher attention and beta activity, indicating stronger focus and mental engagement.
- **Song Listening:** Showed higher alpha and meditation levels, reflecting a more relaxed mental state.
- **Reel Watching:** Showed comparatively lower attention and more passive cognitive engagement.
- **Participant-wise Analysis:** Revealed differences in attention, relaxation, and cognitive responses across individuals.

These observations are based on the collected dataset and should not be interpreted as clinical or medical conclusions.

## Project Structure

A suggested repository organization:

```text
EEG-Cognitive-Activity-Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── scripts/
│   ├── eeg_data_collection.py
│   └── eeg_analysis.py
│
├── visualizations/
│
├── README.md
└── requirements.txt
```

*Adjust the filenames and folders to match your actual GitHub repository.*

## Requirements

Install the Python libraries used for data analysis and visualization:

```bash
pip install pandas numpy matplotlib
```

The data acquisition script also uses Python's built-in `socket`, `json`, `csv`, and `datetime` modules.

## Running the Project

### Step 1: Connect the EEG Headset

Connect the NeuroSky MindWave headset and ensure its local data service is running.

### Step 2: Start Data Collection

Run the EEG acquisition script:

```bash
python scripts/eeg_data_collection.py
```

The script connects to the local EEG data service and stores incoming measurements in a CSV file.

### Step 3: Analyze the Collected Data

Run the analysis script:

```bash
python scripts/eeg_analysis.py
```

### Step 4: View the Results

Examine the generated statistical summaries and comparative visualizations to understand activity-wise and participant-wise EEG variations.

*The execution commands and filenames should be adjusted to match the actual scripts in the repository.*

## Applications

- Exploratory analysis of EEG signals.
- Comparison of brainwave measurements across different activities.
- Participant-wise cognitive activity analysis.
- Visualization of attention, meditation, and brainwave patterns.
- Academic research and educational experimentation in EEG signal analysis.

## Limitations

- Results depend on the quality and consistency of EEG data collected by the headset.
- EEG measurements can vary across participants and recording conditions.
- Attention and meditation values are device-provided estimates, not clinical measurements.
- The observations are exploratory and do not establish medical or psychological diagnoses.

## Acknowledgement

This project was developed as part of the Summer Internship at the **University of Wollongong (UOW) India**, under the guidance of **Dr. Kiran Trivedi**.

The project provided practical experience in EEG data acquisition, Python programming, feature extraction, statistical analysis, and data visualization.
