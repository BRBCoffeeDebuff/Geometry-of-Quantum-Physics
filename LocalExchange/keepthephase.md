# 86U · Keep the optical phase

[Index](README.md) · [Prior work and test design](keepthephase-protocol.md) · [Program](keepthephase.py) · [Data](keepthephase-data.csv) · [Counts](keepthephase-gates.csv) · [Power](keepthephase-trials.csv) · [Steps](keepthephase-bounds.csv) · [Replay](README.md#replay)

A polarization arrow leaves something out. Two copies of a wave can give identical arrows and cancel when recombined, because one is half a cycle later. Could the detectors use that hidden phase to keep their answers opposite?

For a single uniformly distributed two-component wave, even a receiver that sees the entire complex wave faces a limit. Two fresh private choices among the [six rotations](sixturns.md) force **at least 2.3876% doubles** at the target marginal rates. This remains true when each command adds its own unknown constant optical phase. But if a second time slot carries the same wave with a random relative delay, that delay survives both rotations perfectly.

![A bound with the optical phase kept and a failure from two modes](keepthephase.png)

## Experiment and limits

Use a fixed temporal mode and pulse norm, balanced split with verified empty second input, direct counting without recombination and two separately chosen private transformations in B. The classical null sends a uniform normalized complex pair $z\in S^3$ into the two arms after removing known scale factors. B sees only the final transformed pair and its private noise. A may know all about the initial pair. The choice is independent of the input. Allow coherent access to the optical phase against a fixed reference. Any extra common random state, label of the command, altered timing or intermediate tap requires a different comparison.

Ordinary photon counting is unchanged by lossless transformations on these two polarization components when both are counted equally. Use the [86T](sixturns.md) one-plus-pair source, .95 efficiency, .0001 dark probability on each side and the same timing, reset and isolation checks. With .005 total variation error on the joint command probabilities and .001 per field for other calibrated bias, the [60,000 simulated independent triggers](keepthephase-trials.csv) give a floor of .01209 versus an upper double limit of .00203. Use one-sided exact binomial limits at .01/3 each for A, B and both, lower for the two marginals. Reject only for a positive gap. The conservative floor uses the product of the two lower bounds minus $\kappa^2/4+.005$, with the lower inputs capped at .50. With the same adverse-quantile power calculation as [86P](fourcuts.md), 40,000 gates suffice for 99% power. At 20,000 the guarantee fails.

**Counterexample.** Transmit two modes proportional to $z$ and $e^{2\pi i s}z$ with a uniform independent $s$, each at half the power. When the same matrix acts on both, their normalized complex inner product remains $e^{2\pi i s}$. Both sides can use disjoint arcs of this new hand. Every private choice can be hidden from the counters and the two ends can still agree perfectly about the relative phase. The single-mode assumption does real work. An extra degree of freedom can carry a signal even at low intensity if the response is unrestricted.

## Why unknown overall phases are allowed

Take the six matrices $U_j$ in [86T](sixturns.md) multiplied by arbitrary scalar factors $e^{i\phi_j}$. Let $T$ average the six pullbacks on functions of the full complex pair. We show that on zero-mean square-integrable functions,

$$
\|T\|\le \kappa=\sqrt{(1+3\rho)/4}=0.89945372\ldots,\qquad \rho=\sqrt5/3 .
$$

This is a conservative transfer of a published spectral estimate, with no claim of sharpness. The [screen](keepthephase-protocol.md) identifies the representation and operator results used.

**1. Which harmonics can occur?** Identify $z$ with the special unitary matrix whose first column is $z$ and whose second is $(-\bar z_2,\bar z_1)^\mathsf{T}$. Uniform spherical measure is Haar measure. The six special unitary matrices multiply on the left. A scalar phase of the input acts on the right as $\operatorname{diag}(e^{i\phi},e^{-i\phi})$. By the Peter–Weyl decomposition, the matrix coefficients of $D_d=\operatorname{Sym}^{d-1}(\mathbb C^2)$ span the space, with $d=1$ only constants. Diagonalize the right action. The blocks, up to transpose or choice of inverse convention, are

$$
M=\tfrac16\sum_{j=1}^6 e^{iq\phi_j}D_d(U_j),\qquad
q=1-d,3-d,\ldots,d-1.
$$

These are harmonics of an ordinary complex wave. No spin measurement or discrete energy has been introduced.

**2. Square to remove each scalar phase.** For unit vectors $v,w$,
$$
|\langle w,Mv\rangle|^2
\le \tfrac16\sum_j |\langle w,D_d(U_j)v\rangle|^2
=\operatorname{tr}\big(P_w\,\mathcal E(P_v)\big)
$$
with $P_v=vv^\dagger$ and $\mathcal E$ the average conjugation by the six representation matrices. Split $P_v=I/d+Q_v$. The traceless term has Hilbert–Schmidt norm $\sqrt{1-1/d}$. By Clebsch–Gordan, conjugation on traceless matrices decomposes into the **integer** spins $1,\ldots,d-1$, once each. Each occurs on the polarization sphere, so [LPS Eq. (1.2)](https://doi.org/10.1002/cpa.3160400402) bounds all these blocks by $\rho$. Thus $\|M\|^2\le 1/d+(1-1/d)\rho$, giving the stated result for $d\ge4$.

**3. The two small blocks.** At spin one the average is $-I/15$. At spin two use trace-free quadratics on the sphere. Direct substitution of the six rotations gives eigenvalue $9/25$ on diagonal differences and $(2\cos\theta+\cos2\theta)/3=-37/75$ on mixed terms. For $d=2,3$ replace $\rho$ in step 2 by $1/15,37/75$ respectively. Both bounds are smaller than $\kappa$. Taking all blocks proves the assertion. An extra independent random sign would kill every even-dimensional block but is unnecessary. With no scalar phases and that sign, only integer spins survive and the stronger sphere estimate applies.

**4. Return to the instrument.** Each independent transformation preserves the uniform law. After $k$ such steps the norm is bounded by $\kappa^k$ even if the scalar phases differ by stage. As in 86T,

$$
C\ge AB-\kappa^k\sqrt{A(1-A)B(1-B)}.
$$

One step gives only .001324 at $A=B=.475$, insufficient with the specified command error. Two steps give .023876. The rate calculation for a photon requires fewer assumptions. Here the geometric gain is knowing which hidden phase can help a classical counter.

## Independent checks

Run **python3 -B keepthephase.py**, seed 8621. The [matrix checks](keepthephase-data.csv) construct angular momentum exponentials and independently compress ordinary tensor powers through dimension seven, tolerance $10^{-9}$. They check every scalar weight through dimension 20 and at 25, with common, random and sign-valued additional phases. The all-degree proof supplies the bound. [Direct counts](keepthephase-gates.csv) use 250,000 independent draws per check, phase patterns up to 1,049 repetitions and a separate second-mode failure. The eight single-mode checks pass a joint one-sided 99% Hoeffding comparison. See the [step counts](keepthephase-bounds.csv).

**Decision.** The phase retained in a single complex pair does not restore the scalar-clock escape under these assumptions. A second jointly rotated mode does. Test transformations that actually mix different modes before treating a full optical history as one hand.
