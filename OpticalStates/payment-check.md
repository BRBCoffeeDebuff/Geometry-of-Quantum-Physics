# 38L · Line probe counts and a lossy diagnostic

[Reader](payment.md) · [Sharp bounds](payment-proof.md) · [Prior results](payment-protocol.md) · [Replay](README.md#replay)

## Joint probabilities for the linear probe

Use one normalized incoming mode and the [38K ground probe](meter-proof.md), both initially in vacuum. The scattering unitary is $e^{-ig X P}$ with $g\ge0$. Test probe vacuum $B$ versus its complement $S$, and the outgoing field occupation $N$. These projectors commute across outputs. If observing the entire line, use the same matched complex mode for the count. Its shape may be broadband. The number of excitations and the energy divided by a single arbitrary frequency are not equivalent observations.

Define $G(z)=\mathbb E z^N$ and $G_B(z)=\mathbb E[1_B z^N]$. On ignoring the probe the field is a mixture of coherent displacements of amplitude magnitude $|gP|$ with $P$ normal of variance $1/2$. Its count conditional on this classical mixture variable is Poisson with mean $g^2 P^2$. For the blank the unnormalized wave is $e^{-g^2x^2/4}\psi_0$. Its Hermite expansion has only even occupations. Explicitly, using $\sum \mathrm{He}_n(x)t^n/n!=e^{tx-t^2/2}$ gives
$$
\int e^{tx-t^2/2}e^{-g^2x^2/4}\,d\gamma=
(1+g^2/2)^{-1/2}\exp\left[-\frac{g^2t^2}{2(2+g^2)}\right].
$$
Squaring the normalized coefficients and using the central binomial series yields
$$
G(z)=[1+g^2(1-z)]^{-1/2},\qquad
G_B(z)=\frac{2}{\sqrt{(2+g^2)^2-g^4 z^2}},\qquad G_S=G-G_B.
$$
At $g=1$, $G_B(1)=1/\sqrt2$, $G'(1)=1/2$ and $G_B'(1)=1/(8\sqrt2)$. The [unconditional table](payment-data.csv) starts as follows. Each entry is a fraction of **all** attempts.

| Probe | Zero in field | One | Two or more | Total |
|---|---:|---:|---:|---:|
| Blank | .666667 | 0 | .040440 | .707107 |
| Signal | .040440 | .176777 | .075676 | .292893 |

**Independent calculation.** At a field value $x$ the translated ground probe is coherent with real amplitude $gx/\sqrt2$. The joint amplitude for field $n$ and probe $k$ is
$$
c_{nk}=\int\frac{\mathrm{He}_n(x)}{\sqrt{n!}}\,
\frac{(gx/\sqrt2)^k}{\sqrt{k!}}e^{-g^2x^2/4}d\gamma .
$$
This vanishes for odd $n+k$, but summing over every $k>0$ allows both field parities on signals. The [calculation](payment.py) absorbs the additional Gaussian in the integration weight and generates the two polynomial families separately. Gauss–Hermite order $m$ is exact in arithmetic without roundoff when $2m-1\ge n+k$. The tail of either marginal after $K$ is at most $t^{K+1}/[(1-t)\sqrt{1+g^2}]$, $t=g^2/(1+g^2)$. For the probe marginal the same distribution follows by averaging a Poisson mean $g^2 x^2/2$ over the input quadrature. Add the two tail bounds to control the rectangular truncation. For an omitted first moment use the corresponding bound $\sum_{k>K}kt^k/\sqrt{1+g^2}$, obtained by applying $t\partial_t$ to $t^{K+1}/(1-t)$ with the prefactor held fixed.

* [Refinement](payment-grid.csv) includes $g=0,.5,1,1.5$. For $g=1$ with cutoff 8 in both systems, increasing order from 8 to 16 still leaves a marginal probability error .000218. It is mainly a missing-state error. At fixed field cutoff 8, raising the probe cutoff to 32 and order to 24 gives agreement below $3\times10^{-12}$ on retained states. The last rows satisfy $10^{-9}$ on all four gains. Counter probabilities below use the generating functions directly.
* [Alternative updates](payment-alternatives.csv). Independently integrate positive and odd amplitudes against normalized Hermite polynomials on $[0,10]$ with parity reflection. For each normalized polynomial the omitted amplitude is bounded by $\sqrt{\Pr(|X|>10)}$ by Cauchy–Schwarz. Vary both polynomial degree and integration order. Low-order grids alias high orders. Even with 512 nodes per half-axis, the positive amplitude through number 1024 misses about .00794 of the unconditional mean although the missing probability is only .00000258. Its cusp at zero matters. The odd amplitude agrees to $10^{-9}$ there. The exact [mean and one-excitation bounds](payment-bounds.csv) come from quadrature of the derivatives and the analytic integral, independently of this slow convergence. [Phase scan](payment-phase.csv) and [figure](payment_plot.py) show why squaring too early loses the prediction.

## What a counter could reject

Prepare vacuum, release the prescribed 38K probe, record its binary ground flag and use a separate number-resolving receiver matched to the complete outgoing mode. Compare to a device that emits one matched excitation on every signal and vacuum on every blank at the same flag rate. This is a control with a different state update. Both devices are allowed by quantum theory given suitable resources. A single threshold click cannot measure the proposed statistic.

Use one common preassigned gate per launch, total efficiency $\eta=.8$ including mode capture and independent Poisson background of mean $\mu=.001$ per gate. For either flag $y$ the joint count generator is $\exp(\mu(z-1))G_y(1-\eta+\eta z)$. For the replacement use $G_S=Sz$, $G_B=B$. The zero term and first derivative at zero determine the [observed table](payment-observed.csv). The script also sums the binomial loss probabilities directly through 96 incoming excitations.

| Model and bit | No counts | One | Two or more |
|---|---:|---:|---:|
| Linear probe, signal | .077126 | .153627 | .062141 |
| Linear probe, blank | .667485 | .012587 | .027035 |
| Replacement, signal | .058520 | .234139 | .000234 |
| Replacement, blank | .706400 | .000706 | .00000035 |

**One frozen decision.** In [3,170 independent attempts](payment-test.csv), use the fraction with a signal and at least two counts. Above .03118743 reject the imposed single-on-signal model with its calibrated background. Below it reject the calibrated translation probe, with equality inconclusive. With systematic allowance .004 per probability the adverse margin is $.06190641/2-.004$ up to rounding. The one-sided Hoeffding error under either simple benchmark is at most $\exp(-2n\,\mathrm{margin}^2)<.01$ with full precision. Keep all launches. Both extremes of assigning missing records must lead to the same decision. Further gain, phase and loss settings have no rejection role.

**Calibration targets.** Use independent probe reference preparations for flag errors, an independently characterized matched source for efficiency and number resolution, blocked gates for background, and interleaved source-off gates for afterpulses. Set launch spacing longer than certified recovery time. Measure coincidences in the same preassigned window, bound late leakage and pileup, and test number-dependent saturation. For this statistic one possible budget is .001 for residual nonvacuum input including multiphoton contamination in trace distance, .001 for flag error, .001 for counting imperfections beyond thinning, and .001 for efficiency and background together. A coupling of thinned counts gives error at most $\mathbb E N\,|\delta\eta|+|\delta\mu|$ under the simple models, so $|\delta\eta|\le.0015$ and $|\delta\mu|\le.00025$ suffice for the last part. Probe preparation and switching errors must fit inside the same budget or the test is inconclusive. The calibration is assumed, with no certification data here. Any statistical calibration risk is separate.

This test concerns excitation in the wave **after** interaction. It cannot establish a fixed transfer from a source to a detector. The distinction from [37Q](herald.md) is that the flag here is produced by coupling to an initially empty field. It supplies no autonomous source or record theory.
