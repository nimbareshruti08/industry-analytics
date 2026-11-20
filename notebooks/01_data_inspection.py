
from pathlib import Path
import pandas as pd

# Locate the dataset folder
DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "asi_2023_24"

print("ASI 2023-24 DATA INSPECTION")
print("=" * 60)

for file in sorted(DATA_DIR.glob("*")):

    if file.suffix.lower() not in [".xls", ".xlsx"]:
        continue

    print(f"\nFILE: {file.name}")
    print("-" * 60)

    try:
        excel = pd.ExcelFile(file)

        print("Sheets:", excel.sheet_names)

        for sheet in excel.sheet_names:
            df = pd.read_excel(file, sheet_name=sheet)

            print(f"\nSheet: {sheet}")
            print("Shape:", df.shape)
            print("Columns:", df.columns.tolist())
            print("\nFirst 5 rows:")
            print(df.head().to_string())

    except Exception as error:
        print("ERROR:", error)
