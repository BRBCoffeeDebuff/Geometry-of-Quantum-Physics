# 86V · Mix different pairs of modes

[Index](README.md) · [Prior work and test design](mixpairs-protocol.md) · [Program](mixpairs.py) · [Data](mixpairs-data.csv) · [Checks](mixpairs-checks.csv) · [Counts](mixpairs-trials.csv) · [Transmission](mixpairs-loss.csv) · [Replay](README.md#replay)

Two pulses can preserve a relative phase when both are turned in the same way. Try choosing two individual optical modes at random, mixing those, then choosing again. With four modes the experimenter needs six possible pairs and six transformations per pair. No receiver limited to the final wave can keep using an untouched relative phase indefinitely **for the uniform full-wave ensemble below**.

At a balanced split and 95% efficiency, twelve independent choices give a lower bound of **4.81%** doubles, assuming no additional loss. Transmitting 98% through each stage reduces that figure to **0.52%**. Eventually adding more lossy stages makes the comparison weaker.

![Loss in the private apparatus competes with erasure of shared information](mixpairs.png)

This result changes the preparation as well as the apparatus compared with the [two identical pulses](keepthephase.md). The proof assumes uniformity on the entire fixed-norm sphere of complex amplitudes. Two exact copies with a variable relative phase occupy only a thin subset. The theorem does not certify a finite mixing time for that preparation.

## The conditional bound

Let $z\in\mathbb C^m$ be uniform with $\sum|z_i|^2=1$, $m\ge2$. Let $T$ be the average over one uniform unordered pair and an independent equiprobable choice among its [six Jones transformations](keepthephase.md), with arbitrary fixed scalar phase on the transformed pair for each choice. Other entries stay fixed. The receiver in B has only the final vector and private randomness. A may know the input. Define
$$
\gamma_m=\frac{2(m+1)}{3m(m-1)},\quad
\kappa=\sqrt{(1+\sqrt5)/4},\quad
r_m=1-(1-\kappa)\gamma_m .
$$

For $k$ fresh steps and all binary response functions, the single rates $A,B$ and the double rate $C$ obey
$$
C\ge AB-r_m^k\sqrt{A(1-A)B(1-B)}.
$$

**Ideal replacement on a pair.** Let $P_e$ average over the full complex pair at fixed pair norm, conditional on every other coordinate. It is an orthogonal projection. The average $P$ of these projections has spectral gap exactly $\gamma_m$.

* Use squared amplitudes $x_i=|z_i|^2$ and their phases. The $x_i$ are uniform on the simplex, and phases independent uniform. On functions of the $x_i$ alone a pair projection uniformly redistributes its sum. [Caputo Eq. (2.7)](https://arxiv.org/pdf/0807.3415#page=6) gives gap $(m+1)/(3m)$ for the positive operator $\sum_e(I-P_e)/m$. Changing to a uniform pair multiplies by $m/\binom m2$, giving $\gamma_m$. For two modes one step is full replacement. The centered quadratic $\sum_i x_i^2-2/(m+1)$ attains the bound.
* Decompose all other functions into Fourier modes of the coordinate phases. Each pair projection kills every mode with a nonzero index at either endpoint, and preserves the index otherwise. At least $m-1$ pairs hit a nonzero index. The gap on each such sector is at least $2/m\ge\gamma_m$. In particular $z_1$ survives only choices missing coordinate 1. This checks that no slower unexamined phase sector is assumed away.

**Actual finite rotations.** Write $T_e$ for the six-command average on pair $e$. Its restriction orthogonal to $P_e$ has norm at most $\kappa$ by [86U](keepthephase.md), applied separately at every fixed outside vector. The remaining part is the identity. For any two centered unit functions $u,v$, let $a_e=\|P_e u\|^2,\ b_e=\|P_e v\|^2$. Then

$$
|\langle u,T_e v\rangle|
\le\sqrt{a_e b_e}+\kappa\sqrt{(1-a_e)(1-b_e)}
\le\kappa+(1-\kappa)(a_e+b_e)/2 .
$$

Averaging and using the ideal gap bounds both mean projection weights by $1-\gamma_m$. Hence $\|T\|\le r_m$ on centered functions, without assuming a symmetric command law under inversion. Iterate and apply the covariance argument of [86T](sixturns.md). No finite step maps a single point to an area density. The bound is for correlations with an already uniform input.

## Resources, measurement and checks

* Use four independently addressable components in one trigger, e.g. two time bins and two polarizations. Overlap the chosen pair coherently using calibrated storage and recombination. Keep relative delays, transmission and all unused ports under control. Each of twelve stages has 36 commands. Shield drive records and discard no trials. One photon with an empty spare input and matching direct detectors is unaffected by a lossless unitary on B collected in full. Coherent waves with independent Poisson detectors give $C=AB$. Compare every record as in [86T](sixturns.md).
* For the ideal staged apparatus, [60,000 synthetic triggers](mixpairs-trials.csv) with the same .001 pair probability, .0001 dark probability per arm, .95 efficiency and independent resets produced 29 doubles. Use one-sided exact binomial bounds at .01/3 per field, .001 bias each, .005 total variation in the whole command sequence and the conservative floor $A_LB_L-r_4^{12}/4-.005$. Reject only above the upper double limit. The resulting floor is .03616 versus .001783. The adverse-quantile bound gives at least 99% power by 10,000 gates with those assumptions, but fails to guarantee it by 5,000.
* Uniform additional transmission $\tau$ per stage in B alone changes the ideal single-photon target to $a=.475,\ b=a\tau^k$. The positive-floor requirement is $\tau^k>r_m^{2k}(1-a)/(a[a+r_m^{2k}(1-a)])$. At twelve steps on four modes this needs over 97.69% transmission per stage before any allowance for uncertainty. See the [loss sensitivity](mixpairs-loss.csv). Mode-dependent loss or leakage of the selected pair is a separate model failure. Recompute the count test from actual rates.
* Run **python3 -B mixpairs.py**, seed 8622. [Direct matrix checks](mixpairs-checks.csv) integrate every homogeneous quadratic monomial in the simplex variables, diagonalize the average and separately check the energy and complex-coordinate eigenfunctions to $10^{-9}$. Direct complex propagation uses 45,000 trials per case and a joint one-sided 99% Hoeffding check. These numerical samples are not independent measurements of an optical device.

A disconnected mixing graph preserves each block norm. An untouched spectator carries its own phase. Applying identical commands to both blocks preserves their complex inner product. All three controls survive in the code. Any continuously distributed invariant can provide a common uniform hand by its cumulative distribution. Thus the local apparatus and the preparation both matter.

**Decision.** The many-mode comparison is conditional. The next useful question goes back to [the original routing ensemble](../PhaseRouting/README.md). Can the repeated mixing itself explain the uniform input, and at finite duration does it justify the same predictions for the hidden winner and an arbitrary receiver?
