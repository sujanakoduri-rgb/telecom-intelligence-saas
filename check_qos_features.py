import joblib

model = joblib.load("models/qos_model.pkl")

for i, f in enumerate(model.feature_names_):
    print(i, f)