# Regression Analysis — Findings and Business Insights

## 1. Objective

The objective of this analysis is to examine the relationship between industrial investment, factory count, workforce size, and value of industrial output across 36 Indian states and union territories.

The analysis uses simple and multiple linear regression to explore how these industrial characteristics are associated with output.

## 2. Simple Linear Regression

**Target variable:** Value of Output  
**Predictor:** Invested Capital

Key results:

- Pearson correlation: 0.9757
- R-squared: 0.9520
- Slope: 2.2180
- P-value: 5.27 × 10⁻²⁴

### Interpretation

Invested Capital has a strong positive linear association with Value of Output in this dataset. The model explains approximately 95.2% of the observed variation in output within the sample.

This does not establish that increasing investment alone causes output to increase.

## 3. Multiple Linear Regression

The full model used three predictors:

- Invested Capital
- Number of Factories
- Number of Workers

Key results:

- R-squared: 0.9800
- Adjusted R-squared: 0.9781
- MAE: approximately 4.99 million
- RMSE: approximately 8.71 million

### Multicollinearity

The Variance Inflation Factors (VIF) were:

| Predictor | VIF |
|---|---:|
| Invested Capital | 4.63 |
| Number of Factories | 28.94 |
| Number of Workers | 32.66 |

Factory count and workforce size have very high VIF values. This indicates severe multicollinearity, making their individual regression coefficients difficult to interpret reliably.

## 4. Model Evaluation

The Capital + Workers model was evaluated using a train/test split and five-fold cross-validation.

### Test-set performance

- Test R-squared: 0.7029
- MAE: approximately 13.50 million
- RMSE: approximately 26.25 million

### Five-fold cross-validation

- Mean R-squared: 0.8920
- Standard deviation of R-squared: 0.1133
- Mean MAE: approximately 7.60 million
- Mean RMSE: approximately 12.63 million

### Interpretation

The cross-validation results indicate that the model has useful predictive signal, but performance varies across folds. The single test-set result is also weaker than the in-sample results.

The model should therefore be treated as exploratory rather than as a reliable production forecasting model.

## 5. Business and Policy Insights

1. **Investment and industrial output:** States with higher invested capital generally show higher industrial output in this dataset.
2. **Industrial scale:** Factory count and workforce size are also strongly associated with output, but they overlap substantially with each other.
3. **Model interpretation:** Individual coefficients should not be treated as independent causal effects because of multicollinearity and the observational nature of the data.
4. **Further investigation:** States with unusually large regression residuals may deserve additional investigation to understand differences in industrial structure and productivity.

## 6. Limitations

- The analysis contains only 36 state and union territory observations.
- The data is aggregated, so state-level relationships may not represent individual factories.
- The dataset is observational and cannot establish causation.
- Factory count and workforce size have severe multicollinearity.
- The test set contains only eight observations.
- Cross-validation performance varies across folds.
- The results may be influenced by large industrial states and unusual observations.
- The analysis does not establish how these relationships change over time.

## 7. Conclusion

The analysis identifies a strong positive association between invested capital and industrial output across the observed states and union territories.

Multiple regression provides a useful exploratory view of industrial characteristics, but multicollinearity, small sample size, and variable validation performance limit the reliability of individual coefficient interpretations and predictions.

The findings should be interpreted as descriptive and exploratory evidence, not as proof of causal relationships or a basis for precise policy forecasts.