import pandas as pd
from pathlib import Path

# Locate project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load KPI dataset
file_path = BASE_DIR / "data" / "processed" / "manufacturing_kpis.csv"
df = pd.read_csv(file_path)

# 1. Top 10 industries by labour productivity
print("\nTOP 10 INDUSTRIES BY LABOUR PRODUCTIVITY")

top_productivity = df.nlargest(10, "Labour Productivity")

print(
    top_productivity[
        ["Description", "Labour Productivity"]
    ].to_string(index=False)
)

# 2. Top 10 industries by net value added
print("\nTOP 10 INDUSTRIES BY NET VALUE ADDED")

top_value_added = df.nlargest(10, "Net Value Added")

print(
    top_value_added[
        ["Description", "Net Value Added"]
    ].to_string(index=False)
)

# 3. Top 10 industries by total output
print("\nTOP 10 INDUSTRIES BY TOTAL OUTPUT")

top_output = df.nlargest(10, "Total Output")

print(
    top_output[
        ["Description", "Total Output"]
    ].to_string(index=False)
)

# 4. Save rankings
output_dir = BASE_DIR / "data" / "processed"

top_productivity.to_csv(
    output_dir / "ranking_labour_productivity.csv",
    index=False
)

top_value_added.to_csv(
    output_dir / "ranking_net_value_added.csv",
    index=False
)

top_output.to_csv(
    output_dir / "ranking_total_output.csv",
    index=False
)

print("\nAll three ranking files saved successfully!")