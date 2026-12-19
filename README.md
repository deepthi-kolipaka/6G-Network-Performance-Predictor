# AI-Powered 6G Network Performance Predictor

An AI/ML project exploring wireless network performance prediction through machine learning and 6G-inspired network simulations.

## About the Project

This project explores how Machine Learning can be applied to wireless network performance analysis, particularly latency prediction.

The goal is to develop a model that predicts network latency using parameters such as distance, bandwidth, signal strength, connected users, and interference.

**Note:** The initial dataset is synthetically generated for educational and experimental purposes. It does not represent measured real-world 6G network data.

## Objectives

- Explore wireless network performance parameters.
- Generate and analyze synthetic network data.
- Understand relationships between network conditions and latency.
- Develop machine learning models for latency prediction.
- Explore NVIDIA technologies relevant to AI-native wireless communications.

## Technology Stack

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn (planned)

## Dataset Description

The initial dataset contains 3,000 simulated observations.

| Feature | Description |
|---|---|
| distance_km | Distance between device and tower |
| connected_users | Number of connected devices |
| bandwidth_mhz | Available bandwidth |
| signal_strength_dbm | Received signal strength |
| interference_level | Simulated interference score |
| latency_ms | Simulated network latency (target) |

## Project Progress

### Day 1 — Data Generation and Exploratory Data Analysis

- Generated 3,000 synthetic network observations.
- Created a Pandas DataFrame.
- Inspected data types and dataset dimensions.
- Checked missing values and duplicates.
- Calculated statistical summaries.
- Visualized latency distribution.
- Analyzed network parameter relationships.

### Upcoming Work

- Linear Regression model.
- Model training and testing.
- Performance evaluation.
- Random Forest comparison.
- Interactive prediction dashboard.
- NVIDIA Sionna exploration.

## Project Structure

```text
6G-Network-Performance-Predictor/
│
├── AI-Powered-6G-Network-Performance-Predictor.ipynb
├── 6g_network_dataset.csv
├── README.md
└── LICENSE
```

## NVIDIA Technology Exploration

This project is inspired by the NVIDIA 6G Developer Program.

Resources:
- [NVIDIA 6G Developer Program](https://developer.nvidia.com/6g-program)
- [NVIDIA Sionna](https://nvlabs.github.io/sionna/)

## Disclaimer

This is an independent educational project inspired by 6G technologies. It is not an official NVIDIA project, endorsement, or collaboration.

## Author

Deepthi Kolipaka

## License

MIT License (if a LICENSE file is included).
