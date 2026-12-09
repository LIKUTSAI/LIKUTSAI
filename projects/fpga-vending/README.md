# FPGA vending machine

**Platform** · Nexys 4 DDR, Xilinx Vivado and Verilog RTL.

The finite-state controller accepts a product choice and customization, checks inventory and payment, and controls dispensing. Handling a sold-out selection before dispensing keeps the inventory update tied to a successful sale.

| Verification scenario | Expected behavior |
|---|---|
| In-stock item and sufficient credit | Dispense and decrement stock once |
| Insufficient credit | Wait for payment |
| Sold-out selection | Prevent dispensing |

These are design checks for the controller.
