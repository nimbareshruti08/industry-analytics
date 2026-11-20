
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "asi_2023_24"
OUTPUT = ROOT / "data" / "processed"

OUTPUT.mkdir(parents=True, exist_ok=True)

files = {
    "table_2_industry_groups": {
        "pattern": "Table 2*",
        "header": 4,
        "start": 7
    },
    "table_3_states": {
        "pattern": "Table 3*",
        "header": 3,
        "start": 6
    },
    "table_4_state_characteristics": {
        "pattern": "Table 4*",
        "header": 3,
        "start": 4
    },
    "table_6_rural_urban": {
        "pattern": "Table 6*",
        "header": 5,
        "start": 7
    },
    "table_7_organisation": {
        "pattern": "Table 7*",
        "header": 4,
        "start": 6
    }
}

for name, config in files.items():

    matches = list(SOURCE.glob(config["pattern"]))

    if len(matches) != 1:
        print(f"Skipping {name}: expected one file, found {len(matches)}")
        continue

    file = matches[0]

    raw = pd.read_excel(file, header=None, engine="xlrd")

    headers = raw.iloc[config["header"]].tolist()
    df = raw.iloc[config["start"]:].copy()
    df.columns = headers

    df = df.dropna(how="all")
    df = df.dropna(axis=1, how="all")

    df.columns = [
        str(col).strip().replace("\n", " ")
        for col in df.columns
    ]

    output_file = OUTPUT / f"{name}.csv"
    df.to_csv(output_file, index=False)

    print(f"\nCreated: {output_file.name}")
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())

print("\nInitial cleaning completed.")
