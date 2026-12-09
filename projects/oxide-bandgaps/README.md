# Oxide bandgap prediction

I trained a regression model using material-property features and semiconductor oxide bandgaps from the Materials Project. The reported evaluation score was **R² ≈ 0.90**. R² measures the fraction of target variance explained on the evaluation data. To interpret the magnitude of individual errors, a parity plot would require the actual and predicted bandgap for each held-out material.

**Tools** · Python, feature engineering and regression.
