import streamlit as st
import joblib

# Load models
call_model = joblib.load("models/drop_call_model.pkl")
qos_model = joblib.load("models/qos_model.pkl")

# App title
st.title("📶 Telecom Intelligence System")

# Sidebar
option = st.sidebar.selectbox(
    "Choose Module",
    ["Call Drop Prediction", "QoS Prediction"]
)

# Call Drop Prediction
if option == "Call Drop Prediction":

    st.header("📞 Call Drop Prediction")

    signal = st.number_input("Signal Strength", value=50.0)

    if st.button("Predict Call Drop"):
        try:
            pred = call_model.predict([[signal]])
            st.success(f"Prediction: {pred[0]}")
        except Exception as e:
            st.error(f"Model Error: {e}")

# QoS Prediction
else:

    st.header("📊 QoS Prediction")

    snr = st.number_input("SNR", value=10.0)

    if st.button("Predict QoS"):
        try:
            pred = qos_model.predict([[snr]])
            st.success(f"QoS Prediction: {pred[0]}")
        except Exception as e:
            st.error(f"Model Error: {e}")