
# ============================================================
# PROJECT: INDUSTRY ANALYTICS
# SCRIPT 23: MULTIPLE LINEAR REGRESSION
# ============================================================


# ============================================================
# IMPORT LIBRARIES
# ============================================================

import pandas as pd
import numpy as np

from pathlib import Path

from sklearn.model_selection import (
    train_test_split,
    cross_validate,
    KFold
)

from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ============================================================
# 1. LOAD DATASET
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

df = pd.read_csv(DATA_PATH)

# Remove All India aggregate row
df = df[df["State"] != "All India"].copy()

print("\nDATASET LOADED SUCCESSFULLY")
print("===========================")

print("Number of states/UTs:", len(df))

print("\nDataset preview:")
print(df.head())


# ============================================================
# 2. SELECT REGRESSION VARIABLES
# ============================================================

features = [
    "Invested Capital",
    "Number Of Factories",
    "Number of Workers"
]

target = "Value of Output"

required_columns = ["State"] + features + [target]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing columns: {missing_columns}"
    )

# Convert columns to numeric
for col in features + [target]:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# Handle missing and infinite values
df = df.replace(
    [np.inf, -np.inf],
    np.nan
)

df = df.dropna(
    subset=required_columns
).copy()

X = df[features].to_numpy(dtype=float)
Y = df[target].to_numpy(dtype=float)

if len(df) < 6:
    raise ValueError(
        "Not enough observations for regression and 5-fold CV."
    )

print("\nREGRESSION VARIABLES")
print("====================")

print("Independent variables:", features)
print("Dependent variable:", target)

print("X shape:", X.shape)
print("Y shape:", Y.shape)


# ============================================================
# 3. BUILD MULTIPLE LINEAR REGRESSION MODEL
# ============================================================

X_with_intercept = np.column_stack([
    np.ones(len(X)),
    X
])

coefficients = np.linalg.lstsq(
    X_with_intercept,
    Y,
    rcond=None
)[0]

intercept = coefficients[0]
slopes = coefficients[1:]

predicted_output = (
    X_with_intercept @ coefficients
)

print("\nMULTIPLE LINEAR REGRESSION MODEL")
print("================================")

print(f"Intercept: {intercept:.4f}")

for feature, coefficient in zip(features, slopes):
    print(f"{feature}: {coefficient:.6f}")


# ============================================================
# 4. MODEL PERFORMANCE METRICS
# ============================================================

residuals = Y - predicted_output

ss_total = np.sum(
    (Y - np.mean(Y)) ** 2
)

ss_residual = np.sum(
    residuals ** 2
)

r_squared = 1 - (
    ss_residual / ss_total
)

n = len(Y)
k = X.shape[1]

adjusted_r_squared = 1 - (
    (1 - r_squared)
    * (n - 1)
    / (n - k - 1)
)

mae = mean_absolute_error(
    Y,
    predicted_output
)

mse = mean_squared_error(
    Y,
    predicted_output
)

rmse = np.sqrt(mse)

print("\nMODEL PERFORMANCE")
print("=================")

print(f"R-squared: {r_squared:.6f}")
print(f"Adjusted R-squared: {adjusted_r_squared:.6f}")
print(f"MAE: {mae:.2f}")
print(f"MSE: {mse:.2f}")
print(f"RMSE: {rmse:.2f}")


# ============================================================
# 5. PREDICTOR CORRELATION ANALYSIS
# ============================================================

correlation_matrix = df[features].corr()

print("\nPREDICTOR CORRELATION MATRIX")
print("============================")

print(correlation_matrix.round(3))

correlation_matrix.to_csv(
    OUTPUT_DIR / "multiple_regression_correlation.csv"
)

print("\nCorrelation matrix saved successfully!")


# ============================================================
# 6. VARIANCE INFLATION FACTOR (VIF)
# ============================================================

print("\nVARIANCE INFLATION FACTOR (VIF)")
print("================================")

vif_results = []

