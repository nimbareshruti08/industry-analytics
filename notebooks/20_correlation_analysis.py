
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from pathlib import Path
from scipy.stats import pearsonr, spearmanr

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = (
    BASE_DIR / "data" / "processed" /
    "state_characteristics_analysis.csv"
)

output_dir = BASE_DIR / "visualizations"
output_dir.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(input_file)

# Exclude All India aggregate
df = df[df["State"] != "All India"].copy()

print("\nDATASET LOADED SUCCESSFULLY")
print("Number of states/UTs:", len(df))


# ==========================================
# 3. FACTORIES VS OUTPUT CORRELATION
# ==========================================

factory_data = df[
    ["Number Of Factories", "Value of Output"]
]

factory_correlation = factory_data.corr(method="pearson")
factory_spearman = factory_data.corr(method="spearman")

factory_output_value = factory_correlation.iloc[0, 1]
factory_spearman_value = factory_spearman.iloc[0, 1]

print("\nCORRELATION BETWEEN FACTORIES AND OUTPUT")
print("=========================================")
print(factory_correlation)
print(f"Pearson Correlation: {factory_output_value:.6f}")
print(f"Spearman Correlation: {factory_spearman_value:.6f}")


# ==========================================
# 4. FACTORIES VS OUTPUT: HYPOTHESIS TESTING
# ==========================================

factory_pearson_stat, factory_pearson_p = pearsonr(
    factory_data["Number Of Factories"],
    factory_data["Value of Output"]
)

factory_spearman_stat, factory_spearman_p = spearmanr(
    factory_data["Number Of Factories"],
    factory_data["Value of Output"]
)

print("\nFACTORIES VS OUTPUT: HYPOTHESIS TESTING")
print("=======================================")
print(f"Pearson p-value: {factory_pearson_p:.4e}")
print(f"Spearman p-value: {factory_spearman_p:.4e}")


# ==========================================
# 5. WORKERS VS OUTPUT CORRELATION
# ==========================================

worker_data = df[
    ["Number of Workers", "Value of Output"]
]

worker_correlation = worker_data.corr(method="pearson")
worker_spearman = worker_data.corr(method="spearman")

worker_output_value = worker_correlation.iloc[0, 1]
worker_spearman_value = worker_spearman.iloc[0, 1]

print("\nCORRELATION BETWEEN WORKERS AND OUTPUT")
print("======================================")
print(worker_correlation)
print(f"Pearson Correlation: {worker_output_value:.6f}")
print(f"Spearman Correlation: {worker_spearman_value:.6f}")


# ==========================================
# 6. WORKERS VS OUTPUT: HYPOTHESIS TESTING
# ==========================================

worker_pearson_stat, worker_pearson_p = pearsonr(
    worker_data["Number of Workers"],
    worker_data["Value of Output"]
)

worker_spearman_stat, worker_spearman_p = spearmanr(
    worker_data["Number of Workers"],
    worker_data["Value of Output"]
)

print("\nWORKERS VS OUTPUT: HYPOTHESIS TESTING")
print("======================================")
print(f"Pearson p-value: {worker_pearson_p:.4e}")
print(f"Spearman p-value: {worker_spearman_p:.4e}")


# ==========================================
# 7. INVESTED CAPITAL VS OUTPUT CORRELATION
# ==========================================

capital_data = df[
    ["Invested Capital", "Value of Output"]
]

capital_correlation = capital_data.corr(method="pearson")
capital_spearman = capital_data.corr(method="spearman")

capital_output_value = capital_correlation.iloc[0, 1]
capital_spearman_value = capital_spearman.iloc[0, 1]

print("\nCORRELATION BETWEEN INVESTED CAPITAL AND OUTPUT")
print("===============================================")
print(capital_correlation)
print(f"Pearson Correlation: {capital_output_value:.6f}")
print(f"Spearman Correlation: {capital_spearman_value:.6f}")


# ==========================================
# 8. INVESTED CAPITAL VS OUTPUT: HYPOTHESIS TESTING
# ==========================================

capital_pearson_stat, capital_pearson_p = pearsonr(
    capital_data["Invested Capital"],
    capital_data["Value of Output"]
)

capital_spearman_stat, capital_spearman_p = spearmanr(
    capital_data["Invested Capital"],
    capital_data["Value of Output"]
)

print("\nINVESTED CAPITAL VS OUTPUT: HYPOTHESIS TESTING")
print("==============================================")
print(f"Pearson p-value: {capital_pearson_p:.4e}")
print(f"Spearman p-value: {capital_spearman_p:.4e}")


# ==========================================
# 9. SCATTER PLOT FUNCTION
# ==========================================

def create_scatter_plot(x, y, title, xlabel, filename):

    plt.figure(figsize=(10, 6))

    plt.scatter(x, y, alpha=0.7)

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Value of Output (₹ Lakh)")

    ax = plt.gca()

    ax.xaxis.set_major_formatter(
        ticker.FuncFormatter(lambda x, pos: f"{x:,.0f}")
    )

    ax.yaxis.set_major_formatter(
        ticker.FuncFormatter(lambda y, pos: f"{y:,.0f}")
    )

    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        output_dir / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()

    print(f"{filename} saved successfully!")


# ==========================================
# 10. GENERATE VISUALIZATIONS
# ==========================================

create_scatter_plot(
    df["Number Of Factories"],
    df["Value of Output"],
    "Relationship Between Number of Factories and Output",
    "Number of Factories",
    "factories_vs_output_scatter.png"
)

create_scatter_plot(
    df["Number of Workers"],
    df["Value of Output"],
    "Relationship Between Manufacturing Workers and Output",
    "Number of Workers",
    "workers_vs_output_scatter.png"
)

create_scatter_plot(
    df["Invested Capital"],
    df["Value of Output"],
    "Relationship Between Invested Capital and Output",
    "Invested Capital (₹ Lakh)",
    "invested_capital_vs_output_scatter.png"
)


# ==========================================
# 11. FINAL CORRELATION SUMMARY
# ==========================================

print("\nCORRELATION ANALYSIS SUMMARY")
print("============================")

print("\nPEARSON CORRELATION")
print("-------------------")
print(f"Factories vs Output: {factory_output_value:.6f}")
print(f"Workers vs Output: {worker_output_value:.6f}")
print(f"Invested Capital vs Output: {capital_output_value:.6f}")

print("\nSPEARMAN CORRELATION")
print("--------------------")
print(f"Factories vs Output: {factory_spearman_value:.6f}")
print(f"Workers vs Output: {worker_spearman_value:.6f}")
print(f"Invested Capital vs Output: {capital_spearman_value:.6f}")


# ==========================================
# 12. STATISTICAL SIGNIFICANCE INTERPRETATION
# ==========================================

alpha = 0.05

tests = {
    "Factories vs Output": (
        factory_pearson_p,
        factory_spearman_p
    ),
    "Workers vs Output": (
        worker_pearson_p,
        worker_spearman_p
    ),
    "Invested Capital vs Output": (
        capital_pearson_p,
        capital_spearman_p
    )
}

print("\nSTATISTICAL SIGNIFICANCE RESULTS")
print("================================")
print(f"Significance level (alpha): {alpha}")

for relationship, (p_pearson, p_spearman) in tests.items():

    print(f"\n{relationship}")

    if p_pearson < alpha:
        print("Pearson: Statistically Significant")
    else:
        print("Pearson: Not Statistically Significant")

    if p_spearman < alpha:
        print("Spearman: Statistically Significant")
    else:
        print("Spearman: Not Statistically Significant")


print("\nAnalysis completed successfully!")
