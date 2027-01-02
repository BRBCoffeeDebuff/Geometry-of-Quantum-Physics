# 71T · How the arithmetic and harmonic means meet

[Index](README.md) · [Prior work and test design](workdrive-protocol.md) · [Program](workdrive.py) · [Data](workdrive-data.csv) · [Means](workdrive-means.csv) · [Trials](workdrive-trials.csv) · [Replay](README.md#replay)

**Change the stiffness of an oscillator, then repeat the same history while pushing it.** The change in stiffness distorts the spread of its wave. The push shifts the center. Subtracting the results isolates the shift, even if both controls acted together.

Suppose one underlying scale changes the strength of the wave fluctuations and the energy of an excitation in the same proportion. With controls set in energy units, the two comparisons yield the **arithmetic and harmonic means** of that scale. If the scale is equally likely to be .5 or 1.5, these are 1 and .75. Agreement is possible only for a constant positive scale under the assumptions below.

![Predicted energy and time generator excesses, and two ratios for five control cases](workdrive.png)

## Why the earlier coefficients change

[71S](twokicks.md) specified the unitaries directly. A source can instead set a term in the **physical energy**. These prescriptions differ if energy per unit generator varies. Here assume in each sector $v>0$ the same conversion $Av$ applies during the control as in free evolution. This is an extra dynamical premise. The experiment sets the history of the couplings, not the amount of work ultimately absorbed.

Let R be a finite column of canonical real quadratures with $[R_j,R_k]=iJ_{jk}$ in ordinary oscillator normalization, J the antisymmetric symplectic matrix. The physical field is $\sqrt v R$ in fixed reference units. With a symmetric real matrix M and real current f, take
$$
H_v(t)=A\left[\tfrac12 v R^T M(t) R+\sqrt v\, f(t)^T R\right]
$$
up to scalar terms. M and f have units of inverse time in these coordinates. Both histories are independent of v. With controls off, M returns to $M_0>0$, f to zero. Use a common centered vacuum of the free generator after subtraction of its ground value.

The time generator is $H_v/(Av)$. Thus
$$
\dot R=JM(t)R+J f(t)/\sqrt v,\qquad
R_{\rm out}=S R_{\rm in}+d/\sqrt v .
$$
The fundamental matrix solves $\dot S=JMS$, $S(0)=I$, so it is symplectic. The vector d solves $\dot d=JM d+Jf$, $d(0)=0$. This includes noncommuting control stages. It follows from the [ordinary affine evolution](workdrive-protocol.md) under integrable coefficients. In infinitely many modes one needs an implementable symplectic map, finite energy of its excited vacuum and a displacement of finite energy. No claim here constructs those controls in a relativistic apparatus.

## The comparison

Write B for the excess generator from modulation alone. In terms of the symmetrized vacuum covariance C, $B=\mathrm{tr}[M_0(SCS^T-C)]/2\ge0$ by ground-state minimality. Put $D=d^T M_0d/2$. Since the initial mean vanishes, there is no cross term with d. The excess generator for both controls is $B+D/v$, and the excess physical energy is $A(vB+D)$. With the same distribution of v in both experiments and finite $\mathbb E[V]$ and $\mathbb E[1/V]$ we obtain

| Measurement | Mean generator | Mean energy | Energy divided by generator |
|---|---|---|---|
| Modulation alone | $B$ | $A B\,\mathbb E[V]$ | $r_M=A\mathbb E[V]$ |
| Increment on adding the current | $D\,\mathbb E[1/V]$ | $A D$ | $r_F=A/\mathbb E[1/V]$ |

These are **ratios of means**. Both $B,D$ must be positive. Cauchy–Schwarz for $\sqrt V$ and $1/\sqrt V$ gives $r_M\ge r_F$ with equality only for a constant. For an independent copy $V'$ the exact gap has the useful form
$$
\frac{r_M}{r_F}-1=\frac12\mathbb E\frac{(V-V')^2}{VV'}
=\mathbb E[\cosh(\log V-\log V')-1]\ge\mathrm{Var}(\log V).
$$
This is a relative measure of spread. It gives no absolute value of A. At zero the assumed dynamical rule divides by zero. This test cannot exclude a separate silent sector by definition.

For operations localized inside both wedges of [71S](twokicks.md), the generator means could in principle be defined by the two relative entropy slopes. A single thermal or optical oscillator is not itself such a wedge. A useful measurement must infer the time generator independently of the physical energy, with no assumed value of their ratio.

## How it can fail

An unknown constant current multiplier rescales D by its square and cancels out. More generally with independent variation of the control settings from launch to launch one can average B and D if modulation has the same distribution with and without the current and all settings are independent of V. On the other hand, a current proportional to $\sqrt v$ makes the displacement independent of v. The two ratios then both become $A\mathbb E[V]$. Loss, steering the source using the hidden gain, or excluding weak launches could invalidate the inference. A passive rotation can give B zero. A force that returns the oscillator to the origin gives D zero. Neither case supplies two calibrations.

A classical ensemble with the same initial covariance and the same affine dynamics gives these same mean energies and quadratic generator averages. Geometry can supply a distinct definition of the generator under quantum assumptions. These mean values alone are not a test of quantization.

## Independent checks and precision

[Direct oscillator propagation](workdrive-data.csv) diagonalizes the physical Hamiltonian over three stages, four on the held-out pulse. An independent real affine solver propagates the two quadratures. The first pulse has $B=.01219,D=.32183$. At cutoff eight the generator error reaches .000152 for v=.5. At 100 levels all registered comparisons pass $10^{-8}$. Multiplying the current by .43 changes its energy increment to .05951 but leaves the ratio .75. The [correlated control and the two missing responses](workdrive-means.csv) expose the failed inferences.

The [precision design](workdrive-protocol.md) assumes the two ratio estimates per independent block each have calibrated Gaussian noise of SD at most .25 and bias at most .02, including all subtractions. Their difference has SD at most .5 even with perfect anticorrelation. With 600 blocks, rejection above .125 gives each risk at most $\exp[-600(.125-.04)^2/(2\cdot.5^2)]<.000172$ under equality and a true gap .25. [Simulated anticorrelated reports](workdrive-trials.csv), seed 71020, give −.0030 and .2250. This calculation specifies required precision. A noisy ratio with a small denominator need not be Gaussian, and no number of raw field launches per block has been established.

**Decision.** Keep the mean comparison as a short conditional result. The difficult parts are independent calibration of both quantities and physical control of the couplings. A simpler test should try to use only one energy meter and one linear source.
