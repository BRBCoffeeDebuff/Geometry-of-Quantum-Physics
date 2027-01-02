# 85S · When can phase reveal an integer ladder?

[Index](README.md) · [Prior work and test design](whenturn-protocol.md) · [Program](whenturn.py) · [Data](whenturn-data.csv) · [Scan](whenturn-scan.csv) · [Failed fits](whenturn-trials.csv) · [Replay](README.md#replay)

Suppose light shifts a reference pointer. Does the shift come in whole steps? Measure the mean and both pointer components after a quarter turn, half a turn and three quarters of a turn. A thermal integer ladder and a broad, completely continuous spread can give **exactly the same answers**. At a full turn the integer model sends no signal to the dark output. The continuous fit sends half.

![Two distributions with the same mean and matching pointer components at three settings, then a half-unit difference at one turn.](whenturn.png)

The surprising part goes beyond those three settings. **Choose any finite list of tests, each using less than a full turn of phase spread per unit shift.** If the integer model gives positive weight to every sufficiently high integer, there is a smooth continuous distribution matching all these tests exactly. Even finitely many ordinary moments, such as mean and variance, can be included when finite. At one turn a single exact dark reading can force the shift onto the integer ladder. Finite precision can only limit how far off the ladder the shift might sit.

## A direct construction

Use a conserved nonnegative shift $x$ on each run. An independently prepared pointer in an equal superposition picks up a phase $2\pi t x$ and is compared with its starting direction and the direction a quarter cycle away. Thus the two mean components give the real and imaginary parts of $C(t)=\mathbb E e^{2\pi i t x}$. The probability of the opposite or dark outcome on the first test is $(1-\operatorname{Re}C)/2$.

For the geometric law $\Pr(x=j)=.2(.8)^j$ the mean is four and
$$
 C(t)=1/(5-4e^{2\pi i t}).
$$
Set $c_k=C(k/4)$ so $c_1=(5+4i)/41$, $c_2=1/9$, $c_3=\bar c_1$. On $[0,4)$ put
$$
 f(x)=\tfrac14\left(1+2\operatorname{Re}\sum_{k=1}^3 c_k e^{-2\pi i kx/4}\right).
$$
This is positive since $2\sum|c_k|<1$. Fourier orthogonality gives the three exact moments and $C_f(1)=0$. Its mean $m=2-(4/\pi)\sum_k\operatorname{Im}(c_k)/k$ follows by integration. Add four independently with probability $(4-m)/4=.52070308\ldots$. This fixes the mean and leaves all four phase readings unchanged. This particular density is piecewise smooth. The existence proof below also admits smooth densities.

| Turns per unit | Integer dark rate | Continuous dark rate |
|---:|---:|---:|
| .25 | .439024 | .439024 |
| .50 | .444444 | .444444 |
| .75 | .439024 | .439024 |
| .625, held out | .443505 | .498352 |
| 1, held out | 0 | .500000 |

The extra .625 test rules out this particular fit with enough precision. A different fit can match all four shorter settings together. At mean .25 the same recipe is invalid, with a negative density and a negative shift probability. It also gives negative values for means one and two. This failed family illustrates the difference between ruling out a proposed curve and ruling out every continuous explanation.

## Why all finite menus below one turn have a continuous fit

Assume every input to the probe is through a single static parameter $x$ in $H_0(t)+xB(t)$, with a preparation, controls and effects independent of $x$, as in [85Q](numberturn.md). The source law is common across tests. The total width $W$ of a test counts every portion that probes the same draw, including joint observations. Only finitely many outcome probabilities are compared. Independent repetitions give products of matched probabilities. Measurements of another degree of freedom correlated with the shift, or a dynamical shift that changes under probing, pose other questions.

1. After removing scalar phase, the [propagator estimate](numberturn.md) gives $\|U_z\|\le\exp(W|\operatorname{Im}z|/2)$. A probability extends to the entire function $\mathrm{tr}[E U_z \rho U_{\bar z}^\dagger]$, of growth at most $\exp(W|\operatorname{Im}z|)$. Linear combinations of the finite menu and the polynomial moments therefore obey
   $$
   |F(z)|\le C(1+|z|)^d \exp(w|\operatorname{Im}z|),\qquad w=\max W<2\pi .
   $$
2. Suppose a real combination including a constant is nonnegative on $[0,\infty)$ and has expectation zero under the integer law. Every occupied positive integer is an interior zero and hence at least a **double zero**. Choose a positive integer $J$ above every gap. Form
   $$
   G(z)=F(z+J)/\sin(\pi z).
   $$
   In the closed right half-plane these singularities are removable and $G$ still vanishes at every nonnegative integer. For $|\operatorname{Im}z|\ge1$ division lowers the growth exponent to $w-\pi$. In the remaining strip use the lower bound on the sine away from disks of radius $1/4$ about integers and the maximum principle inside the disks. For the disk around zero use the removed zero on the whole disk. This gives polynomial growth in the strip. Hence $|G(z)|\le C'\exp(k|z|)$ there and throughout the right half-plane for some $\max(0,w-\pi)<k<\pi$. [Carlson's theorem](whenturn-protocol.md) gives $G=0$, so $F$ is identically zero.
