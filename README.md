# AI-Powered 6G Network Performance Predictor

An independent AI/ML project exploring wireless network performance analysis and latency prediction using Python, Machine Learning, and 6G-inspired network simulations.

## Overview

Future wireless communication networks are expected to support massive connectivity, low latency, and intelligent network management.

This project explores how Machine Learning can help analyze network conditions and predict network latency based on different wireless network parameters.

The initial implementation uses a synthetically generated dataset. Future development will explore more realistic wireless communication simulations and NVIDIA technologies.

## Project Objectives

- Understand wireless network performance parameters.
- Generate and analyze network simulation data.
- Investigate relationships between network conditions and latency.
- Develop machine learning models for latency prediction.
- Evaluate and compare regression algorithms.
- Explore NVIDIA technologies relevant to AI-native wireless communications.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical computations |
| Pandas | Data processing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning (planned) |
| Kaggle | Notebook development environment |
| GitHub | Version control and documentation |

## Dataset Description

The initial dataset contains 3,000 synthetically generated network observations.

### Input Features

| Feature | Description |
|---|---|
| distance_km | Distance between the device and network tower |
| connected_users | Number of connected devices |
| bandwidth_mhz | Available network bandwidth |
| signal_strength_dbm | Received signal strength |
| interference_level | Simulated interference score |

### Prediction Target

`latency_ms` — Simulated network latency measured in milliseconds.

**Dataset Disclaimer:** The current dataset is synthetically generated using illustrative mathematical formulas. It is not measured 6G network data and does not represent a validated physical model of a real wireless network.

## Project Development Progress

### Day 1 — Dataset Generation and Exploratory Data Analysis

Completed:

- Generated 3,000 synthetic network observations.
- Created a structured dataset using Pandas.
- Inspected dataset dimensions and data types.
- Checked missing values and duplicate records.
- Calculated descriptive statistics.
- Analyzed latency distribution.
- Visualized relationships between connected users and latency.
- Created a correlation heatmap.

### Upcoming Development

**Day 2 — Machine Learning Fundamentals**
- Supervised learning and regression.
- Feature selection and target variables.
- Training and testing datasets.
- Linear Regression.

**Day 3 — Model Development**
- Model training using Scikit-learn.
- Latency predictions.
- MAE, MSE, RMSE and R² evaluation.

**Day 4 — Model Improvement**
- Random Forest Regression.
- Model comparison.
- Feature importance.
- Overfitting and underfitting.

**Day 5 — Interactive Application**
- Build a Streamlit dashboard.
- Accept network parameters as inputs.
- Display predicted latency.
- Visualize prediction results.

**Day 6 — NVIDIA Technology Exploration**
- Explore NVIDIA Sionna.
- Understand wireless communication simulation.
- Investigate more realistic network data generation.

**Day 7 — Documentation and Publishing**
- Finalize project documentation.
- Organize GitHub repository.
- Publish the Kaggle notebook.
- Prepare a project demonstration.

## Repository Structure

```text
6G-Network-Performance-Predictor/
│
├── AI-Powered-6G-Network-Performance-Predictor.ipynb
├── README.md
├── LICENSE
│
└── (Additional files will be added during development)
```

## NVIDIA Resources

This project is independently developed and inspired by topics explored through the NVIDIA 6G Developer Program.

- [NVIDIA 6G Developer Program](https://developer.nvidia.com/6g-program)
- [NVIDIA Sionna Documentation](https://nvlabs.github.io/sionna/)

## Author

**Deepthi Kolipaka**

B.Tech — Computer Science and Engineering (AI & ML)

## Disclaimer

This is an independent educational and research-oriented project. It is not an official NVIDIA project and is not endorsed, sponsored, or developed in collaboration with NVIDIA.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
