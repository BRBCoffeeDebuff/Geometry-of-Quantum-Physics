# Testing the complete table, including silence

[Reader](vacuumvote.md) · [Proof](vacuumvote-proof.md) · [Literature and protocol](vacuumvote-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B vacuumvote.py
OPENBLAS_NUM_THREADS=1 python3 -B vacuumvote_plot.py
~~~

[144 rows](vacuumvote-data.csv) compare direct, shared preset, dead, multiple, quantum mixing, exchange and deliberately global readers. Four priors, nine devices and four probes, complex seed 54026, direct wave-matrix propagation and classical enumeration, absolute tolerance $10^{-9}$. The exact three-or-more site devices reproduce the whole predicted pattern, and the noisy ones obey the stated inequality. With a binary half rotation and a two-arm phase reversal the extension fails. The nonlocal control projects onto the matched wave and reports the first site on the orthogonal complement. At 60/30/10 it passes the reference count perfectly and is dark in vacuum, yet gives a total variation error 0.99 on the third arm. The physical premise that this control breaks is isolation.

### One prospective comparison

Use three equal arms, a reference, a vacuum run and a held-out arm-three input. Interleave 200,000 reference launches, 20,000 vacuum and 20,000 held-out trials. The primary event is **first site only**. When sending only arm three, the vacuum prediction for this event needs no correction from blank trials. With zero reference errors and zero multiple vacuum reports, assign probability 0.0025 of miscoverage to each one-sided exact binomial upper bound. Then $\epsilon\le4(1-0.0025^{1/200000})$ and $V\le2(1-0.0025^{1/20000})$. Use exact bounds for nonzero error counts. Allow the remaining 0.005 for a two-sided difference of proportions using Hoeffding. Reject the local one-excitation comparison if the absolute difference of the two first-only frequencies exceeds

$$
2(9\epsilon+V)+\sqrt{\log(400)/20000}+\text{calibration allowance}
$$

using the propagated upper limits. At zero observed errors the statistical and model terms together are about 0.0207. A device with a 25% preset proportional to the equal reference has first-only rates $1/12$ on both of those settings. The direct device gives zero on both. A large difference would challenge a shared premise, even if the original single counts were perfect.

Calibrate true empty-mode preparation, contamination by additional photons, source-dependent changes in detector memory, isolation and synchronized windows. Keep missed, simultaneous, recovering and dark trials in the reported table. Bound unresolved records in the adverse direction. Include systematic uncertainty in the reference score and vacuum excess before multiplying by their coefficients. Weight errors affect $k$ and must be propagated separately. These designs are alternatives to the earlier examples. No post-scan claim or physical test.
