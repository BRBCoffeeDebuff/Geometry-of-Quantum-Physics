# A direct average against the reduced optimization

[Reader](morepulses.md) · [Proof](morepulses-proof.md) · [Literature and protocol](morepulses-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B morepulses.py
OPENBLAS_NUM_THREADS=1 python3 -B morepulses_plot.py
~~~

Uses the [53P table](gateclock-target.csv). [Results](morepulses-data.csv) use powers of two through 512 pulses and clocks of widths 1, 2, 3 and 5. The optimization reports the trace distance, a separate equal-prior success probability and a gradient bound on further improvement. The [weights](morepulses-clocks.csv) are probabilities on the available clock energies. A sine-shaped amplitude optimized for a different task is good at one pulse yet loses at 512 for the nine-tone spectrum. A flat clock over three levels wastes a level in the even-only control.

[Independent checks](morepulses-grid.csv) use one and two pulses retaining the full separate frequency indices, average the joint density over 32 and 64 phases and diagonalize directly. Both grids exceed the largest total-energy difference. The largest disagreement at the tested clock weights is below $7\times10^{-16}$. Randomizing the clock independently erases the difference. For two nine-tone pulses the common and independently randomized signal states have trace distance .079736, a different comparison. The scalar solver bisects 58 times. Normalized clock probabilities are kept above $10^{-7}$ in the search. The largest computed supporting-plane gap is below $5.2\times10^{-8}$. Tail bins below $10^{-25}$ are removed before normalization, with combined lost mass below $10^{-20}$. Dropping that mass changes the discrimination distance by at most twice its square root by trace-distance contraction. Floating point optimization diagnostics are numerical evidence. The ceiling and limiting construction are analytic.

### Operational challenge

The receiver must make **one guess per train**, using a single bounded reference and no other phase information. For two consecutive reference levels and the nine-tone distribution, 512 pulses predict about .74946 optimal success. A measured rate over .78 on 5,757 independent trials with fair hidden choices, fresh clocks and freshly randomized origin on the shifted trials challenges the .75 ceiling at one-sided error below .01 if absolute bias is at most .01. Specifically the Hoeffding bound is $\exp[-2(5757)(.02)^2]$. Fix that size and the single threshold before collecting data. Retain every missed train as an incorrect guess. An independent audit must bound phase cues in preparation, trigger lines, gate switching and electronics as well as source leakage and detector bias. An unintended extra clock changes the resource model and can defeat the bound. A practical locked oscillator will generally exceed a two-level budget. The suggested setting is a finite emulator with energy-block operations. Ordinary quantum mechanics gives the same bound. A classical field reader with a macroscopic phase standard uses a different resource.