for i, feature in enumerate(features):

    y_aux = X[:, i]

    other_features = np.delete(
        X,
        i,
        axis=1
    )

    other_features = np.column_stack([
        np.ones(len(other_features)),
        other_features
    ])

    beta = np.linalg.lstsq(
        other_features,
        y_aux,
        rcond=None
    )[0]

    predicted_aux = (
        other_features @ beta
    )

    ss_total_aux = np.sum(
        (y_aux - np.mean(y_aux)) ** 2
    )

    ss_residual_aux = np.sum(
        (y_aux - predicted_aux) ** 2
    )

    if ss_total_aux == 0:
        vif = np.inf

    else:

        r_squared_aux = 1 - (
            ss_residual_aux / ss_total_aux
        )

        r_squared_aux = np.clip(
            r_squared_aux,
            0,
            1
        )

        if r_squared_aux >= 1:
            vif = np.inf
        else:
            vif = 1 / (1 - r_squared_aux)

    vif_results.append({
        "Feature": feature,
        "VIF": vif
    })

vif_df = pd.DataFrame(vif_results)

print(vif_df.to_string(index=False))

vif_df.to_csv(
    OUTPUT_DIR / "vif_results.csv",
    index=False
)

print("\nVIF results saved successfully!")


# ============================================================
# 7. COMPARE PREDICTOR COMBINATIONS
# ============================================================

model_combinations = {
    "Capital + Factories": [
        "Invested Capital",
        "Number Of Factories"
    ],

    "Capital + Workers": [
        "Invested Capital",
        "Number of Workers"
    ]
}

comparison_results = []

for model_name, selected_features in model_combinations.items():

    X_model = df[
        selected_features
    ].to_numpy(dtype=float)

    X_model = np.column_stack([
        np.ones(len(X_model)),
        X_model
    ])

    beta = np.linalg.lstsq(
        X_model,
        Y,
        rcond=None
    )[0]

    predictions = X_model @ beta

    errors = Y - predictions

    ss_total_model = np.sum(
        (Y - np.mean(Y)) ** 2
    )

    ss_residual_model = np.sum(
        errors ** 2
    )

    r2 = 1 - (
        ss_residual_model / ss_total_model
    )

    n_model = len(Y)
    k_model = len(selected_features)

    adjusted_r2 = 1 - (
        (1 - r2)
        * (n_model - 1)
        / (n_model - k_model - 1)
    )

    model_mae = np.mean(
        np.abs(errors)
    )

    model_rmse = np.sqrt(
        np.mean(errors ** 2)
    )

    comparison_results.append({
        "Model": model_name,
        "R-squared": r2,
        "Adjusted R-squared": adjusted_r2,
        "MAE": model_mae,
        "RMSE": model_rmse
    })

comparison_df = pd.DataFrame(
    comparison_results
)

print("\nREGRESSION MODEL COMPARISON")
print("===========================")

print(comparison_df.to_string(index=False))

comparison_df.to_csv(
    OUTPUT_DIR / "regression_model_comparison.csv",
    index=False
)

print("\nModel comparison saved successfully!")


# ============================================================
# 8. TRAIN / TEST SPLIT
# ============================================================

print("\nTRAIN / TEST SPLIT")
print("==================")

selected_features = [
    "Invested Capital",
    "Number of Workers"
]

X_selected = df[selected_features]
Y_selected = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X_selected,
    Y_selected,
    test_size=0.20,
    random_state=42
)

print("Training observations:", len(X_train))
print("Testing observations:", len(X_test))


# ============================================================
# 9. TRAIN AND EVALUATE MODEL
# ============================================================

model = LinearRegression()

model.fit(
    X_train,
    y_train
)

y_pred = model.predict(X_test)

test_r2 = r2_score(
    y_test,
    y_pred
)

test_mae = mean_absolute_error(
    y_test,
    y_pred
)

test_mse = mean_squared_error(
    y_test,
    y_pred
)

test_rmse = np.sqrt(test_mse)

print("\nTEST SET PERFORMANCE")
print("====================")

print(f"R-squared: {test_r2:.6f}")
print(f"MAE: {test_mae:.2f}")
print(f"MSE: {test_mse:.2f}")
print(f"RMSE: {test_rmse:.2f}")


