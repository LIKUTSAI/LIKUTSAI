# Appliance energy and electricity cost

A household meter reports total power even when multiple appliances operate simultaneously. This project uses appliance-specific one-dimensional convolutional models to estimate individual demand from the aggregate REFIT trace. A Flask dashboard connects the estimated power to the monthly energy and cost a user can act on.

![Project overview](docs/overview.png)

*From meter readings to appliance cost. Original explanatory figure.*

## Design and method

Separate the inference model from the billing arithmetic. First align the aggregate and appliance channels so a prediction at a given timestamp is compared with the corresponding meter value. Report mean absolute error in watts for each appliance. Then integrate the predictions over time. An error concentrated in a long operating cycle can matter more for the monthly bill than its peak size suggests.

## Worked example

For illustration, a predicted constant draw of 800 W lasting 15 minutes represents 0.2 kWh. Under a flat tariff of ₹6 per kWh, that interval contributes ₹1.20. This calculation explains the units. Real bills can also depend on slabs, fixed fees and time-dependent prices, so the dashboard tariff assumptions belong next to the total.

## Reading the evidence

The documented implementation used Python, TensorFlow/Keras, Pandas, NumPy and Flask. Trained weights, a held-out prediction trace and appliance-level error values were unavailable for this package. The worked arithmetic is reproducible independently of model training and is labeled as an example.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Is time aligned? | Aggregate and appliance timestamps | Inspect offsets and gaps. |
| What measures error? | Per-appliance MAE in watts | Keep appliance identities intact. |
| Can a bill be reproduced? | Energy, tariff and period | Show assumptions with the estimate. |

[Download the review table](results/review.csv).
