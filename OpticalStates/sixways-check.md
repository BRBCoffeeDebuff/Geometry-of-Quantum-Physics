# A six-phase interferometer test

[Reader](sixways.md) · [Protocol and references](sixways-protocol.md) · [Proof](sixways-proof.md)

## Observable and comparison

Use one occupied input, a balanced interferometer and a fixed positive delay of one tick. The six states have amplitudes $(1,h e^{i\theta_j})/\sqrt2$ at times zero and one, with $\theta_j=2\pi j/3$ and $h=\pm1$. Choose each with probability $1/6$. Draw the measurement phase independently and uniformly from the three $\theta_k$ after preparation. Let $a_j=(\cos\theta_j,\sin\theta_j)$. Use an independent path marker with amplitude overlap .65. Both counters have efficiency $\eta=.90$.

A single middle arrival in exit $\sigma=\pm1$ scores $\sigma h\,\mathrm{sgn}(a_j\cdot a_k)$. Score zero otherwise, including no click, multiple clicks and out-of-gate arrivals. Count every source-defined launch. The first and last time each have probability $\eta/4$ in total. Summing the two optical paths gives the middle probability for sign $\sigma$ as $\eta(1+\sigma h\rho a_j\cdot a_k)/4$. The missed probability is $1-\eta$. Ideal single-photon launches have no coincidences. The score mean is $\eta\rho/3$ since the absolute cosine averages to $2/3$.

Under the [arrow assumptions](sixways-proof.md), the signed average over $k$ uses $\sum_k\mathrm{sgn}(a_j\cdot a_k)a_k=2a_j$. Thus the mean is $\eta R/3$ even without a common contrast. With $A=0$ and $B\le.10$, it is at most .181244. The quantum forecast is .195. A classical field with a normalized intensity readout can give the same fringe. Its intensities alone specify no one-photon count law.

## Single predeclared decision

At absolute mean bias at most .001 per prediction, use [266,554 independent launches](sixways-test.csv). Above .1881217782649 reject the constrained arrow model. At or below that value reject the calibrated optical forecast in this two-model comparison. The residual margin is .00587822 on either side. For a score in $[-1,1]$, Hoeffding's one-sided probability $\exp(-n\,\mathrm{margin}^2/2)$ is below .01. The other cases are mathematical checks. No experimental data.

Characterize the herald and missed fraction, source coherence and balance, phase drift, marker overlap, timing spill, dark events, false heralds, multiple photons, recovery and asymmetric losses with independent calibrations. Bound the total change in the score, including any distinguishability of source labels and deviations from the common middle mass. For instance .001 of bias permits a contrast error of only .00333 if nothing else is wrong at efficiency .90. If that budget cannot be met, withhold the numerical decision.

Use independent tomography and randomized mixtures of actual preparations to align the target operational equivalences, checking other modes and side channels. See [Mazurek et al.](sixways-protocol.md). Equality of measured probabilities does not imply equality of hidden distributions. Even a tiny operational discrepancy can encode a perfectly legible hidden label without a continuity assumption. The limits on $A,B$ are hypotheses. For $(.07,.11)$ the optical target already has a model. No broad test of hidden variables or of quantum theory follows.

## Numerical record

Python 3.12.14, deterministic. Run [sixways.py](sixways.py) and [sixways_plot.py](sixways_plot.py) per [Replay](README.md#replay). Five tables and a figure reproduced byte for byte in an isolated directory.

* [Rational active sets](sixways-vertices.csv) give 17 distinct vertices before collapsing identical costs. Their symmetrized laws give the target vectors to within $4\times10^{-16}$. [Surface](sixways-surface.csv) evaluates the analytic answer.
* [Independent linear programs](sixways-data.csv) optimize the six distributions directly with absolute-value slacks. Six angular directions give .50 in place of .57735 at zero cost. This biased approximation excludes the diagonal directions. Twelve, 24 and 48 directions match to $10^{-8}$ at all twelve budget pairs, including the three held out. Allowing the triples to be unrelated recovers $2/3$ at $A=0$.
* [Complex amplitudes](sixways-optics.csv) include every output sign and three additional phase angles outside the design. Each entry matches the probability formula to $10^{-8}$. Grid refinements represent no additional trials.
