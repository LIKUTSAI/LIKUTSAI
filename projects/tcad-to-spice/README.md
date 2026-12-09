# TCAD-to-SPICE compact model extraction

This in-progress project asks how faithfully a compact model can reproduce the behavior of a stacked nanosheet CFET at the circuit level. Its inputs are separate nFET and pFET device curves. Its intended outputs are a reproducible parameter set and a comparison against mixed-mode Sentaurus inverter results.

![Project overview](docs/overview.png)

*From device curves to a circuit check. Original explanatory figure.*

## Design and method

Fit the two polarities separately. Log-current residuals expose error across decades of weak-inversion current, while linear-current residuals expose on-current error. A single unweighted fit can favor the high-current points. Preserve gate and drain polarity conventions alongside each curve so a sign mismatch cannot masquerade as a good fit.

## Worked example

A useful validation split holds one drain-bias curve out of parameter extraction. After fitting the remaining curves, predict the withheld one without changing the parameters. Then connect the two devices as an inverter and compare its switching threshold. For a transient check, match supply, load and input edge time before measuring delay.

## Reading the evidence

Current status is in progress. There is no verified fitted card or circuit-delay residual in this release. A successful static fit would still leave capacitance and dynamic response to validate. The checklist makes the acceptance evidence explicit for an eventual model release.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Did the fit generalize? | Withheld bias curves | Compare residuals by region. |
| Is transient loading matched? | Supply, capacitance and slew | Fix these before timing. |
| Are parameters identifiable? | Sensitivity to alternative fits | Inspect more than aggregate error. |

[Download the review table](results/review.csv).
