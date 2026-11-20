
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. LOAD DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR / "data" / "processed" /
    "table_6_rural_urban.csv"
)

output_dir = BASE_DIR / "data" / "processed"
visual_dir = BASE_DIR / "visualizations"

visual_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(file_path)

# Rename columns
df.columns = [
    "Sector",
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

# Exclude Total row from comparisons
comparison = df[df["Sector"] != "Total"].copy()

# ==========================================
# 2. CALCULATE KPIs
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
# 3. DISPLAY RESULTS
# ==========================================

kpi_columns = [
    "Sector",
    "Factories",
    "Workers",
    "Total Output",
    "Net Value Added",
    "Labour Productivity",
    "Value Added Ratio (%)",
    "Input to Output Ratio (%)",
    "Capital Intensity"
]

print("\nRURAL VS URBAN MANUFACTURING ANALYSIS")

print(
    comparison[kpi_columns].to_string(index=False)
)

# ==========================================
# 4. SAVE KPI DATASET
# ==========================================

output_path = output_dir / "rural_urban_kpis.csv"

comparison.to_csv(output_path, index=False)

print("\nRural-urban KPI dataset saved:", output_path)

# ==========================================
# 5. CHART: FACTORY DISTRIBUTION
# ==========================================

fig, ax = plt.subplots(figsize=(9, 6))

ax.bar(
    comparison["Sector"],
    comparison["Factories"]
)

ax.set_title(
    "Distribution of Factories: Rural vs Urban",
    fontsize=14,
    fontweight="bold"
)

ax.set_ylabel("Number of Factories")
ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

plt.tight_layout()

plt.savefig(
    visual_dir / "rural_urban_factory_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

# ==========================================
# 6. CHART: EMPLOYMENT DISTRIBUTION
# ==========================================

fig, ax = plt.subplots(figsize=(9, 6))

ax.bar(
    comparison["Sector"],
    comparison["Workers"] / 100
)

ax.set_title(
    "Manufacturing Employment: Rural vs Urban",
    fontsize=14,
    fontweight="bold"
)

ax.set_ylabel("Workers (Lakhs)")
ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

plt.tight_layout()

plt.savefig(
    visual_dir / "rural_urban_employment.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

# ==========================================
# 7. CHART: NET VALUE ADDED
# ==========================================

fig, ax = plt.subplots(figsize=(9, 6))

ax.bar(
    comparison["Sector"],
    comparison["Net Value Added"] / 100
)

ax.set_title(
    "Net Value Added: Rural vs Urban Manufacturing",
    fontsize=14,
    fontweight="bold"
)

ax.set_ylabel("Net Value Added (₹ crore)")
ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

plt.tight_layout()

plt.savefig(
    visual_dir / "rural_urban_value_added.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

print("\nRURAL-URBAN ANALYSIS COMPLETED!")
print("Three comparison charts saved successfully.")
