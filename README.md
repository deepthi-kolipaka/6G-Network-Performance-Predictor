# 📡 AI-Powered 6G Network Performance Predictor

An interactive machine learning application that predicts network latency based on network configuration parameters using a Random Forest Regression model.

The project explores how machine learning can be applied to network performance analysis in next-generation wireless communication systems.

**This is an independent educational project inspired by 6G networking concepts. It is not an official NVIDIA project or an NVIDIA-endorsed solution.**

<p align="center">
  <a href="https://6g-network-performance-predictor.streamlit.app/"><strong>🚀 Live Demo</strong></a>
  &nbsp; | &nbsp;
  <a href="https://github.com/deepthi-kolipaka/6G-Network-Performance-Predictor"><strong>📂 GitHub Repository</strong></a>
</p>

---

## 📌 Project Overview

Network latency is an important metric for evaluating communication network performance. This project demonstrates how machine learning can estimate latency using different network configuration parameters.

Users can adjust network parameters through an interactive Streamlit dashboard and receive predicted latency values.

The application also provides:
- Network configuration controls.
- Real-time model predictions.
- Illustrative latency categories.
- Random Forest feature importance visualization.
- Prediction history.
- CSV export functionality.

**Note:** The model is trained on synthetic data generated using illustrative mathematical formulas. Its predictions are experimental and do not represent actual 6G network measurements.

## 🎯 Objectives

- Generate and analyze a synthetic network performance dataset.
- Explore relationships between network parameters and latency.
- Implement and compare regression algorithms.
- Evaluate model performance using standard regression metrics.
- Develop an interactive dashboard for latency prediction.
- Demonstrate a basic machine learning workflow for network performance analysis.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib |
| Machine Learning | Scikit-learn |
| Model | Random Forest Regressor |
| Model Serialization | Joblib |
| Interactive Dashboard | Streamlit |
| Development Environment | Kaggle Notebook, VS Code |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## 📊 Dataset Description

The project uses a synthetically generated dataset containing **3,000 records**.

### Input Features

| Feature | Description |
|---|---|
| `distance_km` | Distance between network endpoints in kilometers |
| `connected_users` | Number of connected users |
| `bandwidth_mhz` | Available network bandwidth |
| `signal_strength_dbm` | Signal strength in dBm |
| `interference_level` | Illustrative interference value between 0 and 1 |

### Target Variable

- `latency_ms` – Estimated network latency in milliseconds.

The dataset is generated using mathematical relationships between network parameters, with random noise added to simulate variation.

Because the dataset is synthetic, the model learns the assumptions built into those formulas rather than validated real-world network behavior.

## 🤖 Machine Learning Workflow

The project follows these steps:

1. Synthetic dataset generation.
2. Data exploration and preprocessing.
3. Exploratory Data Analysis (EDA).
4. Training and testing data split (80:20).
5. Linear Regression model implementation.
6. Random Forest Regression implementation.
7. Model evaluation and comparison.
8. Cross-validation.
9. Feature importance analysis.
10. Model serialization using Joblib.
11. Streamlit dashboard development and deployment.

## 📈 Model Performance

Two regression algorithms were implemented and evaluated.

| Evaluation Metric | Linear Regression | Random Forest |
|---|---:|---:|
| MAE | 47.47 | 2.90 |
| MSE | 4152.73 | 13.75 |
| RMSE | 64.44 | 3.71 |
| R² Score | 0.5098 | 0.9984 |

### Best Performing Model

**Random Forest Regressor**

Configuration:
- Number of estimators: 100
- Maximum depth: 15
- Random state: 42

The Random Forest model achieved a higher R² score on the held-out test dataset than Linear Regression.

Five-fold cross-validation produced:
- Mean R²: 0.99836
- Standard deviation: 0.00013

**Important interpretation:** These high scores reflect how effectively the model learns the synthetic data-generation formulas. They should not be interpreted as evidence of real-world 6G network prediction accuracy.

## 🖥️ Interactive Dashboard

The application is built using Streamlit.

### Dashboard Features

**1. Network Configuration**

Users can adjust:
- Distance
- Connected users
- Bandwidth
- Signal strength
- Interference level

**2. Latency Prediction**

The trained Random Forest model generates a latency estimate based on the selected inputs.

**3. Latency Classification**

Predictions are grouped into illustrative categories:
- Low latency: Below 50 ms
- Moderate latency: 50–100 ms
- High latency: 100 ms and above

These are project-defined demonstration thresholds, not official 6G standards.

**4. Feature Importance**

Visualizes the relative importance of input features according to the trained Random Forest model.

**5. Prediction History**

Displays previous predictions during the current Streamlit session.

**6. CSV Export**

Allows users to download their prediction history as a CSV file.

## 🏗️ Project Architecture

```text
                  Network Configuration
                           |
                           v
                  Streamlit Dashboard
                           |
                           v
                    Input Processing
                           |
                           v
                Trained Random Forest Model
                           |
                           v
                   Latency Prediction
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
        Prediction     Feature       Prediction
         Results      Importance      History
             |                           |
             v                           v
       Visualization                 CSV Export
```

## 📁 Repository Structure

```text
6G-Network-Performance-Predictor/
│
├── ai-powered-6g-network-performance-predictor.ipynb
│
├── 6g_latency_model.pkl
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
└── LICENSE
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.13
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/deepthi-kolipaka/6G-Network-Performance-Predictor.git
```

### 2. Navigate to the Project Directory

```bash
cd 6G-Network-Performance-Predictor
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```powershell
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 🌐 Live Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:**  
https://6g-network-performance-predictor.streamlit.app/

## ⚠️ Limitations

- The dataset is synthetically generated and does not contain real network measurements.
- Model performance reflects the mathematical assumptions used during dataset generation.
- The application does not connect to actual 5G or 6G infrastructure.
- Latency categories are illustrative and not based on official telecommunications standards.
- Prediction history is session-based and is not permanently stored in a database.
- The model requires evaluation against realistic network datasets before any practical deployment.

## 🚀 Future Improvements

- Explore more advanced regression algorithms.
- Integrate SHAP for explainable machine learning.
- Investigate more realistic network simulation datasets.
- Explore network optimization and resource allocation.
- Compare model performance under different synthetic scenarios.
- Investigate real-world network datasets when available.

## 👩‍💻 Author

**Deepthi Kolipaka**

B.Tech – Computer Science and Engineering (AI & ML)

- GitHub: https://github.com/deepthi-kolipaka
- Project Repository: https://github.com/deepthi-kolipaka/6G-Network-Performance-Predictor

## 📜 License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

⭐ If you find this project interesting, consider starring the repository!

**Disclaimer:** This project is an independent educational implementation. It is not affiliated with, sponsored by, or endorsed by NVIDIA or any telecommunications standards organization.