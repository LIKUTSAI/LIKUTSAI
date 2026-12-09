# FPGA vending machine

The smart vending machine runs on a Nexys 4 DDR FPGA. Its Verilog controller coordinates a selected product, customization, payment, stock and dispensing. These are linked decisions: a displayed choice becomes a sale only when the machine accepts the transaction.

![Project overview](docs/overview.png)

*One sale, one inventory update. Original explanatory figure.*

## Design and method

A finite-state controller makes the boundary between collecting input and committing a sale explicit. Check stock and credit before enabling a dispense event. Treat inventory as persistent across transactions while the current selection and customization belong to the current customer. On the display, distinguish the item price from the credit already entered.

## Worked example

Consider the ₹15 selection with one item left and ₹10 credit. The machine has enough stock but still needs ₹5. When sufficient credit arrives, the sale should produce one dispense event and one decrement. A held confirmation switch must not consume the last item twice. A second selection of that product should now see a sold-out state.

## Reading the evidence

The project description identifies the FPGA, RTL language and finite-state implementation. The scenarios below describe expected behavior for a future waveform capture. The original Vivado project, board constraints, testbench logs and timing report were unavailable. A hardware sign-off claim would need the corresponding report and revision.

## Review and verification

| Question | Evidence to inspect | Interpretation |
|---|---|---|
| Can one press dispense twice? | Held confirmation input | Count completion pulses. |
| What happens below price? | One item with insufficient credit | Stock must remain intact. |
| Can stock underflow? | Second request after final sale | Block a sold-out sale. |

[Download the review table](results/review.csv).
