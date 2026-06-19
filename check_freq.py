import joblib

op = joblib.load("models/operator_freq.pkl")
st = joblib.load("models/state_freq.pkl")
opn = joblib.load("models/op_net_freq.pkl")

print("Operator sample:", list(op.items())[:5])
print("State sample:", list(st.items())[:5])
print("OpNet sample:", list(opn.items())[:5])