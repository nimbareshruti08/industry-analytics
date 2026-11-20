import pandas as pd
from pathlib import Path

# 1. Locate the processed industry dataset
BASE_DIR = Path(__file__).resolve().parents[1]

file_path = BASE_DIR / "data" / "processed" / "industry_analysis.csv"

# 2. Load the dataset
df = pd.read_csv(file_path)

# 3. Calculate manufacturing performance indicators

df["Labour Productivity"] = (
    df["Net Value Added"] / df["Workers"]
)

df["Output per Factory"] = (
    df["Total Output"] / df["Factories"]
)

df["Value Added Ratio (%)"] = (
    df["Net Value Added"] / df["Total Output"] * 100
)

df["Input to Output Ratio (%)"] = (
    df["Total Input"] / df["Total Output"] * 100
)

df["Capital Intensity"] = (
    df["Invested Capital"] / df["Workers"]
)

# 4. Display results
print("\nMANUFACTURING KPI RESULTS")
print(df[
    [
        "Description",
        "Labour Productivity",
        "Output per Factory",
        "Value Added Ratio (%)",
        "Input to Output Ratio (%)",
        "Capital Intensity"
    ]
].head(10).to_string(index=False))

# 5. Save the results
output_path = BASE_DIR / "data" / "processed" / "manufacturing_kpis.csv"

df.to_csv(output_path, index=False)

print("\nKPI dataset saved successfully!")
print("Output:", output_path)