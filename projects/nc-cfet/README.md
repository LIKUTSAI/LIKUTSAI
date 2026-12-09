# Negative-capacitance CFET inverter and ring oscillator

The Sentaurus project tracks how a ferroelectric gate stack changes polarization, gate charge and inverter timing. The transient comparison uses written and reference states. In the reported runs, an input pulse left a charge difference for at least 20 ns and the output rise was up to 42% slower. These figures describe the simulated cases.

### Companion analytical result

The V3.2 analytical archive contains a 0.7 V complementary inverter sweep. In assumed scenario A, the FE–MOS output falls from 0.69814 V at an input of 0.2625 V to 0.06105 V at 0.35 V. This illustrates the static transition. A DC sweep alone cannot establish retention time or propagation delay.

```mermaid
xychart-beta
    title "Analytical FE–MOS inverter · scenario A"
    x-axis "Input voltage (V)" [0,0.0875,0.175,0.2625,0.35,0.4375,0.525,0.6125,0.70]
    y-axis "Output voltage (V)" 0 --> 0.7
    line [0.7,0.7,0.69996,0.69814,0.06105,0.00029,0.00001,0,0]
```

[Selected analytical points](inverter-vtc.csv) · [Literature notes](../../literature.md)

Source: every tenth point from scenario A in the V3.2 analytical export `complementary_inverter_vtc.csv`. Outputs rounded to five decimal places.
