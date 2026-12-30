# Loss, false reports and decision power

[Reader](manymeters.md) · [Proof](manymeters-proof.md) · [Literature and protocol](manymeters-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B manymeters.py
OPENBLAS_NUM_THREADS=1 python3 -B manymeters_plot.py
~~~

[1,913 rows](manymeters-data.csv) include the exact finite proof cases, direct conditional binomial routing with nonmonotone local tables, a majority control, the wrong setting assumption, fixed instructions and threshold counters at two efficiencies. Conditional on $K=k$ in one arm, another arm has $\mathrm{Bin}(n-k,1/7)$ occupancy. Direct sums are checked against averaged silence and coincidence formulas to $10^{-9}$. Seed 55003 plus $1000m+n$ generates irregular binary response tables. The floor comparison is valid also for quantum-correlated meters by the virtual experiment in the proof. The numerical response table examples need no entanglement. Unused cells are blank.

For ordinary sensors let $f=(1-d)(1-\eta/8)^n$, $h=(1-d)^2(1-\eta/4)^n$. The conditional mean is $8(1-f)$ and the expected pair count is $28(1-2f+h)$. The checks independently evolve the distribution of occupied detectors starting with binomial background. A new photon at $j$ fired sites adds another with probability $\eta(1-j/8)$. With $d=10^{-5}$, $\eta=.82$ and weights $(.01,.985,.005)$ this gives a mean score 0.74358. Among the diagnostic alternatives, replacing every multiple result by the most negative score loses all sensitivity here. The column cert preserves this attempted 99% bound with exact one-sided binomial limits at rounded expected counts.

### Prospective full-record rule

For one independent experiment on 200,000 launches test $p_1\le.1$ under the stated model. Bound the upward bias in the mean score separately by .005. With $h_0=.6375+.3625(.1)+.005$, reject when

$$
\sum_{\rm launches}\log[1+(Y-h_0)/700]\ \ge\ \log100 .
$$

Each factor is positive and has conditional mean at most one under a per-trial conditional null. The product then has expectation at most one, giving size at most 1% by Markov's inequality. This also holds for an independent fixed source. No claim for arbitrary source drift under an average-only null. For the specified 0.5% pair model the total log has mean 18.167 and variance 0.719. Cantelli's inequality gives power at least 99.61% for this model with no added bias. These are prospective expectations, not observed statistics. The diagnostic variants have no separate significance claims.

Keep every active and inactive flag and all source triggers. Declare the trial clocks, reset intervals, gate, treatment of afterpulses, jitter and missing records in advance. Assign the lowest score for an unresolved trial when seeking rejection. A true local background process fits the detector model. Unknown setting leakage, unequal routing, side modes, crosstalk or a phase record available to the sites can break the model. The score range has width 665, so a bound by arbitrary trial corruption alone would need a fraction no larger than $.005/665$ for the stated bias allowance. No such precision or working 32-site apparatus is claimed. This is more demanding than trusted response calibration.
