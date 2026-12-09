# Literature and technical references

| Source | Contribution | Connection to this portfolio |
|---|---|---|
| [Salahuddin & Datta, Nano Letters (2008)](https://doi.org/10.1021/nl071804g) | Proposes using ferroelectric negative capacitance to amplify the internal voltage of a transistor. | Motivates the gate stack in the forksheet and CFET work. Static voltage amplification leaves the transient delay and polarization recovery questions open. |
| [Wang, Nature Electronics (2023)](https://www.nature.com/articles/s41928-023-01090-z) | Discusses nanosheet complementary transistors at 48 nm pitch and their fabrication context. | Gives a physical scaling reference for the stacked CFET architecture. Geometry and current normalization matter when comparing device curves. |
| [UC Berkeley BSIM Group, BSIM-CMG](https://www.bsim.berkeley.edu/models/bsimcmg/) | Describes a surface-potential-based compact model for common multigate FETs. | Provides a model-family reference for the in-progress TCAD-to-SPICE project. Matching a DC transfer curve is one stage before testing circuit delay. |
| [Burgelman, Nollet & Degrave, Thin Solid Films (2000)](https://doi.org/10.1016/S0040-6090(99)00825-1) | Describes the treatment of polycrystalline thin-film cell physics in SCAPS and compares simulations with measurements. | Helps interpret the B0 CdTe J–V curve and why its efficiency depends on the assumed absorber and interface properties. |
| [Murray, Stankovic & Stankovic, REFIT dataset](https://pureportal.strath.ac.uk/en/datasets/refit-electrical-load-measurements-cleaned/publications/) | Documents the household electrical-load dataset used in load-disaggregation research. | Aggregate and individual appliance measurements support supervised estimation and appliance-level error analysis. |

The linked papers and documentation are background reading. Project-specific results and their provenance appear in the individual folders.
