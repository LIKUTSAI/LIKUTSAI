# AI-assisted SystemVerilog RAM verification

**In progress.** The starting point is a layered testbench for a parameterized single-port synchronous RAM with write-first behavior. A scoreboard compares observed transactions with a reference memory. The AI extension targets uncovered functional bins with proposed read/write sequences.

### Benchmark design

Give the AI and constrained-random generators the same starting coverage, seeds and transaction budget. Record new bins reached and scoreboard failures separately. A coverage advantage can only be assessed after both generators run under those conditions.
