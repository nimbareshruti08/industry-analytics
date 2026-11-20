
# ============================================================
# SCRIPT 21: OUTLIER AND INFLUENTIAL OBSERVATION ANALYSIS
# Project: CodeAlpha Industry Analytics
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path


# ============================================================
# 1. PROJECT PATHS AND DATA LOADING
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "state_characteristics_analysis.csv"
)

OUTPUT_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Exclude All India aggregate
df = df[df["State"] != "All India"].copy()

print("\nDATASET LOADED SUCCESSFULLY")
print("===========================")

print(f"Number of states/UTs: {len(df)}")

print("\nDataset preview:")
print(df.head())

print("\nDataset columns:")
print(df.columns.tolist())


# ============================================================
# 2. IQR OUTLIER DETECTION
# ============================================================

columns_to_analyze = [
    "Number Of Factories",
    "Number of Workers",
    "Invested Capital",
    "Value of Output",
    "Labour Productivity",
    "Output per Factory",
    "Net Profit Margin (%)"
]

print("\nOUTLIER DETECTION USING IQR")
print("===========================")

iqr_results = []

for column in columns_to_analyze:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    print(f"\nColumn: {column}")
    print(f"Lower Bound: {lower_bound:.2f}")
    print(f"Upper Bound: {upper_bound:.2f}")
    print(f"Number of Outliers: {len(outliers)}")

    if not outliers.empty:

        print("Outlier States:")

        print(
            outliers[["State", column]]
            .to_string(index=False)
        )

    else:

        print("No outliers detected.")

    outlier_names = ", ".join(
        outliers["State"].astype(str).tolist()
    )

    iqr_results.append({
        "Variable": column,
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "Lower Bound": lower_bound,
        "Upper Bound": upper_bound,
        "Number of Outliers": len(outliers),
        "Outlier States": outlier_names
    })


# Save IQR summary
iqr_results_df = pd.DataFrame(iqr_results)

iqr_results_df.to_csv(
    OUTPUT_DIR / "iqr_outlier_summary.csv",
    index=False
)

print("\nIQR summary saved successfully!")


# ============================================================
# 3. BOXPLOT VISUALIZATION
# ============================================================

print("\nGENERATING BOXPLOTS")
print("===================")

