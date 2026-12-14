# Arduino Temperature Sensor & Data Analysis

## Overview

This project simulates a temperature monitoring system using an Arduino Uno and a TMP36 temperature sensor in Tinkercad Circuits.

Temperature readings are collected through the Arduino, exported as CSV data, and analysed using Python. The data is then visualised using Matplotlib.

## Technologies Used

- Arduino Uno
- TMP36 temperature sensor
- Arduino C-style programming
- Tinkercad Circuits
- Python
- Pandas
- Matplotlib

## Project Workflow

1. Built a simulated temperature sensor circuit using an Arduino Uno and TMP36 in Tinkercad.
2. Programmed the Arduino to read analogue sensor values and convert them into temperature readings in Celsius.
3. Collected temperature readings and stored them in a CSV file.
4. Used Python and Pandas to analyse the collected data.
5. Used Matplotlib to generate a temperature-versus-time graph.

## Data Analysis

The dataset contains 38 temperature readings.

| Metric | Result |
|---|---:|
| Average temperature | 74.20 °C |
| Minimum temperature | 24.78 °C |
| Maximum temperature | 124.98 °C |
| Total readings | 38 |
![Temperature Readings Over Time](temperature_plot.png)

The graph illustrates changes in temperature over time. The step-like pattern reflects manually adjusted temperature settings in the Tinkercad simulation.

## Project Files

- `analyze.py` – Python script for data analysis and visualisation.
- `temp.csv` – Collected temperature readings.
- `temperature_plot.png` – Generated temperature graph.

## Running the Project

Install the required Python libraries:

```bash
python3 -m pip install pandas matplotlib
```

Run the analysis script:

```bash
python3 analyze.py
```

## Key Learnings

- Analogue sensor readings and voltage conversion.
- Microcontroller-based data collection.
- CSV data handling.
- Data analysis using Pandas.
- Data visualisation using Matplotlib.
- Connecting embedded systems with software-based analysis.

*Note: This project was developed using a Tinkercad simulation. No physical hardware was used.*