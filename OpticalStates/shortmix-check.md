# When a single recombination is enough to see a difference

[Reader](shortmix.md) · [Proof](shortmix-proof.md) · [Protocol](shortmix-protocol.md)

Run [shortmix.py](shortmix.py) and [shortmix_plot.py](shortmix_plot.py) as in [Replay](README.md#replay), Python 3.12.14 with [the earlier propagator](darkmode.py) and [source recipes](fullclock.py). Five tables and the figure reproduced byte for byte.

* [All six pairs](shortmix-scan.csv) are checked on four grids. Changing 18 to 74 splitting intervals at 53 phases keeps the middle-pair estimate .00658667. At 211 phases it becomes .00659147 and at 96 splits and 216 phases it reaches .006591796875. This is resolution of a deterministic search. [Phase curve](shortmix-angle.csv).
* [Continuous fits](shortmix-fit.csv) use seed 4820 and 32 complex starts, optimizing the factored score. Full creation-operator propagation into counted and unobserved modes checks every candidate. Agreement to $10^{-8}$ or better. Local solutions are retained. The proof supplies global optimality.
* [Click table](shortmix-data.csv). A single slot, an equal sum of the two middle slots and their difference all fail exactly. A classical randomized choice among timestamps after counting cannot separate identical probability tables. The balanced four-slot wave improves the single-count gap but remains short of the uncertainty allowance.

## Decision and limitations

[Designs](shortmix-test.csv) use a midpoint threshold and the first working power of two sample size. The primary two-slot test has overlapping rate intervals at .001 absolute error each, even for the best event on its one-mode histogram. The full optimized mode at .90 efficiency gives $P_A(1)=.3886462$ and $P_B(1)=.3857441$. In **8,388,608 independent launches**, at least 3,248,029 occurrences of exactly one favor A, fewer favor B. Both worst binomial risks are below .005. Only this full-shape single-count alternative is proposed. Zero-bias rows and the odd-count score are comparisons. A single threshold hit fails the precision requirement even for the best mode.

Independently verify preparation, the relative phases and amplitudes of the four-mode projection, leakage into neighboring modes, polarization neutrality, linearity and the photon count response through four with vacuum and calibrated pulses. Budget .001 on each rate for all residuals together, including jitter, gate losses and drift over the full run. Use every launch. If this cannot be guaranteed, the calculated risks do not hold. Access to both exits reduces the same nominal comparison to [310 launches](fullclock-check.md). A positive result tests these specific preparations and the instrument model. No data collected.
