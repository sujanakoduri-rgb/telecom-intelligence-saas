# check_call_features.py

import joblib

model = joblib.load("models/drop_call_model.pkl")

for i, f in enumerate(model.feature_names_):
    print(i, f)
    