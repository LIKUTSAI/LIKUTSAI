# Oxide bandgap prediction

I trained a regression model using material-property features and semiconductor oxide bandgaps from the Materials Project. The reported evaluation score was **R² ≈ 0.90**. R² measures the fraction of target variance explained on the evaluation data. To interpret the magnitude of individual errors, a parity plot would require the actual and predicted bandgap for each held-out material.

**Tools** · Python, feature engineering and regression.


## Literature benchmark: seven models on 3,107 oxides

Radha Bayya and colleagues at NIT Warangal studied oxide bandgaps for electric arc furnace material screening. They filtered more than 26,000 entries to 3,107 samples. Table 2 reports CatBoost at a mean five-fold R² of 0.9036, followed by LightGBM at 0.898 and XGBoost at 0.891. The chart below uses their tabulated scores. My project’s separately reported score is approximately 0.90; a direct comparison would require matching the dataset and evaluation splits.

```mermaid
xychart-beta
    title "Mean five-fold R² reported in Table 2"
    x-axis [AdaBoost, GradientBoosting, DecisionTree, RandomForest, XGBoost, LightGBM, CatBoost]
    y-axis "R²" 0 --> 1
    bar [0.736, 0.852, 0.860, 0.887, 0.891, 0.898, 0.9036]
```

[Download the seven scores as CSV](reference-model-scores.csv)

### Reading the study’s figures

| Figures | What to look for |
|---|---|
| 2–3 · Distributions and parity | Compare feature distributions between training and test sets. In the parity plots, distance from the diagonal shows the prediction error for an individual material. |
| 4–5 · Cross-validation | Fold-by-fold spread helps interpret the small differences between leading model averages. |
| 6 · SHAP | Feature contributions explain how individual predictions shift relative to the model baseline. |
| 7 · Pareto screening | The authors balance a wide bandgap with low formation energy and low energy above the hull when selecting candidates. |

**Source** · Radha Bayya et al., *Predictive Modeling and Multi-Criteria Optimization of Oxide Materials for Electric Arc Furnace Applications Using Machine Learning*, Table 2 and Figures 2–7, from the supplied manuscript.
