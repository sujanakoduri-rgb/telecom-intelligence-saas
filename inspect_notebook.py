import json

with open("Data.ipynb") as f:
    nb = json.load(f)

for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        text = "".join(cell["source"])
        if any(x in text for x in [
            "Hour",
            "DayOfWeek",
            "Month",
            "IsWeekend",
            "Signal_Stability",
            "UL_Quality"
        ]):
            print("="*80)
            print(text)