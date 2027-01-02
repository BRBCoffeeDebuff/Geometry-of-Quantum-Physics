# A finite-setting alternative to continuous random delays

[Reader](stepfringe.md) · [Proof](stepfringe-proof.md) · [Literature and protocol](stepfringe-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B stepfringe.py
OPENBLAS_NUM_THREADS=1 python3 -B stepfringe_plot.py
~~~

[Grid scan](stepfringe-data.csv) · [Network stress tests](stepfringe-networks.csv) · [Exact escapes](stepfringe-escape.csv). Versions as in [53X](delaypolygon-check.md), seed 53025. No experimental data.

A block triangular matrix with upper blocks $e^{-i\delta}P,I$ and lower blocks $0,I$ has the desired sum as its upper right block after $N$ powers. Maximize its real part over the initial distribution and signed readout by row absolute sums. Independently propagate the maximizing initial row forward one step at a time and score the chosen reader. Across 588 cases including the held-out grids, maximum complex discrepancy was below $6\,10^{-15}$. There were no bound violations. A deterministic cycle passed at its own spacing in every control.

The largest real score of the tested networks at the primary settings was 0.08573 rounded up. The rigorous cap is 0.328924 rounded up. A particular 32-label ring using the cosine reader scores 0.06771. Its jump probability puts the first eigenvalue on the desired ray by mixing a one-step shift with staying put. The table covers increasing resolution through $K=1{,}048{,}576$. The first even grid in the exploratory scan passing the planned margin was 106. This does not set a necessary minimum.

## One primary experiment

Choose a uniform random integer between 0 and 2,047 independently on every launch, conceal the count from the source and detector, reset, repeat a calibrated phase plate or delay cell that many times and measure the normalized difference once. Use the same all-launch bounded readout as [53X](delaypolygon-check.md). This is an **alternative** to the continuous proposal. If both are run as confirmatory tests, split the error budget before collecting data. A lost signal gives zero. A stationary loss state counts toward the 32. An external time reference available at readout is extra memory.

For a concrete tolerance let every conditional step be within total variation $\eta$ of the corresponding row of one fixed $P$. A telescoping coupling gives probability of mismatch at most $j\eta$, hence score bias at most $2j\eta$. Averaging gives $(N-1)\eta$. Allocate 0.010 to this, requiring $\eta\le0.010/2047$, about $4.89\,10^{-6}$. Allocate 0.005 to known randomization and preparation bias together and 0.005 to mean readout bias. Independent switch counts, reference interferometry, power monitoring, control reversals and blinded readout check ordinary drift and leakage. **Hidden transition rows cannot in general be calibrated from a single visible fringe.** This tolerance is a sensitivity calculation, not a way to certify unobservable dynamics. A fixed but wrong stochastic matrix is already covered. A changing device is a different hypothesis.

For 4,096 independent trials, reject the fixed class with this total bias allowance if mean signed output times assigned cosine exceeds 0.396344 (cap plus 0.020 plus the one-sided 1% Hoeffding radius, rounded up). With mean at least 0.48, power exceeds 99% by the same bound. Bounding deviation from the ideal optical mean on the wave side independently requires low accumulated loss and phase error. A null constrains only the calibrated comparison. No counts per unit action are predicted.
