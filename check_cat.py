import joblib

m = joblib.load("models/qos_model.pkl")

print(m.get_cat_feature_indices())