# ============================================================
# 10. ACTUAL VS PREDICTED TEST OUTPUT
# ============================================================

test_results = pd.DataFrame({
    "State": df.loc[y_test.index, "State"].values,
    "Actual Output": y_test.values,
    "Predicted Output": y_pred,
    "Residual": y_test.values - y_pred
})

print("\nACTUAL VS PREDICTED TEST OUTPUT")
print("===============================")

print(
    test_results.to_string(index=False)
)

test_results.to_csv(
    OUTPUT_DIR / "multiple_regression_test_predictions.csv",
    index=False
)

print("\nTest predictions saved successfully!")


# ============================================================
# 11. SAVE MODEL PERFORMANCE SUMMARY
# ============================================================

performance_summary = pd.DataFrame({
    "Metric": [
        "Training R-squared",
        "Training Adjusted R-squared",
        "Training MAE",
        "Training MSE",
        "Training RMSE",
        "Test R-squared",
        "Test MAE",
        "Test MSE",
        "Test RMSE"
    ],

    "Value": [
        r_squared,
        adjusted_r_squared,
        mae,
        mse,
        rmse,
        test_r2,
        test_mae,
        test_mse,
        test_rmse
    ]
})

performance_summary.to_csv(
    OUTPUT_DIR / "multiple_regression_performance.csv",
    index=False
)

print("\nPerformance summary saved successfully!")


# ============================================================
# 12. FIVE-FOLD CROSS-VALIDATION
# ============================================================

print("\n5-FOLD CROSS-VALIDATION")
print("=======================")

X_cv = df[
    selected_features
]

y_cv = df[target]

kfold = KFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

cv_model = LinearRegression()

cv_results = cross_validate(
    cv_model,
    X_cv,
    y_cv,
    cv=kfold,
    scoring={
        "r2": "r2",
        "mae": "neg_mean_absolute_error",
        "mse": "neg_mean_squared_error"
    },
    return_train_score=True
)

cv_r2 = cv_results["test_r2"]

cv_mae = -cv_results["test_mae"]

cv_mse = -cv_results["test_mse"]

cv_rmse = np.sqrt(cv_mse)

fold_results = pd.DataFrame({
    "Fold": range(1, 6),
    "R-squared": cv_r2,
    "MAE": cv_mae,
    "MSE": cv_mse,
    "RMSE": cv_rmse
})

print("\nINDIVIDUAL FOLD RESULTS")
print("=======================")

print(
    fold_results.to_string(index=False)
)

mean_cv_r2 = np.mean(cv_r2)
std_cv_r2 = np.std(cv_r2, ddof=1)

mean_cv_mae = np.mean(cv_mae)
mean_cv_rmse = np.mean(cv_rmse)

print("\nAVERAGE CROSS-VALIDATION PERFORMANCE")
print("=====================================")

print(f"Mean R-squared: {mean_cv_r2:.6f}")
print(f"Std R-squared: {std_cv_r2:.6f}")
print(f"Mean MAE: {mean_cv_mae:.2f}")
print(f"Mean RMSE: {mean_cv_rmse:.2f}")

fold_results.to_csv(
    OUTPUT_DIR / "cross_validation_results.csv",
    index=False
)

cv_summary = pd.DataFrame({
    "Metric": [
        "Mean R-squared",
        "Standard Deviation R-squared",
        "Mean MAE",
        "Mean RMSE"
    ],

    "Value": [
        mean_cv_r2,
        std_cv_r2,
        mean_cv_mae,
        mean_cv_rmse
    ]
})

cv_summary.to_csv(
    OUTPUT_DIR / "cross_validation_summary.csv",
    index=False
)

print("\nCross-validation results saved successfully!")


# ============================================================
# 13. COMPLETION
# ============================================================

print("\nMULTIPLE LINEAR REGRESSION COMPLETED")
print("====================================")

print("All analysis results have been saved.")

print(f"Output directory: {OUTPUT_DIR}")
