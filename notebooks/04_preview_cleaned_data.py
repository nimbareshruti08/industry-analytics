import pandas as pd
from pathlib import Path

file_path = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "table_2_industry_groups.csv"
)

df = pd.read_csv(file_path)

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nFIRST 5 RECORDS:")
print(df.head().to_string())
df.loc[
    df["NIC-2008"] == "ALL INDIA",
    "Description"
] = "ALL INDIA TOTAL"
print("\nMISSING VALUES:")
print(df.isnull().sum())
print("\nROWS WITH MISSING DESCRIPTIONS:")
print(df[df["Description"].isnull()].to_string())
# Separate industry records and national total

industry_df = df[df["NIC-2008"] != "ALL INDIA"].copy()

national_df = df[df["NIC-2008"] == "ALL INDIA"].copy()

# Save both datasets
industry_df.to_csv(
    Path(__file__).resolve().parents[1]
    / "data" / "processed" / "industry_analysis.csv",
    index=False
)

national_df.to_csv(
    Path(__file__).resolve().parents[1]
    / "data" / "processed" / "national_summary.csv",
    index=False
)

print("\nINDUSTRY DATASET:", industry_df.shape)
print("NATIONAL SUMMARY:", national_df.shape)