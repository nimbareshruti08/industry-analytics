import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = BASE_DIR / "data" / "processed" / "manufacturing_kpis.csv"

df = pd.read_csv(file_path)

metrics = [
    "Labour Productivity",
    "Value Added Ratio (%)",
    "Capital Intensity",
    "Output per Factory"
]

print("\nOUTLIER ANALYSIS (IQR METHOD)")

for column in metrics:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\nMetric: {column}")
    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))

    if outliers.empty:
        print("No outliers detected.")
    else:
        print(outliers[["Description", column]].to_string(index=False))

print("\nOutlier analysis completed.")