import joblib

m1 = joblib.load("models/drop_call_model.pkl")
m2 = joblib.load("models/qos_model.pkl")

print("CALL DROP FEATURES")
for x in m1.feature_names_:
    print(x)

print("\nQOS FEATURES")
for x in m2.feature_names_:
    print(x)