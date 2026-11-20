
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. LOAD PROCESSED DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR / "data" / "processed" /
    "organisation_type_kpis.csv"
)

visual_dir = BASE_DIR / "visualizations"
visual_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(file_path)

# Shorten long labels for better chart readability
df["Organisation Type"] = (
    df["Organisation Type"]
    .str.replace("Non-Governmet Company", "Non-Govt. Company")
    .str.replace("Governmet Company", "Govt. Company")
    .str.replace("Individual Proprietorship", "Individual Proprietorship")
)

# ==========================================
# 2. HELPER FUNCTION FOR BAR CHARTS
# ==========================================

def create_bar_chart(
    data,
    value_column,
    title,
    ylabel,
    filename,
    divisor=1,
    value_format=None
):
    data = data.sort_values(
        value_column,
        ascending=False
    )

    fig, ax = plt.subplots(figsize=(12, 7))

    values = data[value_column] / divisor

    bars = ax.barh(
        data["Organisation Type"],
        values
    )

    ax.invert_yaxis()

    ax.set_title(
        title,
        fontsize=15,
        fontweight="bold",
        pad=15
    )

    ax.set_xlabel(ylabel, fontsize=11)

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.3
    )

    ax.set_axisbelow(True)

    # Add value labels
    for bar, value in zip(bars, values):
        if value_format == "comma":
            label = f"{value:,.2f}"
        elif value_format == "percent":
            label = f"{value:.2f}%"
        else:
            label = f"{value:.2f}"

        ax.text(
            bar.get_width(),
            bar.get_y() + bar.get_height() / 2,
            f" {label}",
            va="center",
            fontsize=9
        )

    plt.tight_layout()

    plt.savefig(
        visual_dir / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)


# ==========================================
# 3. FACTORY DISTRIBUTION
# ==========================================

create_bar_chart(
    df,
    "Factories",
    "Manufacturing Factories by Organisation Type",
    "Number of Factories",
    "organisation_factory_distribution.png",
    value_format="comma"
)

# ==========================================
# 4. EMPLOYMENT DISTRIBUTION
# ==========================================

create_bar_chart(
    df,
    "Workers",
    "Manufacturing Employment by Organisation Type",
    "Workers (Lakhs)",
    "organisation_employment_distribution.png",
    divisor=100000,
    value_format="comma"
)

# ==========================================
# 5. NET VALUE ADDED
# ==========================================

create_bar_chart(
    df,
    "Net Value Added",
    "Net Value Added by Organisation Type",
    "Net Value Added (₹ crore)",
    "organisation_net_value_added.png",
    divisor=100,
    value_format="comma"
)

# ==========================================
# 6. LABOUR PRODUCTIVITY
# ==========================================

create_bar_chart(
    df,
    "Labour Productivity",
    "Labour Productivity by Organisation Type",
    "Net Value Added per Worker (₹ lakh)",
    "organisation_labour_productivity.png",
    value_format="comma"
)

# ==========================================
# 7. VALUE ADDED RATIO
# ==========================================

create_bar_chart(
    df,
    "Value Added Ratio (%)",
    "Value Added Ratio by Organisation Type",
    "Value Added Ratio (%)",
    
    "organisation_value_added_ratio.png",
    value_format="percent"
)

# ==========================================
# 8. COMPLETION
# ==========================================

print("\nORGANISATION VISUALIZATIONS COMPLETED!")
print("Five charts saved successfully.")
print("Output folder:", visual_dir)
