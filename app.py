
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import numpy as np

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="6G Network Intelligence",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================================================
# LOAD MODEL
# ==================================================

@st.cache_resource
def load_model():
    return joblib.load("6g_latency_model.pkl")

model = load_model()

# ==================================================
# SESSION STATE
# ==================================================

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

if "latest_prediction" not in st.session_state:
    st.session_state.latest_prediction = None

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F4F7FB;
    color: #172B4D;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Hide default Streamlit decoration */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Typography */
h1, h2, h3 {
    color: #142D4E !important;
    font-weight: 700 !important;
}

p, label {
    color: #425466;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #102541, #174C70);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 22px;
    box-shadow: 0 8px 25px rgba(16, 37, 65, 0.12);
}

.hero h1 {
    color: white !important;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #D6E5F3;
    font-size: 15px;
    margin-bottom: 0;
}

.hero-tag {
    color: #65E6CB;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

/* Section headings */
.section-heading {
    color: #142D4E;
    font-size: 22px;
    font-weight: 700;
    margin: 15px 0 5px 0;
}

.section-subtitle {
    color: #718096;
    font-size: 13px;
    margin-bottom: 18px;
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border: 1px solid #E3EAF2;
    border-radius: 14px;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E3EAF2;
    border-radius: 12px;
    padding: 18px;
}

div[data-testid="stMetricLabel"] {
    color: #718096;
}

div[data-testid="stMetricValue"] {
    color: #123B63;
    font-weight: 700;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    border-radius: 9px !important;
    min-height: 43px;
    font-weight: 600;
    border: 1px solid #D5DFEA;
}

/* Primary button */
.stButton > button[data-testid="stBaseButton-primary"] {
    background-color: #087E8B !important;
    color: #FFFFFF !important;
    border: none !important;
}

.stButton > button[data-testid="stBaseButton-primary"]:hover {
    background-color: #066875 !important;
    color: #FFFFFF !important;
}

.stButton > button[data-testid="stBaseButton-primary"]:active {
    background-color: #05545F !important;
    color: #FFFFFF !important;
}

/* Inputs */
.stSlider, .stSelectbox {
    padding-top: 5px;
}

/* Tables */
div[data-testid="stDataFrame"] {
    border: 1px solid #E3EAF2;
    border-radius: 10px;
    overflow: hidden;
}

/* Notices */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Footer */
.custom-footer {
    text-align: center;
    color: #8291A5;
    font-size: 12px;
    padding: 20px 0;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">6G NETWORK INTELLIGENCE</div>
    <h1>📡 Network Performance Predictor</h1>
    <p>
        Explore network conditions, analyze important parameters,
        and estimate network latency using a machine learning model.
    </p>
</div>
""", unsafe_allow_html=True)

st.info(
    "Educational prototype using synthetic data. "
    "Predictions are illustrative and are not real-world "
    "6G network measurements."
)

# ==================================================
# NETWORK CONFIGURATION
# ==================================================

st.markdown(
    '<div class="section-heading">⚙️ Network Configuration</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Adjust the network parameters to estimate latency.</div>',
    unsafe_allow_html=True
)

config_col1, config_col2 = st.columns(2)

with config_col1:
    with st.container(border=True):
        st.markdown("#### 📍 Network Load & Distance")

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

with config_col2:
    with st.container(border=True):
        st.markdown("#### 📶 Signal Conditions")

        signal = st.slider(
            "Signal Strength (dBm)",
            -110.0, -40.0, -80.0, 1.0
        )

        interference = st.slider(
            "Interference Level",
            0.0, 1.0, 0.4, 0.05
        )

        st.caption(
            "Signal strength and interference are illustrative "
            "input parameters for this project."
        )

st.write("")

predict_col1, predict_col2, predict_col3 = st.columns([1, 2, 1])

with predict_col2:
    predict_clicked = st.button(
        "🚀  Predict Network Latency",
        type="primary",
        use_container_width=True
    )

# ==================================================
# PREDICTION LOGIC
# ==================================================

if predict_clicked:

    input_data = pd.DataFrame([{
        "distance_km": distance,
        "connected_users": users,
        "bandwidth_mhz": bandwidth,
        "signal_strength_dbm": signal,
        "interference_level": interference
    }])

    prediction = float(model.predict(input_data)[0])

    st.session_state.latest_prediction = {
        "prediction": prediction,
        "users": users,
        "bandwidth": bandwidth,
        "input_data": input_data
    }

    st.session_state.prediction_history.append({
        "Distance (km)": distance,
        "Connected Users": users,
        "Bandwidth (MHz)": bandwidth,
        "Signal Strength (dBm)": signal,
        "Interference": interference,
        "Predicted Latency (ms)": round(prediction, 2)
    })

# ==================================================
# PREDICTION RESULT
# ==================================================

if st.session_state.latest_prediction is not None:

    result = st.session_state.latest_prediction

    prediction = result["prediction"]
    input_data = result["input_data"]

    st.divider()

    st.markdown(
        '<div class="section-heading">📊 Prediction Results</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Latest network latency estimation</div>',
        unsafe_allow_html=True
    )

    if prediction < 50:
        category = "Low latency"
        st.success("Illustrative category: Low latency")

    elif prediction < 100:
        category = "Moderate latency"
        st.warning("Illustrative category: Moderate latency")

    else:
        category = "High latency"
        st.error("Illustrative category: High latency")

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Predicted Latency",
        f"{prediction:.2f} ms"
    )

    metric2.metric(
        "Connected Users",
        f"{result['users']:,}"
    )

    metric3.metric(
        "Bandwidth",
        f"{result['bandwidth']} MHz"
    )

    st.caption(
        f"Project-defined classification: {category}. "
        "These thresholds are not official 6G standards."
    )

    st.write("")

    chart_col, input_col = st.columns([1.2, 1])

    # Latency chart
    with chart_col:
        with st.container(border=True):
            st.markdown("#### Network Latency")

            fig, ax = plt.subplots(figsize=(6, 3.5))

            ax.bar(
                ["Predicted latency"],
                [prediction],
                width=0.45
            )

            ax.set_ylabel("Latency (ms)")
            ax.set_ylim(0, max(100, prediction * 1.25))
            ax.set_title("Predicted Network Latency")
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.grid(axis="y", alpha=0.2)

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

    # Input summary
    with input_col:
        with st.container(border=True):
            st.markdown("#### Input Parameters")

            display_input = input_data.rename(columns={
                "distance_km": "Distance (km)",
                "connected_users": "Connected Users",
                "bandwidth_mhz": "Bandwidth (MHz)",
                "signal_strength_dbm": "Signal Strength (dBm)",
                "interference_level": "Interference"
            })

            st.dataframe(
                display_input.T.rename(columns={0: "Value"}),
                use_container_width=True
            )

# ==================================================
# FEATURE IMPORTANCE
# ==================================================

st.divider()

st.markdown(
    '<div class="section-heading">🔍 Model Insights</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Understand which input features contribute most to the trained Random Forest model.</div>',
    unsafe_allow_html=True
)

feature_names = {
    "distance_km": "Distance",
    "connected_users": "Connected Users",
    "bandwidth_mhz": "Bandwidth",
    "signal_strength_dbm": "Signal Strength",
    "interference_level": "Interference"
}

importance_df = pd.DataFrame({
    "Feature": [
        feature_names.get(name, name)
        for name in model.feature_names_in_
    ],
    "Importance": model.feature_importances_
}).sort_values(
    "Importance",
    ascending=True
)

with st.container(border=True):

    fig, ax = plt.subplots(figsize=(9, 4))

    ax.barh(
        importance_df["Feature"],
        importance_df["Importance"]
    )

    ax.set_xlabel("Importance Score")
    ax.set_title("Random Forest Feature Importance")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", alpha=0.2)

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.caption(
        "Feature importance reflects the model's learned "
        "splits on this synthetic dataset. It does not establish "
        "causal relationships."
    )

# ==================================================
# PREDICTION HISTORY
# ==================================================

st.divider()

st.markdown(
    '<div class="section-heading">📜 Prediction History</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Review and export predictions from this browser session.</div>',
    unsafe_allow_html=True
)

if st.session_state.prediction_history:

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    with st.container(border=True):
        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        csv = history_df.to_csv(index=False).encode("utf-8")

        download_col, clear_col = st.columns(2)

        with download_col:
            st.download_button(
                "⬇️ Download CSV",
                data=csv,
                file_name="6g_prediction_history.csv",
                mime="text/csv",
                use_container_width=True
            )

        with clear_col:
            if st.button(
                "🗑️ Clear History",
                use_container_width=True
            ):
                st.session_state.prediction_history = []
                st.session_state.latest_prediction = None
                st.rerun()

else:

    st.info(
        "No predictions yet. Configure your network parameters "
        "and click Predict Network Latency."
    )

# ==================================================
# MODEL INFORMATION
# ==================================================

st.divider()

st.markdown(
    '<div class="section-heading">🧠 Model Information</div>',
    unsafe_allow_html=True
)

info1, info2, info3 = st.columns(3)

info1.metric("Algorithm", "Random Forest")
info2.metric("Training Records", "3,000")
info3.metric("Test R²", "0.9984")

st.caption(
    "The evaluation score measures performance on a synthetic "
    "dataset generated using illustrative mathematical formulas. "
    "It does not demonstrate real-world 6G prediction accuracy."
)

st.markdown("""
<div class="custom-footer">
    Independent Educational Project · Python · Scikit-learn · Streamlit
    <br>
    Not affiliated with or endorsed by NVIDIA.
</div>
""", unsafe_allow_html=True)
