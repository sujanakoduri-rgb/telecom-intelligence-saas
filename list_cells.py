import json

with open("Combined_Dataset.ipynb") as f:
    nb = json.load(f)

for i, cell in enumerate(nb["cells"]):
    if cell["cell_type"] == "code":
        print("\n" + "="*80)
        print("CELL", i)
        print("".join(cell["source"])[:1500])