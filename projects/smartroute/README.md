# SmartRoute

SmartRoute is a product-design and business-strategy project for school transportation. The concept combines RFID, facial recognition, GPS and cloud analytics. The commercial work covered pricing tiers, five-year financial projections and a roadmap from pilot onboarding to expansion.

![Project overview](docs/overview.png)

*A school-bus attendance workflow. Original explanatory figure.*

## Design and method

Separate the attendance question from the location question. A bus location indicates where a vehicle is, while an attendance event records an interaction associated with a student and a trip. A useful pilot would reconcile the two around a particular route and time without assuming that simply locating the bus proves who boarded it.

## Worked example

Suppose one reader records two check-ins for the same participant at a stop. Counting both would overstate occupancy. A pilot evaluation could compare the event stream with a reconciled attendance register and measure the time needed to resolve duplicates or missing records. This is an illustrative acceptance scenario for the concept.

## Reading the evidence

The project record supports the product design and commercial planning work. No deployed school counts, measured recognition accuracy, live student data or realized revenue figures are included. The architecture image describes the proposal. The review table identifies evidence that would distinguish a promising pilot from a successful deployment.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Is attendance reconciled? | Manual register and event counts | Review discrepancies. |
| Does location add context? | Route and stop assignment | Inspect trip-level matching. |
| What supports expansion? | Pilot adoption and service costs | Compare with commercial assumptions. |

[Download the review table](results/review.csv).
