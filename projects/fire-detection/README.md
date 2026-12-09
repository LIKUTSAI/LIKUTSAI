# Fire detection system

The fire-detection project is listed in the electronics portfolio. This folder documents a concept for connecting a flame sensor, an Arduino and an alert. The illustration is an original functional diagram. It shows the information passed between blocks and does not assign a sensor part number or claim a measured detection range.

![Project overview](docs/overview.png)

*Flame-sensor alarm concept. Original explanatory figure.*

## Design and method

The sensor produces a signal that the controller interprets as an alarm condition. That distinction matters when debugging. An unexpected alert could originate from a changed sensor reading, a reversed logical interpretation or a fault in the output logic. Observing the signal and the controller decision separately helps localize the problem.

## Worked example

A software-only way to evaluate the decision logic is to replay a short sequence of normalized sensor states: clear, detected, detected, clear. A level-following alert should be inactive, active, active, inactive. A latching alert would remain active until reset. Establish which behavior is intended before judging whether an observed output is correct.

## Reading the evidence

The available project record supplies the title and a concept, with no original sketch, component list, calibration record or performance data. The examples are design checks. A detection distance, false-alarm rate or response time requires measurements with defined instrumentation and test conditions.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Is polarity interpreted correctly? | Synthetic clear and detected states | Confirm the intended mapping. |
| Does the alert latch? | State after input clears | Specify reset behavior. |
| How is delay defined? | Input transition and output transition | Requires synchronized observations. |

[Download the review table](results/review.csv).
