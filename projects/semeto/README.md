# Semeto

Semeto connects event organizers and students across colleges. Organizers manage events and schedules; visiting participants discover opportunities, register and pay. The main design challenge is keeping the event listing, registration record and payment status consistent from the perspective of both users.

![Project overview](docs/overview.png)

*College event discovery and registration. Original explanatory figure.*

## Design and method

Consider the event as a changing record rather than a static announcement. A participant may discover a listing, return later and register after a schedule change. Registration confirmation therefore needs a stable association with the event, while the schedule displayed to the user should reflect the current published details.

## Worked example

A useful acceptance scenario is a participant who submits registration, receives a payment confirmation and refreshes the page. The expected user-visible outcome is one registration attached to that event. An organizer reviewing attendance should see the same status as the participant. This scenario describes how to evaluate the workflow, without assuming a particular backend or payment provider.

## Reading the evidence

The résumé records event management, scheduling, external registration and payment support. A live deployment address, database schema, transaction logs and usage statistics were unavailable for this release. The workflow diagram and acceptance cases document the product in a way that can later be checked against a demonstration.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Is an event discoverable? | Participant-facing event listing | Check published visibility. |
| Can status be reconciled? | Organizer and participant views | Match registration and payment. |
| Does a refresh duplicate entry? | Repeated view after confirmation | Expect one recorded registration. |

[Download the review table](results/review.csv).
