# AI-assisted SystemVerilog RAM verification

This in-progress extension uses a single-port, write-first, synchronous RAM to study whether AI-proposed transactions reach functional coverage bins earlier than constrained-random stimulus. Its baseline is a layered SystemVerilog environment with a generator, driver, monitor and scoreboard.

![Project overview](docs/overview.png)

*Coverage-guided stimulus for a synchronous RAM. Original explanatory figure.*

## Design and method

The scoreboard tracks the reference contents by address. Define output sampling relative to the active edge before comparing a monitored transaction with the reference. Write-first behavior matters when a new word is written. Sampling one edge early can turn correct hardware into a false mismatch. A coverage hit and a passing functional check must be counted independently.

## Worked example

A directed example writes one value at the highest legal address and overwrites it on the next cycle. The expected observed output follows the new word on each write under write-first semantics. A subsequent read checks persistence. With a non-power-of-two depth, some bit patterns of the address bus are outside the implemented memory.

## Reading the evidence

The AI comparison has no published winner. The benchmark design holds simulator transaction budget, starting coverage, seed schedule and bin definitions fixed. Report the newly hit bins for each trial alongside failures. Otherwise a generator could appear efficient simply because it started closer to closure.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Is write-first observed? | Write-cycle monitor record | Compare with the new data. |
| Can bounds be verified? | Non-power-of-two depth | Check legal address handling. |
| Is the comparison fair? | Budget and initial coverage | Match both across generators. |

[Download the review table](results/review.csv).
