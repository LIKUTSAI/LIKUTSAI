# CdTe thin-film solar cell

A solar cell delivers its largest current near short circuit and its largest voltage near open circuit. Its useful operating point lies between the two. This SCAPS-1D study compares CdTe structures and uses the illuminated current–voltage curve to explain how one archived case produces its simulated efficiency.

![Project overview](docs/overview.png)

*Reading an illuminated solar-cell sweep. Original explanatory figure.*

## Design and method

The B0 case uses 300 K and 100 mW/cm² illumination. The export defines positive current as current leaving the left contact, so output power density in the generating quadrant is voltage times current density. Inspect the entire knee before interpreting efficiency. Two cells with similar endpoints can have different fill factors and maximum power.

## Worked example

The solver reports a maximum-power voltage of 1.204561 V and current density of 28.25132479 mA/cm². Their product is approximately 34.03 mW/cm². Dividing by the incident 100 mW/cm² gives about 34.03% efficiency. Choosing the largest sampled product instead gives a grid approximation to the solver’s reported operating point.

## Reading the evidence

The archived B0 case gives 1.315676 V open-circuit voltage, 28.89104432 mA/cm² short-circuit current density and 89.5273% fill factor. The 32.36% in the résumé belongs to a different configuration. Optical inputs, interface assumptions and recombination settings must be identified before comparing either figure to a fabricated device.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Is the sign consistent? | Positive current at zero bias | Use the export convention. |
| Where is open circuit? | Sign change in current | Bracket the current zero. |
| Does power match efficiency? | Voltage times current at MPP | Compare with the solver summary. |

[Download the review table](results/review.csv).

## Archived B0 result

![Illuminated current–voltage sweep](docs/results.png)

All 133 voltage–current samples are in [b0-jv.csv](results/b0-jv.csv). Power density is a derived column. Source: c60b0.iv in SCAPS_B0_results.zip, SCAPS 3.3.12.

## Reproduce the numerical summary

Run `python3 src/summarize.py` from this project folder. The script uses the standard library. [Captured output](results/summary.txt).
