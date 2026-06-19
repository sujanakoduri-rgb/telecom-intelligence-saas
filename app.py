import streamlit as st
import pandas as pd
import joblib
from datetime import datetime
import time

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Telecom Intelligence SaaS",
    page_icon="📡",
    layout="wide"
)

# =========================
# GOOGLE FONT
# =========================
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Tangerine:wght@400;700&display=swap" rel="stylesheet">
""", unsafe_allow_html=True)

# =========================
# UI STYLING
# =========================
st.markdown("""
<style>

.main {
    background: radial-gradient(circle at top, #0f172a, #0b0f19);
}

html, body, [class*="css"] {
    font-family: 'Tangerine', cursive;
}

.stButton>button {
    background: linear-gradient(90deg,#4F46E5,#6366F1);
    border-radius: 12px;
    color: white;
    font-weight: bold;
    transition: 0.3s ease-in-out;
}

.stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0px 0px 15px rgba(99,102,241,0.5);
}

.loading-text {
    font-size: 26px;
    color: #93c5fd;
    text-align: center;
    animation: pulse 1.5s infinite;
}

@keyframes pulse {
    0% {opacity: 0.3;}
    50% {opacity: 1;}
    100% {opacity: 0.3;}
}

</style>
""", unsafe_allow_html=True)

# =========================
# LOAD MODELS
# =========================
call_model = joblib.load("models/drop_call_model.pkl")
qos_model = joblib.load("models/qos_model.pkl")
qos_scaler = joblib.load("models/qos_scaler.pkl")
qos_encoders = joblib.load("models/qos_label_encoders.pkl")

operator_freq = joblib.load("models/operator_freq.pkl")
state_freq = joblib.load("models/state_freq.pkl")
op_net_freq = joblib.load("models/op_net_freq.pkl")

# =========================
# HEADER
# =========================
st.title("📡 Telecom Intelligence SaaS")
st.caption("AI-powered Call Drop & QoS Prediction Dashboard")

option = st.sidebar.radio(
    "Navigation",
    ["📞 Call Drop Prediction", "📶 QoS Prediction"]
)

# =========================
# LOADING ANIMATION
# =========================
def fake_loading():
    steps = [
        "📡 Collecting network signals...",
        "🧠 Running AI model...",
        "📊 Analyzing data patterns...",
        "📶 Computing prediction...",
        "✨ Finalizing results..."
    ]

    box = st.empty()
    for s in steps:
        box.markdown(f"<div class='loading-text'>{s}</div>", unsafe_allow_html=True)
        time.sleep(0.5)
    box.empty()

# =========================
# CALL DROP MODULE
# =========================
if option == "📞 Call Drop Prediction":

    st.markdown("## 📞 Call Drop Intelligence")

    col1, col2 = st.columns(2)

    with col1:
        operator = st.selectbox("Operator", ["RJio","Airtel","Vodafone","BSNL","Idea"])
        network = st.selectbox("Network", ["2G","3G","4G","5G"])
        travelling = st.selectbox("Travel", ["Travelling","Not Travelling"])

    with col2:
        rating = st.slider("Rating", 1.0, 5.0, 4.0)
        latitude = st.number_input("Latitude", 17.38)
        longitude = st.number_input("Longitude", 78.48)

    state = st.text_input("State", "Telangana")

    if st.button("🚀 Predict Call Drop"):

        fake_loading()

        X = pd.DataFrame([{
            "Operator": operator,
            "In_Out_Travelling": travelling,
            "Network_Type": network,
            "Rating": rating,
            "Latitude": latitude,
            "Longitude": longitude,
            "State_Name": state,
            "Lat_Bucket": str(int(latitude // 1)),
            "Long_Bucket": str(int(longitude // 1)),
            "Operator_Network": operator + "_" + network,
            "Travel_Flag": 1 if travelling == "Travelling" else 0,
            "Rating_Group": "Low" if rating <= 2 else "Medium" if rating <= 4 else "High",
            "Operator_Rating": operator + "_" + str(rating),
            "Travel_Network": travelling + "_" + network,
            "State_Network": state + "_" + network,
            "Operator_Freq": operator_freq.get(operator, 0),
            "State_Freq": state_freq.get(state, 0),
            "Operator_Network_Freq": op_net_freq.get(operator + "_" + network, 0)
        }])

        pred = call_model.predict(X)
        probs = call_model.predict_proba(X)

        labels = {
            0: "No Call Drop",
            1: "Possible Call Drop",
            2: "High Call Drop Risk"
        }

        st.markdown("### 📊 Result")
        st.success(labels[int(pred[0])])

        st.markdown("### 📈 Confidence")
        st.progress(float(max(probs[0])))

# =========================
# QOS MODULE (FIXED)
# =========================
else:

    st.markdown("## 📶 QoS Intelligence")

    col1, col2 = st.columns(2)

    with col1:
        speed = st.number_input("Speed", 30.0)
        operatorname = st.text_input("Operator", "RJio")
        rsrq = st.number_input("RSRQ", -10.0)
        snr = st.number_input("SNR", 15.0)

    with col2:
        cqi = st.number_input("CQI", 10.0)
        rssi = st.number_input("RSSI", -70.0)
        ul_bitrate = st.number_input("UL Bitrate", 20.0)
        state = st.text_input("State", "Telangana")

    if st.button("🚀 Predict QoS"):

        fake_loading()

        now = datetime.now()

        X = pd.DataFrame([{
            "Speed": speed,
            "Operatorname": operatorname,
            "RSRQ": rsrq,
            "SNR": snr,
            "CQI": cqi,
            "RSSI": rssi,
            "UL_bitrate": ul_bitrate,
            "State": state,
            "Hour": now.hour,
            "DayOfWeek": now.weekday(),
            "Month": now.month,
            "IsWeekend": 1 if now.weekday() >= 5 else 0,
            "Signal_Quality_Score": rsrq*0.4 + cqi*0.3 + rssi*0.2 + snr*0.1,
            "Mobility_Impact": speed * 100,
            "Signal_Stability": rssi - rsrq,
            "UL_Quality": ul_bitrate * cqi,
            "Congestion_Index": cqi / 100
        }])

        # =========================
        # ENCODING
        # =========================
        for col in ["Operatorname", "State"]:
            try:
                X[col] = qos_encoders[col].transform(X[col].astype(str))
            except:
                X[col] = 0

        # =========================
        # 🔥 FIX: ALIGN FEATURES BEFORE SCALING
        # =========================
        expected_cols = qos_scaler.feature_names_in_
        X = X.reindex(columns=expected_cols, fill_value=0)

        # SCALE
        X = pd.DataFrame(
            qos_scaler.transform(X),
            columns=expected_cols
        )

        pred = qos_model.predict(X)
        probs = qos_model.predict_proba(X)

        labels = {
            0: "Poor QoS",
            1: "Average QoS",
            2: "Good QoS"
        }

        st.markdown("### 📊 Result")
        st.success(labels[int(pred[0])])

        st.markdown("### 📈 Confidence")
        st.progress(float(max(probs[0])))