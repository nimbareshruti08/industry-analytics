
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR / "data" / "processed" /
    "state_characteristics_analysis.csv"
)

output_dir = BASE_DIR / "data" / "processed"

df = pd.read_csv(file_path)

# ==========================================
# 2. DEFINE RANKING METRICS
# ==========================================

ranking_metrics = [
    "Net Profit",
    "Net Profit Margin (%)",
    "Net Income",
    "Outstanding Loans",
    "Gross Capital Formation",
    "Labour Productivity",
    "Value Added Ratio (%)"
]

# ==========================================
# 3. GENERATE TOP 10 RANKINGS
# ==========================================

for metric in ranking_metrics:

    print("\n" + "=" * 65)
    print(f"TOP 10 STATES BY {metric.upper()}")
    print("=" * 65)

    ranking = (
        df[["State", metric]]
        .sort_values(metric, ascending=False)
        .head(10)
        .reset_index(drop=True)
    )

    ranking.index += 1

    print(ranking.to_string())

# ==========================================
# 4. SAVE RANKING DATASET
# ==========================================

ranking_frames = []

for metric in ranking_metrics:

    ranking = (
        df[["State", metric]]
        .sort_values(metric, ascending=False)
        .reset_index(drop=True)
    )

    ranking["Rank"] = ranking.index + 1
    ranking["Metric"] = metric

    ranking_frames.append(ranking)

all_rankings = pd.concat(
    ranking_frames,
    ignore_index=True
)

output_path = (
    output_dir / "state_financial_rankings.csv"
)

all_rankings.to_csv(output_path, index=False)

print("\nRankings saved:", output_path)
print("\nSTATE FINANCIAL RANKINGS COMPLETED!")

