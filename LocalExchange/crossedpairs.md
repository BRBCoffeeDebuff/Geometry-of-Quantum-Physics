# 69O · Two axes and one possible balance

[Index](README.md) · [Prior work and test design](crossedpairs-protocol.md) · [Program](crossedpairs.py) · [Data](crossedpairs-data.csv) · [Checks](crossedpairs-checks.csv) · [Recoil](crossedpairs-recoil.csv) · [Gaussian](crossedpairs-gaussian.csv) · [Trials](crossedpairs-trials.csv) · [Replay](README.md#replay)

**Two straight lines meet at one point.** Send a pair of equal-color signals in opposite directions along one line. If their energy per cycle can vary, their momenta may fail to cancel. The leftover arrow points along their line. Now take a different line. A nonzero leftover arrow identifies which pair was present. Only zero can belong to both.

Suppose we superpose these two alternatives with a plus or a minus sign. A reader restricted to the same total momentum must have some way to confuse the alternatives to see their relative phase. On the example below each signal has a ratio of 1 or 3 in proportions 80:20. Two independent draws balance with probability $.8^2+.2^2=.68$. The best sign reader succeeds with probability **84%**. If both take a common random value, success can be perfect.

![For perpendicular pairs, only the origin is common. A reference capable of carrying momentum can restore visibility as the angle changes](crossedpairs.png)

This uses a state space of waves on different directions. Nothing travels from one line to the other by taking a shortcut. The horizontal and vertical axes in the first panel show momentum components, with the energy coordinate suppressed.

## What relativity supplies

Use $c=1$ and a future null phase gradient $K=\omega(1,\mathbf n)$ with unit direction $\mathbf n$. Restore units by taking $K=(\omega/c,\mathbf k)$ and $P=(E/c,\mathbf p)$. Assume each label K is assigned a probability law for a candidate conserved four-vector P. The four components have joint classical values or a joint quantum spectral measure. Only K and fixed Lorentz scalars may enter the preparation law. Covariance means pushing the law at K forward by a Lorentz transformation gives the law at the transformed K.

**Then $P=A K$ almost surely and the law of A is common to the entire future null cone.** The [deterministic argument](../Retention/recoil-proof.md) extends to a probability distribution without assuming even one finite moment.

For a ray along the positive third axis write $v=P^0-P^3$, $u=P^0+P^3$, and transverse vector y. A null rotation fixing K acts as

$$
(v,y,u)\longmapsto(v,y+av,u+2a\cdot y+|a|^2v)
$$

for any transverse a. It preserves $uv-|y|^2$. The probability law must be invariant under every integer repetition. On $v\ne0$, the transverse ratio $y/v$ would be translated by a. Its component along a cannot have a translation-invariant finite probability law on the line, as seen by partitioning into unit strips. Thus $v=0$ almost surely. Now y is fixed and for each coordinate $y_i\ne0$ a unit shear translates $u/(2y_i)$ by one. The same argument gives $y=0$. Boosts and rotations relate any two positive null labels. A has units of action, and is nonnegative for future-directed P. Nothing here fixes its size or removes fluctuations.

A source velocity, a pulse envelope, a boundary normal, or another physical vector changes this premise. For example $P=A K+B U$ for a specified timelike U is a perfectly covariant family with that extra input. Ordinary Lorentz symmetry of a laboratory does not require that its preparations depend only on K.

## The additional condition that fixes A

Use two orthogonal branch labels commuting with the candidate total. Each branch contains **two** excitations of equal angular frequency, in opposite directions on its own axis. Assume independent coordinates $A_1,A_2$ of common law $\mu$ within each branch. Supply equal priors for the balanced plus and minus pure states. The sign is their only difference. All reader effects must commute with every total component. Account for every charge-bearing system, including references. Begin with no additional momentum spread.

For either branch on axis $\mathbf n$ the total is
$$
(\omega(A_1+A_2),\ \omega(A_1-A_2)\mathbf n).
$$
For axes distinct as lines, the only common spatial momentum is zero. The joint measures coincide on that line of energy values, with weight $p_a^2$ at energy $2\omega a$ for each atom of mass $p_a$ of $\mu$. Everywhere else the measures are mutually singular. By [sector discrimination](finiteoctave.md), with arbitrary mixing inside each common sector the optimum is

$$
S_{\rm opt}=\tfrac12\left(1+\sum_a p_a^2\right).
$$

One may simply measure the sign on the paired directions inside the common sectors and guess elsewhere. This argument also handles nonatomic parts, which give zero probability of equality for independent draws. The formula for two orthogonal branch alternatives presumes distinct labels even in the parallel control.

**Consequence.** Perfect sign readout forces a single A. In the stated covariant class that gives one constant $P=\kappa K$ at every frequency and direction of this species. The result needs neither an octave calibration nor a finite upper count of boundary states. Conversely any fixed $\kappa$, including zero, passes this ideal comparison. When observed success S exceeds .75 the largest atom m must satisfy

$$
m\ge (1+\sqrt{4S-3})/2.
$$

Indeed $\sum p_a^2\le m$ forces $m>1/2$ and the remaining squares sum to at most $(1-m)^2$. The two-point example saturates this. Exact momentum conservation with zero reference width is a singular idealization. An arbitrarily narrow continuous law still gives only half in this limit.

## Finite width of the total momentum

Allow all additional momentum, after a common translation, to differ from the displayed spatial vector by at most $\rho$ in Euclidean laboratory norm per branch. This is a bound on the *physical joint distribution* of the total, not the precision of a meter. No statistical independence of the residual is needed. Let the smaller angle between axes be $\theta>0$.

The support lies in tubes of radius $\rho$. In their intersection the axial vector from either branch is within $2\rho$ of the other line. Therefore
$$
|A_1-A_2|\le \frac{2\rho}{\omega\sin\theta}.
$$
If $q_w$ is the maximum mass of an interval of width $w=4\rho/(\omega\sin\theta)$, conditioning on the second independent draw bounds the chance of this event by $q_w$. The overlap integral of the two total laws is at most the geometric mean of their masses on the common region by Cauchy–Schwarz. Thus
$$
2S-1\le q_w .
$$
At $\omega=1,\rho=.01$, this gives width .04 for perpendicular axes and .08 at 30°. The bound becomes uninformative for parallel axes. If the radius fails on mass at most $\eta$ in each branch, restrict both amplitude densities to their good submeasures. The deleted square-root vectors each have norm at most $\sqrt\eta$, since $(\sqrt x-\sqrt y)^2\le x-y$ for $x\ge y$. The upper bound increases by at most $2\sqrt\eta$.

## Attempts to break the argument

1. **Only successful collisions.** Select exactly the balanced inputs and let them scatter onto the other line conserving the totals. All observed successes can have matching ratios, even if 32% never qualify. A cross section alone does not test the sign bound. [31M](../Retention/recoil.md) already shows that classical resonant waves can exchange continuously variable amounts.
2. **Only energy conserved, common fluctuations, or parallel labels.** Each permits perfect signs in the [discrete controls](crossedpairs-data.csv). A common scale can vary from run to run. Even covariance only fixes the one-particle law, not the independence of a pair.
3. **Coherent reference.** Add the same pure uniform square array of momentum labels on each branch with a degenerate energy coordinate. Enlarging the side from 1 to 64 steps of unit momentum raises ideal sign accuracy from 84% to **99.42%** in the [enumeration](crossedpairs-recoil.csv). This is an abstract joint charge model. A real massive support has recoil energy and a dispersion relation too.
4. **Continuous resolution.** For Gaussian individual ratios of spread s and independent isotropic Gaussian momentum spread a in the plane, the sum energy is independent of the difference. The two spatial covariance matrices are $a^2 I+2s^2\mathbf n\mathbf n^\top$ for the respective axes. Integrating the square root of the product of their densities gives affinity
$$
F=\sqrt{\frac{a^2(a^2+2s^2)}{a^2(a^2+2s^2)+s^4\sin^2\theta}}.
$$
This signed Gaussian stress test allows negative tails. It does not satisfy a hard radius bound. [Quadrature](crossedpairs-gaussian.csv) at 64 to 512 points per direction checks the expression. The limits of vanishing angle and vanishing recoil need not commute.

## What could be checked

In a programmable simulator encode each direction and ratio, initialize product amplitudes, and implement sign rotations only inside equal total sectors. Calibrate the allowed transitions, residual support, independence and absence of a sign label in the controls. Compare to the ordinary quantum formula above. A classical coherent wave array with the same degrees of freedom gives the corresponding output intensities. A physical independent-trial readout requires an additional detection model.

For the [registered orthogonal case](crossedpairs-protocol.md), $q_{.04}\le.8$ implies failure at least .10. Count all missing reports as wrong. At most 20 failures in 500 independent trials rejects this joint hypothesis with risk at most $2.42\times10^{-6}$ allowing .005 favorable bias. At .005 true error plus adverse bias the chance of missing the cut is $6.32\times10^{-8}$. [Computed tails and 40,000 simulated batches](crossedpairs-trials.csv). [320 diagonalizations and 400 tests of bounded residuals](crossedpairs-checks.csv) agree with the bounds. Seed 69015, $10^{-9}$ algebra tolerance and five sampling standard errors. These are simulated results. Existing light-by-light cross sections are not observations of the proposed signs.

**Decision.** The intersection of two lines simplifies the earlier scale argument under a stronger physical premise about a four-vector. Ordinary quantum mechanics assigns $\hbar K$ at the start. We still require a one-excitation input, coherent signs, isolated totals and independent factors. A fluctuating label may be a separate charge, not the generator of translations. Whether one can dispense with independent preparations is the important remaining question.
