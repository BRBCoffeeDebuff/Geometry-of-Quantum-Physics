# What would have to be controlled

[Reader](whichbypass.md) · [Proof](whichbypass-proof.md) · [Literature and protocol](whichbypass-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B whichbypass.py
OPENBLAS_NUM_THREADS=1 python3 -B whichbypass_plot.py
~~~

[Two histories](whichbypass-data.csv). Directly recombine a real balanced pair, a general complex pair and a phase-only pair. For enlarged paths, form the tensor lift after mixing and read its first tensor coordinate, ignoring the rest. For a separate control, lift the arms first and recombine entire arrays. Errors from the overlap formulas were below $1.1\times10^{-15}$ against $10^{-9}$ through degree five. The path readout is one conventional realization on the specified orbit.

[Four histories](whichbypass-corners.csv). Compare explicit propagation, four-column Gram matrices and sector norms for every sign count through degree five. The probabilities agree within $3\times10^{-16}$ for prescribed basis inputs. [Complex stress](whichbypass-complex.csv) uses different initial columns for which the fixed switches need no longer send each wave to an orthogonal one. At degree five with charge three the control probability is .27546, above the orthogonal example's .234375. The full Gram calculation still works. Negative values around $10^{-19}$ are roundoff. Seed 5307 for the random column.

### Prospective alternatives

[Exact design](whichbypass-power.csv). For four histories the comparison is zero against $3/16$ double-dark probability for ordinary and degree-three signals, respectively. Randomize independent launches of the same preparation and include every missing or ambiguous outcome as a double-dark event. Independently verify the full controlled action on occupied and empty arms, switch signs, balance, coherence, phase stability, loss and reader accuracy within .005 combined absolute rate bias at failure probability .025. This includes the ability to control the entire signal. Calibration on ordinary path counts would leave precisely that assumption open.

For this one test at least **4 in 200** rejects the ordinary prediction at conditional size below .01869 and miss probability below $5\times10^{-14}$ at the specified alternative. If also testing the [two-history design](idlepaths-check.md), use at least **5 in 200** and **178 in 1,000**, respectively, for individual rejections with a shared .025 calibration allowance and .0125 conditional size allocation each. These are designs under a stipulated instrument. Even a positive result can have the ordinary quantum explanation of several coordinated factors and a different control.
