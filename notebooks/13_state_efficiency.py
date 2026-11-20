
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

df = pd.read_csv(file_path)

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

df["Organisation Type"] = (
    df["Organisation Type"]
    .str.replace(r"^\d+\.\s*", "", regex=True)
    .str.strip()
)

# Exclude aggregate rows to prevent double counting
comparison = df[
    ~df["Organisation Type"].isin([
        "Corporate Sector (4+5+6+7)",
        "TOTAL"
    ])
].copy()

# ==========================================
# 4. CALCULATE KPIs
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
# 5. DISPLAY RESULTS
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
# 6. SAVE RESULTS
# ==========================================

output_path = (
    output_dir / "organisation_type_kpis.csv"
)

comparison.to_csv(output_path, index=False)

print("\nOrganisation KPI dataset saved:", output_path)
print("\nORGANISATION-TYPE ANALYSIS COMPLETED!")
