# 12 nm HfO₂ forksheet FET

During the NIT Warangal research internship, the device study covered a 12 nm HfO₂-based forksheet transistor in Sentaurus TCAD. The central comparison was how the transfer and output characteristics varied across 200–600 K with a temperature-dependent Landau model in the gate stack.

![Project overview](docs/overview.png)

*Temperature sweep of a 12 nm forksheet. Original explanatory figure.*

## Design and method

For each temperature, a gate sweep at fixed drain voltage exposes turn-on behavior. A drain sweep at fixed gate bias answers a different question about output conduction. Keeping the device geometry, contact definitions and sweep direction the same makes a temperature comparison interpretable. A ferroelectric simulation also needs a consistent initial polarization state.

## Worked example

To compare thresholds at two temperatures, choose a current criterion within the usable range of both traces. Find neighboring points around the criterion in each curve, interpolate using the same convention, then subtract the two gate voltages. A change in drain bias, current normalization or sweep direction would change the meaning of that difference.

## Reading the evidence

The project record identifies the simulator, 12 nm geometry, temperature range and observables. Device-specific threshold shifts and fitted coefficients require the original solver exports. The review table records how to check those quantities when matching runs become available.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Which sweep is comparable? | Temperature and terminal bias | Match all but the swept variable. |
| What defines threshold? | Current criterion and normalization | Use one definition across runs. |
| What supports circuit behavior? | Inverter response | Track a circuit metric separately. |

[Download the review table](results/review.csv).
