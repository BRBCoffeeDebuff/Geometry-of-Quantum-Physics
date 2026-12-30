# Checking the vacuum counterexample

[Reader](quietqubit.md) · [Proof](quietqubit-proof.md) · [Literature and protocol](quietqubit-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B quietqubit.py
OPENBLAS_NUM_THREADS=1 python3 -B quietqubit_plot.py
~~~

[Coherence scan](quietqubit-data.csv) · [Order and coupling checks](quietqubit-order.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 54008.

A 54-dimensional permutation acts on a qubit, a three-level battery and two optical modes each truncated at two. It commutes with total energy and is unitary on the full truncated space, including unreachable states. Send half of a Bell pair, trace out the battery and recover by two orthogonal optical subspaces. Completing the decoder on the unused subspace is arbitrary. For visibility $u$ of the initial store coherence and an error $\theta$ in the recovery phase, the off-diagonal element of the recovered pair is scaled by $u\cos\theta$ in its real part. The Bell overlap is $(1+u\cos\theta)/2$. All 195 points agree to $10^{-10}$, with identical quarter, half, quarter histograms. A number measurement of the initial store with its result discarded gives $u=0$. A randomized receiver phase also reduces average overlap to one half. The store marginal alone cannot establish the coherence premise.

For 360 pairs of battery distributions a separate linear feasibility program tests transport restricted to $k>b$. All decisions agree with the threshold inequalities at $10^{-8}$, with 168 feasible pairs. For these, quantile matching constructs the optical isometries including input phases. The complementary Gram matrices were scalar to $10^{-10}$ for dimensions two through four and ladders through eight. This checks the sufficiency construction. The necessity proof is independent of the numerical samples.

## Proposed discrimination

Use the source, independent herald and detector accounting of [54G](solelight-check.md), comparing the specified coherent two-level battery to a deliberately dephased control. Measure the battery energy distribution on independent sacrificial runs. Never measure which energy was consumed before the recovery test. On different randomly assigned launches read photon number or perform the fixed light-only decoder and joint Bell projection. Log all losses and failures. An optical phase reference, an operation coherent across neighboring number states, a number-resolving readout and an independent entangled input are essential. A conventional click after a phase-insensitive filter is insufficient. This is an engineered test, not a claim of current instrument performance.

As an alternative to the 54G comparison, use 8,192 independent launches for each binary statistic, absolute deterministic measurement bias at most 0.01 each and the same prespecified 99% joint lower limits $p_L,F_L$ with subtraction 0.027984. Test the sharp-energy inequality. Under the ideal coherent device the simultaneous event implies $p_L\ge0.1940$ and $F_L\ge0.9440$, above the corresponding ceiling of 0.892. The two-number control and experimental calibration would have to account for dark counts, multiphoton contamination, leak paths and phase jitter. A null does not refute the existence construction. A violation challenges the sharp supply model, fully consistent with quantum mechanics. Do not combine the two proposed tests without allocating the error budget.
