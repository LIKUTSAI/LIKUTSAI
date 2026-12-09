# BSNL industrial internship

The BSNL industrial internship took place in Vijayawada during May–June 2026. The training covered PCM multiplexing, digital switching, signaling, optical fiber and wireless access. This folder presents the technical learning as a journey through a communications network.

![Project overview](docs/overview.png)

*Following a voice channel through the network. Original explanatory figure.*

## Design and method

A voice sample, a signaling message and an optical link occupy different roles in the same service. PCM represents an audio signal digitally. Multiplexing allows multiple channels to share a transmission resource. Switching directs traffic, while signaling supplies control information to establish or manage a connection. Optical transport carries traffic across physical links.

## Worked example

In a textbook illustration, sampling at 8,000 samples per second with 8 bits per sample produces a 64 kbit/s payload. Combining 30 such payloads produces 1.92 Mbit/s before framing and other overhead. This example makes it easier to distinguish the arithmetic of channel payloads from the line rate of an actual framed system.

## Reading the evidence

The internship was a study of telecom operations and architectures. The training included GSM, CDMA, 3G, Wi-Fi and WiMAX. The image depicts a conceptual path and does not identify a BSNL site, internal topology, subscriber record or measured link utilization. The arithmetic is an educational example.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| What does PCM determine? | Sampling and bits per sample | Calculate payload rate. |
| What does multiplexing add? | Multiple logical channels | Separate payload from framing. |
| What does the internship establish? | Training topics and dates | Distinguish study from deployment. |

[Download the review table](results/review.csv).
