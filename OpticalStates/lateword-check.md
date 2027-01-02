# Checking a late word without selecting successful trials

[Reader](lateword.md) · [Proof](lateword-proof.md) · [Literature and protocol](lateword-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B lateword.py
OPENBLAS_NUM_THREADS=1 python3 -B lateword_plot.py
~~~

[83 rows](lateword-data.csv) · [Simulation](lateword.py) · [Figure](lateword_plot.py)

The coherent branch carries the full three-arm, eight-memory amplitudes. Check the counted pattern in the transformed basis, invert the writing by 21 different fractions, and compare direct Fourier intensities against both a reduced density matrix and the analytic overlap. Average the nine words exactly. For phase errors $\Delta_j$ in the complete inverse example, the correct probability becomes $|\sum_j e^{i\Delta_j}/3|^2$. A common timing error cancels only when it gives the same phase on all arms.

For 51 divisions vary the gap $d$ between the large share and two equal smaller shares. All meters use the 55J construction with orders $-1,0,1$ and are exactly reversible. The parameter in these rows is the gap. The decoder uses the square-root measurement on the three states averaged over the hidden offset. Eigenvalues below $10^{-12}$ are treated as null space, with uniform guessing there. An independent upper bound on any decoder is $1/3+\sum_h\operatorname{tr}(\rho_h-\bar\rho)_+/3$ by positivity of the three decision effects, capped at one. At $d=.97$, shares are .98,.01,.01, the reader gives 0.347083 and the upper bound is 0.348783. The rotation-width guarantee from the separate count and cost gives 0.399180. The three large-sensitivity controls get one. Eight further complex entangled examples use all 24 permutations at four sites, NumPy seeds 55510 through 55517. Check finite equalities and inequalities to $10^{-8}$. No independent-trial interpretation of grid points.

## Proposed held-out test

Prepare one excitation and three isolated reversible meters, selected randomly from four. Characterize branch independence, actual increment couplings, unused optical modes, cross-talk, switch isolation, return phase, loss and timing, including access to the random offset. The comparator is the ideal calibrated quantum circuit in the proof. Under a simple erasure model with single-excitation arrival and successful final readout of probability $\eta$, no spurious reports and exact inversion, $S=\eta$. Multiple inputs and dark events require additional bounds. Keep failed or ambiguous word trials as wrong and unresolved count trials as failures. No inference from postselected contrasts alone.

For a prespecified upper writing price $B\le.5$ and independent tag width $V\le1$, zero count failures in 100,000 independent trials give the one-sided 99.5% upper limit $p_U=1-.005^{1/100000}$. Thus $D\le.189114$ and $S\le.597387$. With 500 independent word trials the lower one-sided 99.5% Hoeffding allowance is 0.072790. At least 336 correct words rejects the joint alternative at family error at most 1%, before systematics. At a true rate .8 the chance of failing this threshold is at most $\exp(-1000(.8-.67)^2)$ by the same bound. If only $A=B\le.5$ is available, the alternative cap is 0.770870 and the same sample plan would need at least 422 correct instead as a separately chosen test. Add upper calibration and leakage allowances and divide the family budget again for further claims. Random interleaving must preserve the same source law. An untrusted branch-dependent source can defeat the comparison.

The near-perfect count requirement is stringent. A null result constrains this particular combination of hidden fractions, mark preparation and phase access. The comparison does not exclude coherent classical fields or a wave accompanying a particle.
