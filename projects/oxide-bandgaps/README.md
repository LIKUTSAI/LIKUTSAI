# Oxide bandgap prediction

The project uses Materials Project descriptors to estimate semiconductor oxide bandgaps. A regression score alone does not identify which materials are difficult to predict. The technical questions are how the evaluation was split, where individual residuals are large, and whether the learned relationships remain useful when screening candidate materials.

![Project overview](docs/overview.png)

*Interpreting an oxide bandgap benchmark. Original explanatory figure.*

## Design and method

The résumé reports an evaluation R² of approximately 0.90. Separately, Radha Bayya and colleagues at NIT Warangal report a seven-model literature comparison on 3,107 oxide samples in their supplied manuscript. The chart and CSV in this folder reproduce the numerical entries of their Table 2. The two evaluations have distinct provenance.

## Worked example

In the reference table CatBoost reaches 0.9036 and LightGBM 0.898. Their difference is 0.0056 in mean R². Deciding whether that gap is repeatable would require the fold-level paired scores and split protocol. Ranking the reported means answers a narrower question than claiming a consistent advantage across datasets.

## Reading the evidence

Prediction, explanation and screening answer different questions. A parity plot shows how far each prediction lies from its target. SHAP attributes changes in model output to inputs. Pareto screening keeps candidates with useful trade-offs between bandgap, formation energy and energy above hull. A candidate on such a frontier still requires physical validation for an intended application.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Whose scores are plotted? | Bayya et al., Table 2 | Literature benchmark. |
| What is the project score? | Résumé-reported R² about 0.90 | Separate evaluation. |
| Can points be reconstructed? | Held-out targets and predictions | Required for a project parity plot. |

[Download the review table](results/review.csv).

## Literature comparison

![Mean R squared across seven models](docs/results.png)

[Reference scores](results/reference-model-scores.csv). Source: Radha Bayya et al., *Predictive Modeling and Multi-Criteria Optimization of Oxide Materials for Electric Arc Furnace Applications Using Machine Learning*, Table 2. The graphic was drawn from reported means.

## Reproduce the numerical summary

Run `python3 src/summarize.py` from this project folder. The script uses the standard library. [Captured output](results/summary.txt).
