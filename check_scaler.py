import joblib

scaler = joblib.load("models/qos_scaler.pkl")

print(scaler.feature_names_in_)