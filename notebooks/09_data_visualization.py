
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. PROJECT SETUP
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR / "data" / "processed" / "manufacturing_kpis.csv"
)

output_dir = BASE_DIR / "visualizations"
output_dir.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print("Total industry records:", len(df))


# ==========================================
# 2. CHART 1: LABOUR PRODUCTIVITY
# ==========================================

top_10 = df.nlargest(
    10, "Labour Productivity"
).sort_values("Labour Productivity")

fig, ax = plt.subplots(figsize=(14, 8))

bars = ax.barh(
    top_10["Description"],
    top_10["Labour Productivity"]
)

# Display values
for bar in bars:
    value = bar.get_width()

    ax.text(
        value + 1,
        bar.get_y() + bar.get_height() / 2,
        f"{value:.2f}",
        va="center",
        fontsize=9
    )

ax.set_title(
    "Labour Productivity Across India's Manufacturing Industries",
    fontsize=15,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Net Value Added per Worker (₹ lakh)")
ax.set_ylabel("Manufacturing Industry")

ax.xaxis.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()

# Save Chart 1
chart1_path = output_dir / "top_10_labour_productivity.png"

fig.savefig(
    chart1_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart 1 saved:", chart1_path)

plt.close(fig)


# ==========================================
# 3. CHART 2: NET VALUE ADDED
# ==========================================

top_nva = df.nlargest(
    10, "Net Value Added"
).sort_values("Net Value Added")

fig, ax = plt.subplots(figsize=(14, 8))

# Convert ₹ lakh into ₹ crore
nva_crore = top_nva["Net Value Added"] / 100000

bars = ax.barh(
    top_nva["Description"],
    nva_crore
)

# Display values
for bar in bars:
    value = bar.get_width()

    ax.text(
        value + 0.2,
        bar.get_y() + bar.get_height() / 2,
        f"{value:.2f}",
        va="center",
        fontsize=9
    )

ax.set_title(
    "Top 10 Manufacturing Industries by Net Value Added",
    fontsize=15,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Net Value Added (₹ crore)")
ax.set_ylabel("Manufacturing Industry")

ax.xaxis.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()

# Save Chart 2
chart2_path = output_dir / "top_10_net_value_added.png"

fig.savefig(
    chart2_path,
    dpi=300,
    bbox_inches="tight"
)

print("Chart 2 saved:", chart2_path)

# Display second chart
plt.show()

plt.close(fig)


# ==========================================
# 4. COMPLETION MESSAGE
# ==========================================

print("\n================================")
print("DATA VISUALIZATION COMPLETED")
print("================================")

print("1. top_10_labour_productivity.png")
print("2. top_10_net_value_added.png")

print("\nBoth charts saved successfully!")


# ==========================================
# 5. CHART 3: TOTAL OUTPUT
# ==========================================

top_output = df.nlargest(
    10, "Total Output"
).sort_values("Total Output")

fig, ax = plt.subplots(figsize=(14, 8))

# Convert ₹ lakh into ₹ crore
output_crore = top_output["Total Output"] / 100000

bars = ax.barh(
    top_output["Description"],
    output_crore
)

# Display values
for bar in bars:
    value = bar.get_width()

    ax.text(
        value + 0.5,
        bar.get_y() + bar.get_height() / 2,
        f"{value:.2f}",
        va="center",
        fontsize=9
    )

ax.set_title(
    "Top 10 Manufacturing Industries by Total Output",
    fontsize=15,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Total Output (₹ crore)")
ax.set_ylabel("Manufacturing Industry")

ax.xaxis.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()

# Save Chart 3
chart3_path = output_dir / "top_10_total_output.png"

fig.savefig(
    chart3_path,
    dpi=300,
    bbox_inches="tight"
)

print("Chart 3 saved:", chart3_path)

plt.show()
plt.close(fig)

# ==========================================
# 6. CHART 4: VALUE ADDED RATIO
# ==========================================

top_value_ratio = df.nlargest(
    10, "Value Added Ratio (%)"
).sort_values("Value Added Ratio (%)")

fig, ax = plt.subplots(figsize=(14, 8))

bars = ax.barh(
    top_value_ratio["Description"],
    top_value_ratio["Value Added Ratio (%)"]
)

# Display percentage labels
for bar in bars:
    value = bar.get_width()

    ax.text(
        value + 0.3,
        bar.get_y() + bar.get_height() / 2,
        f"{value:.2f}%",
        va="center",
        fontsize=9
    )

ax.set_title(
    "Top 10 Manufacturing Industries by Value Added Ratio",
    fontsize=15,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Net Value Added / Total Output (%)")
ax.set_ylabel("Manufacturing Industry")

ax.xaxis.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()

# Save Chart 4
chart4_path = output_dir / "top_10_value_added_ratio.png"

fig.savefig(
    chart4_path,
    dpi=300,
    bbox_inches="tight"
)

print("Chart 4 saved:", chart4_path)

plt.show()
plt.close(fig)

# ==========================================
# 7. CHART 5: INPUT-TO-OUTPUT RATIO
# ==========================================

top_input_ratio = df.nlargest(
    10, "Input to Output Ratio (%)"
).sort_values("Input to Output Ratio (%)")

fig, ax = plt.subplots(figsize=(16, 8))

bars = ax.barh(
    top_input_ratio["Description"],
    top_input_ratio["Input to Output Ratio (%)"]
)

for bar in bars:
    value = bar.get_width()

    ax.text(
        value + 0.3,
        bar.get_y() + bar.get_height() / 2,
        f"{value:.2f}%",
        va="center",
        fontsize=9
    )
ax.set_title(
    "Top 10 Industries by Input-to-Output Ratio",
    fontsize=16,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Total Input / Total Output (%)")
ax.set_ylabel("Manufacturing Industry")

ax.xaxis.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.subplots_adjust(top=0.90)

chart5_path = output_dir / "top_10_input_output_ratio.png"

fig.savefig(
    chart5_path,
    dpi=300,
    bbox_inches="tight"
)

print("Chart 5 saved:", chart5_path)

plt.show()
plt.close(fig)

# ==========================================
# 8. CHART 6: CAPITAL INTENSITY
# ==========================================

top_capital = df.nlargest(
    10, "Capital Intensity"
).sort_values("Capital Intensity")

fig, ax = plt.subplots(figsize=(16, 8))

bars = ax.barh(
    top_capital["Description"],
    top_capital["Capital Intensity"]
)

# Add numerical labels
for bar in bars:
    value = bar.get_width()

    ax.text(
        value + 5,
        bar.get_y() + bar.get_height() / 2,
        f"{value:.2f}",
        va="center",
        fontsize=9
    )

ax.set_title(
    "Top 10 Industries by Capital Intensity",
    fontsize=16,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Invested Capital per Worker (₹ lakh)")
ax.set_ylabel("Manufacturing Industry")

ax.xaxis.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()

# Save Chart 6
chart6_path = output_dir / "top_10_capital_intensity.png"

fig.savefig(
    chart6_path,
    dpi=300,
    bbox_inches="tight"
)

print("Chart 6 saved:", chart6_path)

plt.show()
plt.close(fig)

# ==========================================
# 9. CHART 7: TOP 10 INDUSTRIES BY WORKERS
# ==========================================

top_workers = df.nlargest(
    10, "Workers"
).sort_values("Workers")

fig, ax = plt.subplots(figsize=(16, 8))

bars = ax.barh(
    top_workers["Description"],
    top_workers["Workers"] / 100000
)

for bar in bars:
    value = bar.get_width()

    ax.text(
        value + 0.05,
        bar.get_y() + bar.get_height() / 2,
        f"{value:.2f}",
        va="center",
        fontsize=9
    )

ax.set_title(
    "Top 10 Manufacturing Industries by Employment",
    fontsize=16,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Number of Workers (Lakhs)")
ax.set_ylabel("Manufacturing Industry")

ax.xaxis.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()

chart7_path = output_dir / "top_10_industries_by_workers.png"

fig.savefig(
    chart7_path,
    dpi=300,
    bbox_inches="tight"
)

print("Chart 7 saved:", chart7_path)

plt.show()
plt.close(fig)
