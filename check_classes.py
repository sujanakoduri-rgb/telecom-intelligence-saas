import pandas as pd

df = pd.read_csv("cleaned_lte_qos_dataset.csv")

print(df["QoS"].value_counts())