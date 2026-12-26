
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import numpy as np

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="6G Network Predictor",
    page_icon="📡",
    layout="wide"
)

# --------------------------------------------------
# LOAD TRAINED MODEL
# --------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load("6g_latency_model.pkl")

model = load_model()

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

if "latest_prediction" not in st.session_state:
    st.session_state.latest_prediction = None

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    padding-top: 2rem;
}
h1 {
    color: #163a63;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📡 AI-Powered 6G Network Performance Predictor")

st.caption(
    "Machine Learning | Network Analytics | Latency Prediction"
)

st.info(
    "Educational prototype using synthetic data. "
    "Predictions are not real-world 6G measurements."
)

st.divider()

# --------------------------------------------------
# NETWORK CONFIGURATION
# --------------------------------------------------

st.subheader("⚙️ Network Configuration")

col1, col2 = st.columns(2)

with col1:

    distance = st.slider(
        "Distance (km)",
        0.1, 5.0, 2.5, 0.1
    )

    users = st.slider(
        "Connected Users",
        10, 1000, 300, 10
    )

    bandwidth = st.selectbox(
        "Bandwidth (MHz)",
        [20, 40, 80, 100, 200, 400],
        index=3
    )

with col2:

    signal = st.slider(
        "Signal Strength (dBm)",
        -110.0, -40.0, -80.0, 1.0
    )

    interference = st.slider(
        "Interference Level",
        0.0, 1.0, 0.4, 0.05
    )

# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

if st.button(
    "🚀 Predict Network Latency",
    type="primary"
):

    input_data = pd.DataFrame([{
        "distance_km": distance,
        "connected_users": users,
        "bandwidth_mhz": bandwidth,
        "signal_strength_dbm": signal,
        "interference_level": interference
    }])

    prediction = float(model.predict(input_data)[0])

    # Save latest prediction
    st.session_state.latest_prediction = {
        "prediction": prediction,
        "users": users,
        "bandwidth": bandwidth,
        "input_data": input_data
    }

    # Save prediction history
    st.session_state.prediction_history.append({
        "Distance (km)": distance,
        "Connected Users": users,
        "Bandwidth (MHz)": bandwidth,
        "Signal Strength (dBm)": signal,
        "Interference": interference,
        "Predicted Latency (ms)": round(prediction, 2)
    })

# --------------------------------------------------
# PREDICTION DASHBOARD
# --------------------------------------------------

if st.session_state.latest_prediction is not None:

    result = st.session_state.latest_prediction

    prediction = result["prediction"]
    users = result["users"]
    bandwidth = result["bandwidth"]
    input_data = result["input_data"]

    st.divider()
    st.subheader("📊 Prediction Dashboard")

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Predicted Latency",
        f"{prediction:.2f} ms"
    )

    metric2.metric(
        "Connected Users",
        f"{users:,}"
    )

    metric3.metric(
        "Bandwidth",
        f"{bandwidth} MHz"
    )

    # Illustrative latency categories
    if prediction < 50:

        st.success(
            "Illustrative category: Low latency"
        )

    elif prediction < 100:

        st.warning(
            "Illustrative category: Moderate latency"
        )

    else:

        st.error(
            "Illustrative category: High latency"
        )

    st.caption(
        "Categories use project-defined thresholds, "
        "not official 6G performance standards."
    )

    chart_col1, chart_col2 = st.columns(2)

    # Latency chart
    with chart_col1:

        st.markdown("#### Predicted Latency")

        fig, ax = plt.subplots(figsize=(6, 4))

        ax.bar(
            ["Predicted"],
            [prediction]
        )

        ax.set_ylabel("Latency (ms)")
        ax.set_ylim(0, max(100, prediction * 1.2))
        ax.set_title("Network Latency")

        st.pyplot(fig)
        plt.close(fig)

    # Input parameters
    with chart_col2:

        st.markdown("#### Input Parameters")

        st.dataframe(
            input_data,
            use_container_width=True
        )

# --------------------------------------------------
# FEATURE IMPORTANCE
# --------------------------------------------------

st.divider()
st.subheader("🔍 Model Feature Importance")

importance_df = pd.DataFrame({
    "Feature": model.feature_names_in_,
    "Importance": model.feature_importances_
}).sort_values(
    "Importance",
    ascending=False
)

fig, ax = plt.subplots(figsize=(9, 4))

ax.barh(
    importance_df["Feature"],
    importance_df["Importance"]
)

ax.invert_yaxis()
ax.set_xlabel("Importance Score")
ax.set_title("Random Forest Feature Importance")

st.pyplot(fig)
plt.close(fig)

# --------------------------------------------------
# PREDICTION HISTORY
# --------------------------------------------------

st.divider()
st.subheader("📜 Prediction History")

if st.session_state.prediction_history:

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    csv = history_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Prediction History",
        data=csv,
        file_name="6g_prediction_history.csv",
        mime="text/csv"
    )

    if st.button("Clear Prediction History"):

        st.session_state.prediction_history = []
        st.session_state.latest_prediction = None

        st.rerun()

else:

    st.info(
        "No predictions yet. Enter network parameters "
        "and click Predict."
    )

# --------------------------------------------------
# MODEL INFORMATION
# --------------------------------------------------

st.divider()

st.markdown("### 🧠 Model Information")

info1, info2, info3 = st.columns(3)

info1.metric(
    "Algorithm",
    "Random Forest"
)

info2.metric(
    "Training Records",
    "3,000"
)

info3.metric(
    "Test R²",
    "0.9984"
)

st.caption(
    "Independent educational project | "
    "Python | Scikit-learn | Streamlit"
)

st.caption(
    "Note: The model was trained on synthetic data. "
    "Its evaluation score does not establish real-world "
    "6G network prediction accuracy."
)
