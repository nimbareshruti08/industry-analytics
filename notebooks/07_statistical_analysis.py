import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = BASE_DIR / "data" / "processed" / "manufacturing_kpis.csv"

df = pd.read_csv(file_path)

# Select important numerical indicators
metrics = [
    "Factories",
    "Workers",
    "Total Output",
    "Net Value Added",
    "Labour Productivity",
    "Value Added Ratio (%)",
    "Capital Intensity"
]

# Generate statistical summary
summary = df[metrics].describe().T

print("\nSTATISTICAL SUMMARY")
print(summary.round(2).to_string())

# Save statistical summary
output_path = BASE_DIR / "reports" / "statistical_summary.csv"

summary.to_csv(output_path)

print("\nStatistical summary saved:", output_path)