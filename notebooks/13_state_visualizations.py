
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

data_path = (
    BASE_DIR / "data" / "processed" /
    "state_manufacturing_kpis.csv"
)

output_dir = BASE_DIR / "visualizations"
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(data_path)

# Chart configurations
charts = [
    {
        "column": "Factories",
        "title": "Top 10 Indian States by Number of Factories",
        "xlabel": "Number of Factories",
        "filename": "top_10_states_by_factories.png",
        "scale": 1
    },
    {
        "column": "Total Output",
        "title": "Top 10 States by Manufacturing Output",
        "xlabel": "Total Output (₹ crore)",
        "filename": "top_10_states_by_output.png",
        "scale": 100000
    },
    {
        "column": "Net Value Added",
        "title": "Top 10 States by Net Value Added",
        "xlabel": "Net Value Added (₹ crore)",
        "filename": "top_10_states_by_value_added.png",
        "scale": 100000
    },
    {
        "column": "Labour Productivity",
        "title": "Top 10 States by Labour Productivity",
        "xlabel": "Net Value Added per Worker (₹ lakh)",
        "filename": "top_10_states_by_productivity.png",
        "scale": 1
    }
]

# Generate charts
for chart in charts:

    top_10 = df.nlargest(10, chart["column"]).copy()

    top_10["Chart Value"] = (
        top_10[chart["column"]] / chart["scale"]
    )

    top_10 = top_10.sort_values("Chart Value")

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.barh(
        top_10["State"],
        top_10["Chart Value"]
    )

    # Add data labels
    for bar in bars:
        value = bar.get_width()

        ax.text(
            value + max(top_10["Chart Value"]) * 0.01,
            bar.get_y() + bar.get_height() / 2,
            f"{value:,.2f}" if chart["scale"] != 1
            or chart["column"] == "Labour Productivity"
            else f"{value:,.0f}",
            va="center",
            fontsize=9
        )

    ax.set_title(
        chart["title"],
        fontsize=15,
        fontweight="bold",
        pad=18
    )

    ax.set_xlabel(chart["xlabel"])
    ax.set_ylabel("Indian State")

    ax.xaxis.grid(
        True,
        linestyle="--",
        alpha=0.3
    )

    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.margins(x=0.15)

    plt.tight_layout()

    output_path = output_dir / chart["filename"]

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    print("Saved:", output_path)

print("\nAll state comparison charts generated successfully!")
