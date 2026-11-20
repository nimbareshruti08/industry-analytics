
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR / "data" / "processed" /
    "table_7_organisation.csv"
)

output_dir = BASE_DIR / "data" / "processed"
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(file_path)

print("Original dataset shape:", df.shape)

# ==========================================
# 2. RENAME COLUMNS
# ==========================================

df.columns = [
    "Organisation Type",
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
# 3. CLEAN ORGANISATION NAMES
# ==========================================

df["Organisation Type"] = (
    df["Organisation Type"]
    .astype(str)
    .str.replace(r"^\s*\d+\.\s*", "", regex=True)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# ==========================================
# 4. REMOVE AGGREGATE ROWS
# ==========================================

comparison = df[
    ~df["Organisation Type"].str.contains(
        r"Corporate\s+Sector|^TOTAL$",
        case=False,
        regex=True,
        na=False
    )
].copy()

print(
    "\nORGANISATION CATEGORIES INCLUDED:",
    len(comparison)
)

print("\nCATEGORIES:")
print(comparison["Organisation Type"].to_string(index=False))

# Validate category count
if len(comparison) != 9:
    raise ValueError(
        f"Expected 9 organisation categories, "
        f"but found {len(comparison)}."
    )

# ==========================================
# 5. CONVERT NUMERIC COLUMNS
# ==========================================

numeric_columns = [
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

for column in numeric_columns:
    comparison[column] = pd.to_numeric(
        comparison[column],
        errors="coerce"
    )

if comparison[numeric_columns].isnull().any().any():
    raise ValueError(
        "Missing or invalid numeric values detected."
    )

# ==========================================
# 6. CALCULATE MANUFACTURING KPIs
# ==========================================

comparison["Labour Productivity"] = (
    comparison["Net Value Added"] /
    comparison["Workers"]
)

comparison["Output per Factory"] = (
    comparison["Total Output"] /
    comparison["Factories"]
)

comparison["Value Added Ratio (%)"] = (
    comparison["Net Value Added"] /
    comparison["Total Output"] * 100
)

comparison["Input to Output Ratio (%)"] = (
    comparison["Total Input"] /
    comparison["Total Output"] * 100
)

comparison["Capital Intensity"] = (
    comparison["Invested Capital"] /
    comparison["Workers"]
)

comparison["Average Workers per Factory"] = (
    comparison["Workers"] /
    comparison["Factories"]
)

# ==========================================
# 7. DISPLAY RESULTS
# ==========================================

kpi_columns = [
    "Organisation Type",
    "Factories",
    "Workers",
    "Total Output",
    "Net Value Added",
    "Labour Productivity",
    "Output per Factory",
    "Value Added Ratio (%)",
    "Input to Output Ratio (%)",
    "Capital Intensity",
    "Average Workers per Factory"
]

print("\nMANUFACTURING ANALYSIS BY ORGANISATION TYPE")

print(
    comparison[kpi_columns].to_string(index=False)
)

# ==========================================
# 8. SAVE PROCESSED DATASET
# ==========================================

output_path = (
    output_dir / "organisation_type_kpis.csv"
)

comparison.to_csv(output_path, index=False)

print("\nOrganisation KPI dataset saved:", output_path)

print("\nORGANISATION-TYPE ANALYSIS COMPLETED!")
