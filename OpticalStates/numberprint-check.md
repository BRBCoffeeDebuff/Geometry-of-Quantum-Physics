# Independent correction with the count available

[Reader](numberprint.md) · [Proof](numberprint-proof.md) · [Literature and protocol](numberprint-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B numberprint.py
OPENBLAS_NUM_THREADS=1 python3 -B numberprint_plot.py
~~~

[Joint and logical bounds](numberprint-data.csv) · [Branch contributions](numberprint-branches.csv). Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Deterministic. The amplitudes come from the earlier source implementations for [54M](repaid.py), [54O](thirds.py), [54P](levelcycle.py) and [54Q](tetraflow.py), not from a model fitted to their overlaps.

In each residual energy block diagonalize the weighted conditional reference matrix. Independently implement a receiver contraction by singular value decomposition and sum the resulting amplitudes within the same number branch. Complete the orthogonal leftover as failure. The two calculations agree to $10^{-9}$. Numerical null eigenvalues below $10^{-13}$ and singular values below $10^{-12}$ are discarded for these fixed finite spectra. Direct delivery stays perfect. For all five cyclic examples, including 5 and 13 levels, the reference directions are disjoint by energy alternative inside each block and the unchanged decoder is optimal. The 15-mode two-thirds example reaches 0.591802, different from the 3- and 2-mode value of 0.602638. All three have identical count statistics.

### A falsification test robust to a replacement reader

Calibrate the source and shared five- or six-tick resources on separate trials. Use the six-tick [54Q protocol](tetraflow-check.md) as the sole primary test. A dispersive screen should mark empty versus occupied without resolving the optical mode. Check independent number eigenstates, coherence within the one-photon manifold, absence of feedback or a side channel, loss, phase drift, and accessibility of the tag. Test the full returned resource plus Bell pair and receipt on each launch. A count-informed decoder may be chosen on separate training data and fixed for held-out tests. Keep all failed projections, missed responses and losses in the denominator.

Under a fully retained orthogonal tag and the assumed source, any decoder has success at most 0.602638377. For 8,192 independent held-out launches reject if the measured rate exceeds this plus an independently justified 0.01 total preparation and readout bias and $\sqrt{\log(100)/(2\cdot8192)}$, about 0.6294. The one-sided conditional false rejection probability is at most 1%. The intact prediction is one with the original inverse. A violation of the ceiling could mean incomplete tagging, a changed source or access to the external coherence. A null cannot certify a readable record. No observed data or departure from quantum mechanics is claimed.
