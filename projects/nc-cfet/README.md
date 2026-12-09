# Negative-capacitance CFET inverter and ring oscillator

A stacked nanosheet CFET puts the nFET and pFET under one gate. This project asks whether adding a ferroelectric layer changes the next logic transition after the input returns to its original bias. The electrical history matters because the output can settle while polarization and gate charge continue evolving.

![Analytical voltage transfer characteristics](docs/results.png)

![Project overview](docs/overview.png)

*From gate history to inverter delay. Original explanatory figure.*

## Design and method

The comparison uses a conventional CFET as a baseline and examines the ferroelectric device after a write pulse. Hold the supply, input edge, load and delay definition fixed. Compare the rising and falling output separately. The pFET charges the output on a rising edge, so averaging both edges can hide a pull-up penalty. For a ring oscillator, extract the period between like crossings after startup.

## Worked example

At a 0.7 V supply the midpoint is 0.35 V. In analytical scenario A the swept input reaches that voltage when the FE–MOS output is about 0.061 V. This is a static output sample. A delay measurement would require two timestamps from the same transient, such as the falling input crossing 0.35 V and the subsequent rising output crossing 0.35 V.

## Reading the evidence

The project summary reports an elevated charge over at least 20 ns and up to 42% slower output rise in the simulated cases. The numerical files here come from the separate V3.2 analytical model. Its transfer curve illustrates switching behavior; it cannot reproduce a time-domain retention interval. The raw transient waveforms for those two reported observations are outside this package.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| What does the archive show? | DC input and output samples | Read the transfer transition. |
| How is delay extracted? | Paired input and output crossing times | Requires a transient trace. |
| When is ring period usable? | Repeated like-direction crossings | Exclude the startup interval. |


## Analytical scenario A

[Open the full-resolution PNG](docs/results.png)

The plot pairs the two curves at all 81 input voltages. Source: complementary_inverter_vtc.csv in the V3.2 analytical archive, VDD = 0.7 V. The curves overlap closely at this scale. They represent modeled static behavior.

## Reproduce the numerical summary

Run `python3 src/summarize.py` from this project folder. The script uses the standard library. [Captured output](results/summary.txt).
