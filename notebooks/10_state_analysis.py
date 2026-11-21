
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD STATE DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = BASE_DIR / "data" / "processed" / "table_3_states.csv"

df = pd.read_csv(file_path)

print("Original dataset shape:", df.shape)

# ==========================================
# 2. REMOVE EXPLANATORY FOOTNOTE
# ==========================================

df = df[
    ~df["States"].str.startswith("* Additional", na=False)
].copy()

# Clean whitespace in state names
df["States"] = df["States"].astype(str).str.strip()

# ==========================================
# 3. EXCLUDE NATIONAL AGGREGATE
# ==========================================

df = df[
    df["States"].str.casefold() != "all india"
].copy()

# Remove Lakshadweep's source footnote marker.
# Lakshadweep remains a valid observation.
df["States"] = (
    df["States"]
    .str.replace("*", "", regex=False)
    .str.strip()
)

# ==========================================
# 4. RENAME COLUMNS
# ==========================================

df.columns = [
    "State",
    "Factories",
    "Fixed Capital",
    "Productive Capital",
    "Invested Capital",
    "Workers",
    "Total Persons Engaged",
    "Wages to Workers",
    "Total Emoluments",
    "Total Input",
    "Total Output",
    "Depreciation",
    "Net Value Added",
    "Rent Paid",
    "Interest Paid"
]

# ==========================================
# 5. CONVERT NUMERIC COLUMNS
# ==========================================

numeric_columns = df.columns.drop("State")

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# ==========================================
# 6. VERIFY CLEANED DATA
# ==========================================

print("\nCLEANED DATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE STATES:")
print(df["State"].duplicated().sum())

print("\nALL INDIA PRESENT:")
print(df["State"].str.casefold().eq("all india").any())

print("\nLAKSHADWEEP PRESENT:")
print(df["State"].str.casefold().eq("lakshadweep").any())

print("\nFIRST 5 RECORDS:")
print(df.head().to_string(index=False))

# ==========================================
# 7. SAVE CLEANED DATA
# ==========================================

output_dir = BASE_DIR / "data" / "processed"
output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / "state_analysis_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned state dataset saved:")
print(output_path)
