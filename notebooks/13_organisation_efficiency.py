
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
# 3. CLEAN ORGANISATION TYPES
# ==========================================

# Convert category names to strings
df["Organisation Type"] = (
    df["Organisation Type"]
    .astype(str)
)

# Remove numbering such as 1. or 10.
df["Organisation Type"] = (
    df["Organisation Type"]
    .str.replace(r"^\d+\.\s*", "", regex=True)
)

# Normalize extra spaces
df["Organisation Type"] = (
    df["Organisation Type"]
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# Correct spelling inconsistencies
df["Organisation Type"] = (
    df["Organisation Type"]
    .str.replace("Governmet", "Government", regex=False)
)

# Remove aggregate rows to prevent double counting
comparison = df[
    ~df["Organisation Type"].isin([
        "Corporate Sector (4+5+6+7)",
        "TOTAL"
    ])
].copy()


# ==========================================
# 4. CONVERT NUMERIC COLUMNS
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


# ==========================================
# 5. CALCULATE MANUFACTURING KPIs
# ==========================================

# Labour Productivity
comparison["Labour Productivity"] = (
    comparison["Net Value Added"] /
    comparison["Workers"]
)

# Output generated per factory
comparison["Output per Factory"] = (
    comparison["Total Output"] /
    comparison["Factories"]
)

# Value Added Ratio
comparison["Value Added Ratio (%)"] = (
    comparison["Net Value Added"] /
    comparison["Total Output"] * 100
)

# Input to Output Ratio
comparison["Input to Output Ratio (%)"] = (
    comparison["Total Input"] /
    comparison["Total Output"] * 100
)

# Capital Intensity
comparison["Capital Intensity"] = (
    comparison["Invested Capital"] /
    comparison["Workers"]
)

# Average Workers per Factory
comparison["Average Workers per Factory"] = (
    comparison["Workers"] /
    comparison["Factories"]
)


# ==========================================
# 6. VALIDATE DATA
# ==========================================

kpi_columns = [
    "Labour Productivity",
    "Output per Factory",
    "Value Added Ratio (%)",
    "Input to Output Ratio (%)",
    "Capital Intensity",
    "Average Workers per Factory"
]

# Check missing values
missing_values = comparison[kpi_columns].isna().sum()

# Check infinite values
infinite_values = comparison[kpi_columns].isin([
    float("inf"),
    float("-inf")
]).sum()

# Check duplicate organisation categories
duplicate_categories = (
    comparison["Organisation Type"].duplicated().sum()
)

print("\nDATA VALIDATION")
print("------------------------------")

print("Dataset shape:", comparison.shape)

print("\nMissing KPI values:")
print(missing_values)

print("\nInfinite KPI values:")
print(infinite_values)

print("\nDuplicate categories:", duplicate_categories)

print(
    "\nAggregate rows remaining:",
    comparison["Organisation Type"].str.contains(
        r"Corporate Sector|TOTAL",
        case=False,
        regex=True
    ).sum()
)


# ==========================================
# 7. DISPLAY RESULTS
# ==========================================

display_columns = [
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
print("============================================")

print(
    comparison[display_columns].to_string(index=False)
)


# ==========================================
# 8. SAVE RESULTS
# ==========================================

output_path = (
    output_dir / "organisation_type_kpis.csv"
)

comparison.to_csv(output_path, index=False)

print("\nOrganisation KPI dataset saved:")
print(output_path)

print("\nORGANISATION-TYPE ANALYSIS COMPLETED!")