for column in columns_to_analyze:

    plt.figure(figsize=(10, 5))

    plt.boxplot(
        df[column].dropna(),
        orientation="horizontal",
        patch_artist=True
    )

    plt.title(f"Outlier Detection: {column}")
    plt.xlabel(column)

    plt.grid(
        axis="x",
        linestyle="--",
        alpha=0.5
    )

    filename = (
        column.lower()
        .replace(" ", "_")
        .replace("(", "")
        .replace(")", "")
        .replace("%", "percent")
    )

    plt.savefig(
        OUTPUT_DIR / f"{filename}_boxplot.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"{column} boxplot saved successfully!")


# ============================================================
# 4. COOK'S DISTANCE ANALYSIS USING NUMPY
# ============================================================

print("\nCOOK'S DISTANCE ANALYSIS")
print("=========================")

# Independent variable
x = df["Invested Capital"].to_numpy(dtype=float)

# Dependent variable
y = df["Value of Output"].to_numpy(dtype=float)

# Create regression design matrix with intercept
X = np.column_stack([
    np.ones(len(x)),
    x
])

n, p = X.shape

# Estimate regression coefficients
beta = np.linalg.lstsq(
    X,
    y,
    rcond=None
)[0]

# Calculate predicted values
y_pred = X @ beta

# Calculate residuals
residuals = y - y_pred

# Calculate Mean Squared Error
mse = np.sum(residuals ** 2) / (n - p)

# Calculate leverage
XtX_inverse = np.linalg.pinv(X.T @ X)

leverage = np.sum(
    (X @ XtX_inverse) * X,
    axis=1
)

# Calculate Cook's Distance
cooks_distance = (
    (residuals ** 2 / (p * mse))
    * (leverage / (1 - leverage) ** 2)
)

# Store Cook's Distance
df["Cooks Distance"] = cooks_distance

# Common screening threshold
threshold = 4 / n

print(f"Number of observations: {n}")
print(f"Number of regression parameters: {p}")
print(f"Cook's Distance threshold: {threshold:.4f}")

# Identify potentially influential states
influential_states = df[
    df["Cooks Distance"] > threshold
].copy()

influential_states = influential_states.sort_values(
    by="Cooks Distance",
    ascending=False
)

print(
    f"\nNumber of influential observations: "
    f"{len(influential_states)}"
)

if not influential_states.empty:

    print("\nPotentially Influential States:")

    print(
        influential_states[
            [
                "State",
                "Invested Capital",
                "Value of Output",
                "Cooks Distance"
            ]
        ].to_string(index=False)
    )

else:

    print("\nNo observations exceeded the screening threshold.")


# Save Cook's Distance results
cooks_results = df[
    [
        "State",
        "Invested Capital",
        "Value of Output",
        "Cooks Distance"
    ]
].sort_values(
    by="Cooks Distance",
    ascending=False
)

cooks_results.to_csv(
    OUTPUT_DIR / "cooks_distance_results.csv",
    index=False
)

print("\nCook's Distance results saved successfully!")


# ============================================================
# 5. COOK'S DISTANCE VISUALIZATION
# ============================================================

print("\nGENERATING COOK'S DISTANCE PLOT")
print("================================")

plt.figure(figsize=(12, 6))

observation_indices = np.arange(n)

plt.stem(
    observation_indices,
    cooks_distance
)

plt.axhline(
    y=threshold,
    linestyle="--",
    label=f"Screening threshold = {threshold:.4f}"
)

plt.title(
    "Cook's Distance - Influential Observation Analysis"
)

plt.xlabel("Observation Index")
plt.ylabel("Cook's Distance")

plt.legend()

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.savefig(
    OUTPUT_DIR / "cooks_distance_plot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Cook's Distance plot saved successfully!")


# ============================================================
# 6. CORRELATION SENSITIVITY ANALYSIS
# ============================================================

print("\nCORRELATION SENSITIVITY ANALYSIS")
print("================================")

# Original Pearson correlation
original_corr = df[
    ["Invested Capital", "Value of Output"]
].corr().iloc[0, 1]

print(f"Original Pearson Correlation: {original_corr:.6f}")

# Exclude flagged observations for comparison only
influential_state_names = influential_states["State"]

sensitivity_df = df[
    ~df["State"].isin(influential_state_names)
].copy()

print(
    f"\nNumber of observations excluded for comparison: "
    f"{len(influential_states)}"
)

print(
    f"Number of observations retained: "
    f"{len(sensitivity_df)}"
)

if len(sensitivity_df) >= 3:

    filtered_corr = sensitivity_df[
        ["Invested Capital", "Value of Output"]
    ].corr().iloc[0, 1]

    correlation_change = filtered_corr - original_corr

    print(
        f"\nCorrelation after excluding flagged states: "
        f"{filtered_corr:.6f}"
    )

    print(
        f"Change in correlation: "
        f"{correlation_change:.6f}"
    )

else:

    filtered_corr = np.nan
    correlation_change = np.nan

    print("\nInsufficient observations for comparison.")


# Save sensitivity analysis
sensitivity_results = pd.DataFrame({
    "Analysis": [
        "Original",
        "After excluding Cook's Distance flagged observations"
    ],
    "Number of Observations": [
        len(df),
        len(sensitivity_df)
    ],
    "Pearson Correlation": [
        original_corr,
        filtered_corr
    ]
})

sensitivity_results.to_csv(
    OUTPUT_DIR / "correlation_sensitivity_analysis.csv",
    index=False
)

print("\nSensitivity analysis saved successfully!")


# ============================================================
# 7. FINAL ANALYSIS SUMMARY
# ============================================================

print("\nFINAL ANALYSIS SUMMARY")
print("======================")

print(f"Total states/UTs analyzed: {len(df)}")

print(
    f"Total IQR variables analyzed: "
    f"{len(columns_to_analyze)}"
)

print(
    f"Total potentially influential observations: "
    f"{len(influential_states)}"
)

print(f"Cook's Distance threshold: {threshold:.4f}")

print("\nGENERATED FILES")
print("===============")

print("1. iqr_outlier_summary.csv")
print("2. cooks_distance_results.csv")
print("3. cooks_distance_plot.png")
print("4. correlation_sensitivity_analysis.csv")
print("5. Seven box plot images")

print("\nAnalysis completed successfully!")
