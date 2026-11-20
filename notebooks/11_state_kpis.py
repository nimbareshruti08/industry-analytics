
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD CLEANED STATE DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR / "data" / "processed" /
    "state_analysis_cleaned.csv"
)

df = pd.read_csv(file_path)

# Exclude All India from state comparisons
states = df[
    df["State"].str.strip().str.lower() != "all india"
].copy()

# ==========================================
# 2. CALCULATE MANUFACTURING KPIs
# ==========================================

states["Labour Productivity"] = (
    states["Net Value Added"] / states["Workers"]
)

states["Output per Factory"] = (
    states["Total Output"] / states["Factories"]
)

states["Value Added Ratio (%)"] = (
    states["Net Value Added"] / states["Total Output"] * 100
)

states["Input to Output Ratio (%)"] = (
    states["Total Input"] / states["Total Output"] * 100
)

states["Capital Intensity"] = (
    states["Invested Capital"] / states["Workers"]
)

states["Average Workers per Factory"] = (
    states["Workers"] / states["Factories"]
)

# ==========================================
# 3. DISPLAY STATE KPI RESULTS
# ==========================================

kpi_columns = [
    "State",
    "Factories",
    "Workers",
    "Labour Productivity",
    "Output per Factory",
    "Value Added Ratio (%)",
    "Input to Output Ratio (%)",
    "Capital Intensity",
    "Average Workers per Factory"
]

print("\nSTATE-WISE MANUFACTURING KPI RESULTS\n")

print(
    states[kpi_columns]
    .sort_values("Labour Productivity", ascending=False)
    .to_string(index=False)
)

# ==========================================
# 4. SAVE RESULTS
# ==========================================

output_path = (
    BASE_DIR / "data" / "processed" /
    "state_manufacturing_kpis.csv"
)

states.to_csv(output_path, index=False)

print("\nState KPI dataset saved successfully!")
print("Output:", output_path)