3. Assemble the nonconstant readings into a real vector $v(x)$ and work in its affine span. Its integer expectation lies in the closed convex hull of $v([0,\infty))$. Any relative boundary point would have a supporting affine function, nonnegative on the curve, zero in expectation and nontrivial on the span. Step 2 excludes it. Thus the reading is in the relative interior.
4. A small simplex around that point in its span can have its vertices approximated by finite convex combinations of actual curve points. Strict containment persists. Replace those point evaluations by averages on smooth, compactly supported nonnegative bumps inside $(0,\infty)$. Continuity keeps the point strictly inside the new simplex. Choose the new barycentric weights exactly. This gives a single smooth probability density matching the menu. A zero-dimensional span is immediate. This is the finite-dimensional [moment representation principle](whenturn-protocol.md) with an explicit reason for interiority.

No bound on the heights or derivatives of the fitting densities is assumed. Nor is one fixed density claimed to fit **all** choices of shorter tests. The assumption about occupied integers matters. For support only at 0 and 1, the expectation of $x^2(x-1)^2$ is already zero and forces that support with four moments. Every second integer alone can be exposed by a half-turn test.

## What a full turn adds

At $t=1$ the dark rate is $d=\mathbb E\sin^2(\pi x)$. It vanishes exactly on laws supported on the integers. With $0<\epsilon\le1/2$,
$$
 \Pr\{\operatorname{dist}(x,\mathbb Z)\ge\epsilon\}\le d/\sin^2(\pi\epsilon).
$$
Even a very small nonzero bound allows a smooth law concentrated in narrow bands. The reference phase and unit of shift must be calibrated independently, including the zero. A floating offset tests a translated lattice instead.

There is also a version for the aligned pointer in [85R](fixedaxis.md). In the unit-sample construction use the normalized Dirichlet amplitude $M^{-1}\sum_{\ell=0}^{M-1}z^\ell$ for a flip. The same bounded-drive subsequence works at all rational detunings by diagonal extraction and extends by continuity to every real detuning. For $z=e^{2\pi i x/M}$ the transition probability tends to $\operatorname{sinc}^2 x$ with $\operatorname{sinc}x=\sin(\pi x)/(\pi x)$. Shift detuning to $x+1$ by multiplying the drive by $e^{-it}$ in the time coordinate of 85R, equivalently changing $b$ to $e^{it}b$. Now the only zeros on $x\ge0$ are exactly the nonnegative integers. This version has poor sensitivity far from zero. The balanced reference test gives the simpler quantitative bound.

## Reproduction and rejection

[The simulation](whenturn.py) evolves a balanced two-component probe, projects along two axes and averages over 256 integer inputs or a density with 32 and 64 Gauss–Legendre nodes on each of two intervals. The omitted integer mass is $.8^{256}$. Closed Fourier integrals provide independent checks. Across the scan all discrepancies were below $10^{-9}$, with small signed roundoff at zero. No pseudo-trials are counted. [Failed fits](whenturn-trials.csv) retain the positivity check.

Preselect the full turn as the only primary comparison of the two displayed laws. With each mean fixed to four, a turn error at most .002 changes either dark rate by at most $\pi(4)(.002)<.026$ by the derivative bound. Add .024 for readout, loss, drift and reference errors, independently verified. Then 128 independent trials with threshold .25 have either misclassification probability at most $\exp[-2(128)(.20)^2]<.000036$ under those assumptions. Calibrate the static coupling over the occupied range, bound the tail and include every missed readout conservatively. A large dark fraction rejects the calibrated integer model. A small fraction rejects this broad fit. It cannot reject every continuous fit at finite precision.

Both classical random frequency shifts and a diagonal quantum state give these phase statistics. The result is about the spectrum of the quantity coupled to a calibrated pointer. Identifying it with mechanical action or proving a universal conversion scale needs separate evidence.
