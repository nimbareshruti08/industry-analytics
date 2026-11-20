
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR / "data" / "processed" /
    "table_4_state_characteristics.csv"
)

output_dir = BASE_DIR / "data" / "processed"
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(file_path)

# ==========================================
# 2. CLEAN CHARACTERISTIC NAMES
# ==========================================

df["Characteristics"] = (
    df["Characteristics"]
    .astype(str)
    .str.replace(r"^\s*\d+\.\s*", "", regex=True)
    .str.strip()
)

# Remove footnote and section heading
df = df[
    ~df["Characteristics"].str.startswith("*")
].copy()

df = df[
    df["Characteristics"] != "Addition in Stock of"
].copy()

# ==========================================
# 3. PREPARE STATE DATA
# ==========================================

# Convert state columns to numeric
state_columns = [
    col for col in df.columns
    if col != "Characteristics"
]

for col in state_columns:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# Convert wide format to long format
state_data = df.melt(
    id_vars=["Characteristics"],
    value_vars=state_columns,
    var_name="State",
    value_name="Value"
)

# Remove All India aggregate for state comparisons
state_data = state_data[
    state_data["State"] != "All India"
].copy()

# ==========================================
# 4. CREATE STATE CHARACTERISTICS DATASET
# ==========================================

state_wide = state_data.pivot(
    index="State",
    columns="Characteristics",
    values="Value"
).reset_index()

# ==========================================
# 5. CALCULATE ADVANCED KPIs
# ==========================================

state_wide["Labour Productivity"] = (
    state_wide["Net Value Added"] /
    state_wide["Number of Workers"]
)

state_wide["Output per Factory"] = (
    state_wide["Value of Output"] /
    state_wide["Number Of Factories"]
)

state_wide["Value Added Ratio (%)"] = (
    state_wide["Net Value Added"] /
    state_wide["Value of Output"] * 100
)

state_wide["Loan to Invested Capital (%)"] = (
    state_wide["Outstanding Loans"] /
    state_wide["Invested Capital"] * 100
)

state_wide["Net Profit Margin (%)"] = (
    state_wide["Net Profit"] /
    state_wide["Value of Output"] * 100
)

state_wide["Net Income per Worker"] = (
    state_wide["Net Income"] /
    state_wide["Number of Workers"]
)

state_wide["Wages per Worker"] = (
    state_wide["Wages to Workers"] /
    state_wide["Number of Workers"]
)

# ==========================================
# 6. DISPLAY SELECTED RESULTS
# ==========================================

result_columns = [
    "State",
    "Number Of Factories",
    "Number of Workers",
    "Invested Capital",
    "Outstanding Loans",
    "Value of Output",
    "Net Value Added",
    "Net Profit",
    "Labour Productivity",
    "Value Added Ratio (%)",
    "Loan to Invested Capital (%)",
    "Net Profit Margin (%)"
]

print("\nSTATE CHARACTERISTICS ANALYSIS")

print(
    state_wide[result_columns]
    .sort_values(
        "Net Value Added",
        ascending=False
    )
    .to_string(index=False)
)

# ==========================================
# 7. SAVE PROCESSED DATASET
# ==========================================

output_path = (
    output_dir / "state_characteristics_analysis.csv"
)

state_wide.to_csv(output_path, index=False)

print("\nState characteristics dataset saved:", output_path)

print("\nSTATE CHARACTERISTICS ANALYSIS COMPLETED!")
