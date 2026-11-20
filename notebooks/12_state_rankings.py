
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = BASE_DIR / "data" / "processed" / "state_manufacturing_kpis.csv"
output_dir = BASE_DIR / "reports"
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(file_path)

rankings = {
    "factories": "Factories",
    "total_output": "Total Output",
    "net_value_added": "Net Value Added",
    "labour_productivity": "Labour Productivity"
}

for name, column in rankings.items():

    result = df.nlargest(10, column)[["State", column]]

    print(f"\nTOP 10 STATES BY {column.upper()}")
    print(result.to_string(index=False))

    result.to_csv(
        output_dir / f"top_10_states_by_{name}.csv",
        index=False
    )

print("\nAll state ranking files saved successfully!")
