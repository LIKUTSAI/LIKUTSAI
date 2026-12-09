# CdTe thin-film solar cell

How does the simulated cell deliver power as the terminal voltage rises? SCAPS-1D case B0 was run at 300 K under 100 mW/cm² AM1.5G illumination. Current is positive when leaving the left contact.

| B0 simulation output | Value |
|---|---:|
| Open-circuit voltage | 1.315676 V |
| Short-circuit current density | 28.8910 mA/cm² |
| Fill factor | 89.5273% |
| Power conversion efficiency | 34.0304% |
| Maximum-power point | 1.204561 V, 28.2513 mA/cm² |

The current stays near its short-circuit value until the knee. Multiplying voltage by current density at the maximum-power point gives 34.03 mW/cm². The profile’s 32.36% figure refers to another configuration. Both efficiencies are simulation outputs.

```mermaid
xychart-beta
    title "SCAPS B0 illuminated J–V sweep"
    x-axis "Voltage (V)" [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3]
    y-axis "Current density (mA/cm²)" 0 --> 32
    line [28.891,28.891,28.891,28.891,28.891,28.891,28.891,28.891,28.891,28.891,28.891,28.878,28.350,10.914]
```

[Selected sweep points, including the zero crossing](b0-jv.csv) · [Literature notes](../../literature.md)

Source: SCAPS 3.3.12 export `c60b0.iv` in the B0 results archive. The graph samples every 0.1 V through 1.3 V.
