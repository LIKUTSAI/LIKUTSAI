# Likhith Sai

I study Electronics and Communication Engineering at NIT Warangal, specializing in VLSI Design & Technology (B.Tech, 2027). I use device simulations to study how transistor behavior affects logic circuits. I also build FPGA controllers and train machine learning models for energy and semiconductor materials.

[Connect on LinkedIn](https://www.linkedin.com/in/likhith-sai-i-a933a5377/)

## Semiconductor device simulations

[Browse all project folders](https://github.com/LIKUTSAI/LIKUTSAI/tree/main/projects) · [CdTe results](https://github.com/LIKUTSAI/LIKUTSAI/tree/main/projects/cdte-solar-cell) · [CFET results](https://github.com/LIKUTSAI/LIKUTSAI/tree/main/projects/nc-cfet) · [Literature notes](https://github.com/LIKUTSAI/LIKUTSAI/blob/main/literature.md)

**Negative-capacitance CFET circuits · Synopsys Sentaurus TCAD.** I simulated a stacked nanosheet CMOS inverter with an nFET above a pFET under a shared gate. I compared devices with and without a ferroelectric gate layer, tracking polarization and gate charge after an input pulse. I also compared inverter switching delays and five-stage ring oscillator periods to study how the gate stack affects circuit timing.

**12 nm forksheet FET · Synopsys Sentaurus TCAD.** During my research internship at NIT Warangal (February–April 2026), I modeled an HfO₂-based gate stack using a temperature-dependent Landau model. I swept temperature from 200 to 600 K and examined drain-current curves, threshold voltage and inverter response.

**CdTe thin-film solar cell · SCAPS-1D.** I varied layer thicknesses and compared device structures using current–voltage curves, quantum efficiency and fill factor. One optimized configuration reached a simulated power conversion efficiency of 32.36%.

## FPGA and embedded projects

- **Smart vending machine** — I implemented a finite-state machine in Verilog on a Nexys 4 DDR FPGA. It handles product selection, customization, payment and inventory.
- **Arduino line follower** — I used infrared sensors to detect the line and an Arduino Uno to adjust the DC motors through a motor driver.
- **Fire detection system**

## Machine learning

### Smart Electricity Bill Reducer

Can a household meter tell us which appliances contribute most to the monthly bill? I trained one-dimensional convolutional neural networks on the REFIT dataset to estimate individual appliance demand from aggregate electricity readings. I evaluated each appliance model using mean absolute error and built a Flask dashboard that translates the estimates into energy use and monthly cost.

**Tools** · Python, TensorFlow/Keras, Pandas, NumPy, Flask

### Predicting bandgaps in semiconductor oxides

I used material properties from the Materials Project to predict oxide bandgaps. I prepared the data, engineered features and trained a regression model that achieved an R² of 0.90 in my evaluation.

## Products and operations

| Project | My contribution |
| --- | --- |
| **FruityCo** | As management head, I coordinated customer orders and supply with a 15-member team at NIT Warangal. Together we fulfilled 200+ orders in eight weeks. |
| **SmartRoute** | I designed a school-bus attendance and safety platform combining RFID, facial recognition and GPS. I also developed SaaS pricing tiers, five-year financial projections and a roadmap for piloting the product with schools. |
| **Semeto** | I developed a student event platform where organizers manage schedules and students from other colleges can discover events, register and pay. |

## Electronics and digital design

I also work with Verilog, SystemVerilog, Xilinx Vivado, Cadence Virtuoso, LTspice and MATLAB.

## Telecom internship

**Industrial Intern · BSNL, Vijayawada · May–June 2026.** I studied how voice channels share a transmission link through PCM multiplexing, how digital switches route calls, and how optical fiber carries traffic between network nodes. I also examined the radio access technologies used in GSM, CDMA and 3G networks.

## Recognition

- **Innovate Sphere Startup Competition** — First place among 60 startups, with 1,000+ student votes.
- **Innovation and Startup Activity** — Top three among 47 ideas in a 90-day challenge.


## Projects in progress

**TCAD-to-SPICE modeling of a stacked nanosheet CFET.** I’m working on fitting separate nFET and pFET compact models to current–voltage curves from Sentaurus. The circuit-level check will compare the SPICE inverter’s switching threshold and propagation delays with the mixed-mode TCAD results.

**Automation and AI for SystemVerilog RAM verification.** I’m extending my single-port RAM testbench with an AI agent that proposes read and write sequences targeting uncovered functional coverage bins. I’ll compare it with the existing constrained-random generator by counting how many new bins each reaches under the same simulation budget.
