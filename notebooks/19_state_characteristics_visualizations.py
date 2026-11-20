import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = (
    BASE_DIR / "data" / "processed" /
    "state_characteristics_analysis.csv"
)

output_dir = BASE_DIR / "visualizations"

output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_file)

# Exclude All India if present
df = df[df["State"] != "All India"].copy()

# ==========================================
# 2. CHART 1: TOP 10 STATES BY NET PROFIT
# ==========================================

top_profit = df.nlargest(10, "Net Profit").sort_values("Net Profit")

plt.figure(figsize=(12, 7))

plt.barh(top_profit["State"], top_profit["Net Profit"] / 100)

plt.title("Top 10 States by Net Profit")
plt.xlabel("Net Profit (₹ Crore)")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(
    output_dir / "state_top_10_net_profit.png",
    dpi=300
)

plt.close()

# ==========================================
# 3. CHART 2: TOP 10 STATES BY PROFIT MARGIN
# ==========================================

top_margin = df.nlargest(
    10, "Net Profit Margin (%)"
).sort_values("Net Profit Margin (%)")

plt.figure(figsize=(12, 7))

plt.barh(
    top_margin["State"],
    top_margin["Net Profit Margin (%)"]
)

plt.title("Top 10 States by Net Profit Margin")
plt.xlabel("Net Profit Margin (%)")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(
    output_dir / "state_top_10_profit_margin.png",
    dpi=300
)

plt.close()

# ==========================================
# 4. CHART 3: TOP 10 STATES BY NET INCOME
# ==========================================

top_income = df.nlargest(10, "Net Income").sort_values("Net Income")

plt.figure(figsize=(12, 7))

plt.barh(top_income["State"], top_income["Net Income"] / 100)

plt.title("Top 10 States by Net Income")
plt.xlabel("Net Income (₹ Crore)")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(
    output_dir / "state_top_10_net_income.png",
    dpi=300
)

plt.close()

# ==========================================
# 5. CHART 4: TOP 10 STATES BY CAPITAL FORMATION
# ==========================================

top_capital = df.nlargest(
    10, "Gross Capital Formation"
).sort_values("Gross Capital Formation")

plt.figure(figsize=(12, 7))

plt.barh(
    top_capital["State"],
    top_capital["Gross Capital Formation"] / 100
)

plt.title("Top 10 States by Gross Capital Formation")
plt.xlabel("Gross Capital Formation (₹ Crore)")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(
    output_dir / "state_top_10_capital_formation.png",
    dpi=300
)

plt.close()

# ==========================================
# 6. CHART 5: TOP 10 STATES BY LABOUR PRODUCTIVITY
# ==========================================

top_productivity = df.nlargest(
    10, "Labour Productivity"
).sort_values("Labour Productivity")

plt.figure(figsize=(12, 7))

plt.barh(
    top_productivity["State"],
    top_productivity["Labour Productivity"]
)

plt.title("Top 10 States by Labour Productivity")
plt.xlabel("Labour Productivity (₹ Lakh per Worker)")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(
    output_dir / "state_top_10_labour_productivity.png",
    dpi=300
)

plt.close()

# ==========================================
# 7. CHART 6: TOP 10 STATES BY VALUE ADDED RATIO
# ==========================================

top_value_added = df.nlargest(
    10, "Value Added Ratio (%)"
).sort_values("Value Added Ratio (%)")

plt.figure(figsize=(12, 7))

plt.barh(
    top_value_added["State"],
    top_value_added["Value Added Ratio (%)"]
)

plt.title("Top 10 States by Value Added Ratio")
plt.xlabel("Value Added Ratio (%)")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(
    output_dir / "state_top_10_value_added_ratio.png",
    dpi=300
)

plt.close()

print("\nSTATE CHARACTERISTICS VISUALIZATIONS COMPLETED!")
print("Charts saved in:", output_dir)