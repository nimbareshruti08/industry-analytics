
# ============================================================
# SCRIPT 22: REGRESSION ANALYSIS
# Project: CodeAlpha Industry Analytics
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from scipy import stats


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

print("\nSelected columns:")
print(
    df[
        ["State", "Invested Capital", "Value of Output"]
    ].head()
)

# ============================================================
# 2. SIMPLE LINEAR REGRESSION
# ============================================================

print("\nLINEAR REGRESSION ANALYSIS")
print("==========================")

# Independent variable (X)
X = df["Invested Capital"].to_numpy(dtype=float)

# Dependent variable (Y)
Y = df["Value of Output"].to_numpy(dtype=float)

# Calculate slope and intercept using least squares
slope, intercept, r_value, p_value, std_err = stats.linregress(X, Y)

# Predicted output
predicted_output = intercept + slope * X

# Print regression results
print(f"Regression Slope: {slope:.6f}")
print(f"Regression Intercept: {intercept:.2f}")
print(f"Correlation Coefficient: {r_value:.6f}")
print(f"R-squared: {r_value ** 2:.6f}")
print(f"P-value: {p_value:.6e}")
print(f"Standard Error: {std_err:.6f}")

print("\nREGRESSION EQUATION")
print("===================")

print(
    f"Value of Output = {intercept:.2f} "
    f"+ ({slope:.6f} * Invested Capital)"
)

# ============================================================
# 3. REGRESSION VISUALIZATION
# ============================================================

print("\nGENERATING REGRESSION PLOT")
print("==========================")

plt.figure(figsize=(10, 6))

# Actual observations
plt.scatter(
    X,
    Y,
    alpha=0.7,
    label="Actual Observations"
)

# Regression line
plt.plot(
    X,
    predicted_output,
    color="red",
    linewidth=2,
    label="Regression Line"
)

plt.title(
    "Invested Capital vs Value of Output - Linear Regression"
)

plt.xlabel("Invested Capital")
plt.ylabel("Value of Output")

plt.legend()
plt.grid(alpha=0.3)

plt.savefig(
    OUTPUT_DIR / "invested_capital_regression.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Regression plot saved successfully!")

# ============================================================
# 4. RESIDUAL ANALYSIS
# ============================================================

print("\nRESIDUAL ANALYSIS")
print("=================")

# Calculate residuals
residuals = Y - predicted_output

# Create results DataFrame
regression_results = pd.DataFrame({
    "State": df["State"],
    "Actual Output": Y,
    "Predicted Output": predicted_output,
    "Residual": residuals
})

# Display prediction results
print("\nACTUAL VS PREDICTED OUTPUT")
print("==========================")

print(
    regression_results
    .round(2)
    .to_string(index=False)
)

# Calculate error metrics
mae = np.mean(np.abs(residuals))
mse = np.mean(residuals ** 2)
rmse = np.sqrt(mse)

print("\nREGRESSION ERROR METRICS")
print("=======================")

print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")

# Save prediction results
regression_results.to_csv(
    OUTPUT_DIR / "regression_predictions.csv",
    index=False
)

print("\nRegression predictions saved successfully!")

# ============================================================
# 5. RESIDUAL VISUALIZATION
# ============================================================

print("\nGENERATING RESIDUAL PLOTS")
print("=========================")

# Residuals vs Predicted Output
plt.figure(figsize=(10, 6))

plt.scatter(
    predicted_output,
    residuals,
    alpha=0.7
)

plt.axhline(
    y=0,
    color="red",
    linestyle="--",
    label="Zero Residual"
)

plt.title("Residuals vs Predicted Output")
plt.xlabel("Predicted Output")
plt.ylabel("Residuals")
plt.legend()
plt.grid(alpha=0.3)

plt.savefig(
    OUTPUT_DIR / "regression_residuals_plot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# Residual Distribution
plt.figure(figsize=(10, 6))

plt.hist(
    residuals,
    bins=12,
    edgecolor="black"
)

plt.axvline(
    x=0,
    color="red",
    linestyle="--"
)

plt.title("Distribution of Regression Residuals")
plt.xlabel("Residual")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)

plt.savefig(
    OUTPUT_DIR / "regression_residual_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Residual vs Predicted plot saved successfully!")
print("Residual distribution plot saved successfully!")

# ============================================================
# 6. REGRESSION DIAGNOSTIC TESTS
# ============================================================

print("\nREGRESSION DIAGNOSTIC TESTS")
print("===========================")

# 1. Normality test using Shapiro-Wilk
shapiro_stat, shapiro_p = stats.shapiro(residuals)

print("\nSHAPIRO-WILK NORMALITY TEST")
print("---------------------------")
print(f"Test Statistic: {shapiro_stat:.6f}")
print(f"P-value: {shapiro_p:.6e}")

if shapiro_p > 0.05:
    print("Result: No significant evidence against normality.")
else:
    print("Result: Evidence that residuals are not normally distributed.")


# 2. Breusch-Pagan test for heteroscedasticity
# Implemented using auxiliary regression and an LM statistic.

Z = np.column_stack([
    np.ones(len(predicted_output)),
    predicted_output
])

aux_beta = np.linalg.lstsq(
    Z,
    residuals ** 2,
    rcond=None
)[0]

aux_predicted = Z @ aux_beta

ss_total = np.sum(
    (residuals ** 2 - np.mean(residuals ** 2)) ** 2
)

ss_residual = np.sum(
    (residuals ** 2 - aux_predicted) ** 2
)

aux_r_squared = 1 - (ss_residual / ss_total)

bp_stat = len(residuals) * aux_r_squared

bp_p = stats.chi2.sf(bp_stat, df=1)

print("\nBREUSCH-PAGAN HETEROSCEDASTICITY TEST")
print("-------------------------------------")
print(f"LM Statistic: {bp_stat:.6f}")
print(f"P-value: {bp_p:.6e}")

if bp_p > 0.05:
    print("Result: No significant evidence of heteroscedasticity.")
else:
    print("Result: Evidence of heteroscedasticity.")


# 3. Residual mean check
print("\nRESIDUAL MEAN CHECK")
print("-------------------")
print(f"Mean Residual: {np.mean(residuals):.6f}")

print("\nRegression diagnostics completed!")
diagnostics = pd.DataFrame({
    "Test": [
        "Shapiro-Wilk Normality Test",
        "Breusch-Pagan Heteroscedasticity Test",
        "Mean Residual"
    ],
    "Statistic": [
        shapiro_stat,
        bp_stat,
        np.mean(residuals)
    ],
    "P-value": [
        shapiro_p,
        bp_p,
        np.nan
    ],
    "Interpretation": [
        "Residuals are not normally distributed",
        "Evidence of heteroscedasticity",
        "Residual mean is approximately zero"
    ]
})

diagnostics.to_csv(
    "visualizations/regression_diagnostics.csv",
    index=False
)

print("\nRegression diagnostics saved successfully!")