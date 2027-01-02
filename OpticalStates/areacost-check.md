# Which receiver could actually establish a gap?

[Reader](areacost.md) · [Proof](areacost-proof.md) · [Literature and protocol](areacost-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B areacost.py
OPENBLAS_NUM_THREADS=1 python3 -B areacost_plot.py
~~~

[Signal sweep](areacost-data.csv) · [Area sweep](areacost-area.csv) · [Fock and dual checks](areacost-checks.csv)

The four two-mode state vectors are constructed as direct products, then Fourier projected. The measured score is evaluated against the four adjacent-pair payoff matrices. The code checks the optimal measurement's dual operator for Hermiticity and positivity of every slack on this span. It also checks squared overlaps, the triangle product, character weights and the area integral on a 72-point grid exact for these harmonics. The measurement comes from 50S. The independent dual inequalities can detect an incorrect candidate. Cutoffs 8, 18 and 36 per path are separate convergence checks. At 36, the largest metric error was below $2.1\times10^{-15}$, and maximum score error below $10^{-15}$ across 35 test cases. The predeclared numerical tolerance was $10^{-9}$.

At $n=0.1$ the early ceiling in either geometry is 0.787089. For a late question the single-path ceiling is 0.724311. Balanced paths with two homodyne readings give 0.736455 and with displacement $1/\sqrt2$ and two on/off readings give 0.753699. The signed-area test includes unequal shares and reversal. At $n=0.8$ all sampled areas are compatible with the early optimum, illustrating why a bright source can hide the effect.

These are model values, with no experimental sampling errors attached. A two-path score above an independently justified single-path ceiling can refute the claim that the restricted distance alone fixes that ceiling. A difference between two suboptimal instruments alone cannot do this. See the next study for nuisance ranges and a launch count.
