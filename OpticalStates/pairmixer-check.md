# Two photons, three reports and all coincidence patterns

[Reader](pairmixer.md) · [Proof](pairmixer-proof.md) · [Literature and protocol](pairmixer-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pairmixer.py
OPENBLAS_NUM_THREADS=1 python3 -B pairmixer_plot.py
~~~

[Rotations](pairmixer-data.csv) · [Search](pairmixer-search.csv) · [Controls](pairmixer-controls.csv) · [Joint isometries](pairmixer-collective.csv) · [Code](pairmixer.py)

Seed 5204. Evaluate every unordered occupation pattern, then minimize each pattern's contribution to the six-phase error over prescribed reports. Switching by changing the sign of the second input column shifts all phases by $\pi$, with identical error. Compare the first-harmonic calculation and two independent draws against the full two-photon amplitudes. All aligned comparisons passed $10^{-9}$. The direct three-row example has 1/6 error. A $\pi/2$ middle shift produces a pattern discrepancy of 0.21478 under the broken shortcut. Merging all three exits gives chance with no *reported* split. The photons still arrive at physically different exits 13 times in 24 on average.

The search uses 80 random complex isometries per width and six local BFGS starts per width on the aligned objective with QR parametrization. There were six unfinished searches, retained with their values. None of these searches or the unseen width nine establishes sharpness. The affinity proof covers any finite number of passive outputs. The two joint constructions match the ideal label probabilities to $10^{-10}$ with split rates zero and one.

**Prospective check.** Feed the two-mode probe into a switch-controlled network, vary the relative optical phase, and keep the full spatial count vector, including lost, ambiguous and split trials. Choose a random fallback if the counting pattern is unusable. Calibrate input occupation, phase coding, timing and switch leakage, vacuum on other ports, single-frequency operation, counters, dark events, efficiency, saturation, detector recovery and the full counting window. Passive loss with a vacuum environment and phase-independent classical processing is included by enlarging the sorter. A populated ancillary field, nonlinear interaction or adaptive optical routing needs a separate bound.

For one stand-alone all-launch comparison, bound favorable shifts of the passive error by 0.001 with independent failure probability at most 0.025. Then the null risk exceeds 0.0985. For 100,000 independent launches reject at 9,665 mistakes or fewer. The binomial lower tail at 0.0985 is 0.024883 or less and at 0.0928 exceeds 0.99998. This sensitivity assumes very small systematic errors. Rejection concerns this passive receiver class only. The additional split rate is descriptive here. No joint claim over the proposals is made.
