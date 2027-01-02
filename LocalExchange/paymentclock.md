# 64W · Which energy readings can share a clock?

[Index](README.md) · [Prior work and test design](paymentclock-protocol.md) · [Program](paymentclock.py) · [Data](paymentclock-data.csv) · [Refinement](paymentclock-check.csv) · [Atoms](paymentclock-atoms.csv) · [Trials](paymentclock-trials.csv) · [Replay](README.md#replay)

Imagine reading the energy of every flash to arbitrary precision. Suppose the amount of action in every flash is exactly the same positive number and the entire energy is recorded. The reading would then reveal the frequency to arbitrary precision as well. An ordinary clock cannot be attached to this record. The problem persists if just **one part of the payment law** is sharp, even when the rest is noisy.

Here is the underlying reason. To tell whether a pulse has been delayed, a receiver must be sensitive to interference between nearby frequencies. Give two such frequencies completely distinguishable energy readings and that interference disappears. A clock that works for arbitrary delays must retain essentially all of this sensitivity as the frequency separation tends to zero.

![Two energy profiles and the surviving beat for the finite bands. The green area measures the overlap of their square-root amplitudes.](paymentclock.png)

This is a conditional obstruction to reading both quantities. It puts no prohibition on a fixed physical action that is inaccessible to the clock. A real instrument can have energy resolution, timing resolution, finite range, unobserved channels and an external energy source.

## Precise setting

Use one polarization, angular frequency $\omega>0$ and normalized action amplitude $\psi\in L^2((0,\infty),d\omega)$. Delaying by $s$ multiplies $\psi$ by $e^{i\omega s}$. A normalized positive operator valued measure reports a pair $(E,t)$ on a standard Borel label space and the real line. This is ordinary one-excitation measurement theory. [64P](fourphases.md) gives a route to quadratic means on finite mode spans. Here we assume the continuous extension, normalization, additivity and one record.

The label marginal is diagonal. Its probability on $B$ is $\int |\psi(\omega)|^2 K_\omega(B)d\omega$ for a probability kernel $K$. Only the **time marginal** must translate by $s$ on delaying any input. No covariance of the joint records, dilation symmetry of the clock, differentiability or finite time variance is required.

**Criterion.** Such a joint readout exists for some translating clock if and only if for almost every $\omega$ the entire law $K_\omega$ has a density with respect to a single fixed finite measure $\nu$. The exceptional set of frequencies must be common to all label sets. This is stronger than saying that every fixed $\nu$-null set is missed at almost every frequency. Exact reading $K_\omega=\delta_\omega$ illustrates the difference.

For the particular [64B](colorcost.md) calibration $K_\omega=\mathcal L(\omega J)$ with $J\ge0$, the criterion is precisely
$$
 \boxed{\mathcal L(J)=p_0\delta_0+g(j)\,dj \quad (j>0),\qquad p_0+\int_0^\infty g(j)\,dj=1 .}
$$
The atom at zero is an uninformative label shared by all frequencies. An atom at a positive value, a discrete ladder, or a positive singular continuous part precludes such a joint record. To see this, average $K_\omega$ over a strictly positive frequency density. The result has an ordinary density on positive energies by the change of variables $E=\omega j$ for each $j>0$, plus the common zero atom. As proved below this average can serve as $\nu$ whenever any dominating measure works. For a continuous payment density the converse uses $g(E/\omega)/\omega$ and the common zero label. An instrument reading only rounded energy bins can have a common counting measure even for fixed action.

## Proof in three steps

**1. What a beat can survive.** Let $A_h$ be the time marginal integrated against $e^{iht}$ for $h>0$. This contraction satisfies $U_s^*A_hU_s=e^{ihs}A_h$. Hence
$$
 (A_h\psi)(\omega)=a_h(\omega)\psi(\omega+h).
$$
Indeed the spectral projections of multiplication by $\omega$ intertwine with those shifted by $h$ by uniqueness of the Fourier transform. Thus $A_h$ kills inputs below $h$, and composing with the adjoint of the left shift gives an operator commuting with all multiplication projections. In multiplicity one it is multiplication by $a_h$.

For every fixed $h$ and almost every $\omega$,
$$
 |a_h(\omega)|\le \mathcal B(K_\omega,K_{\omega+h}),
 \quad\mathcal B(P,Q)=\int\sqrt{(dP/d\lambda)(dQ/d\lambda)}\,d\lambda,\quad \lambda=P+Q. \tag{1}
$$
To prove this, use normalized indicator functions on a short interval and its translate by $h$. The matrix element of $A_h$ is the interval average of $a_h$. Split the joint integral into a finite measurable partition of labels. On each part positivity and Cauchy–Schwarz bound its absolute contribution by the geometric mean of the two probabilities, since the time factor has modulus one. Shrink the intervals at common Lebesgue points. Use a countable sequence of nested finite partitions generating the label sigma algebra. The partition sums converge to the displayed affinity by conditional expectation convergence of the two densities in $L^1(\lambda)$ and hence of their square roots in $L^2$. This is the continuous-frequency version of the [prior overlap bound](paymentclock-protocol.md).

**2. Why even a singular fraction matters.** Fix any strictly positive probability density $p(\omega)$ and let $\nu=\int p(\omega) K_\omega d\omega$. Decompose the joint law $p(\omega)d\omega\,K_\omega(dE)$ relative to $p(\omega)d\omega\,\nu(dE)$. Disintegration gives, outside a null set,
$$
 K_\omega=k_\omega\nu+S_\omega,\qquad b(\omega)=\int k_\omega d\nu\le1 .
$$
The singular parts are carried by sections $N_\omega$ of one measurable product-null set. For almost every $\omega$, $\nu(N_\omega)=0$, so $K_v(N_\omega)=0$ for almost every $v$ by the definition of $\nu$. Interchange $\omega,v$. Thus for almost every pair only the two density parts contribute to affinity, which is bounded by $\sqrt{b(\omega)b(v)}$. If an initial common dominating measure exists, averaging its densities and using Fubini already gives $b=1$ almost everywhere.

By change of variables and Fubini there are arbitrarily small positive $h$ for which the pair conclusion holds at $v=\omega+h$ for almost every $\omega$. For any such $h$, (1) gives
$$
 |\langle\psi,A_h\psi\rangle|
 \le \int_0^\infty \sqrt{b(\omega)b(\omega+h)}\,|\psi(\omega)\psi(\omega+h)|\,d\omega
 \le \int_0^\infty b(\omega)|\psi(\omega)|^2d\omega .
$$
For the last step apply Cauchy–Schwarz and use the smaller integration domain of the shifted norm. The left side tends to one along these $h$ by continuity at zero of any real time probability's characteristic function. Take $|\psi|^2=p$. This forces $b=1$ almost everywhere. The argument does not require common Lebesgue points simultaneously for uncountably many shifts.

**3. Attainment.** For the common density choose the joint law
$$
 \frac{dt\,\nu(dE)}{2\pi}
 \left|\int_0^\infty \psi(\omega)\sqrt{k_\omega(E)}\,e^{-i\omega t}d\omega\right|^2 . \tag{2}
$$
Plancherel, first for a dense class and then in $L^2(dt\,d\nu)$, gives the required marginal and normalization. This is an isometry followed by a position readout, hence a positive quadratic measurement. It translates correctly. Fourier correlation gives equality in (1) for the kernel coefficient. The same operation is a bank of amplitude filters read by classical intensity meters. Its normalized intensity needs a separate rule to give one event. The construction allows ideal signal processing and does not ensure a causal finite-latency absorber.

## Numerical and experimental comparison

For equal in-phase bands $[1,1.1]$ and $[2,2.1]$ take $\log(J/J_*)$ Gaussian with standard deviation $\sigma$ and mean zero. Measure energy in units of $J_*$ times the frequency unit. The two log energy densities have equal width. Completing the square in (1) gives
$$
 V=2|\mathbb E e^{it}|\le10\int_1^{1.1}
 \exp\!\left[-\frac{\log^2((\omega+1)/\omega)}{8\sigma^2}\right]d\omega .
$$
The units make $t$ here the beat phase before folding. Only the two translated bands overlap at lag one. Formula (2) reaches the bound. At $\sigma=.2$ the limit is .246846, compared with .222815 if both bands were replaced by their lower edges. At .1 it drops to .003783. A delay of 2.7 multiplies the complex moment by $e^{2.7i}$ as verified separately.

For a proposed test prepare one excitation in the specified coherent modes. Read the same event's time and transferred energy, independently calibrating the energy kernel on narrow lines, phase, bandwidth, pulse jitter, dark reports, losses, multiphoton preparation, response time and recovery. Record each launch. A missing or invalid report scores zero and its full effect enters the bias budget. Verify the diagonal marginal on superpositions too. Unresolved energy gain or rounding can invalidate the assumed law. A true energy ledger would include stored energy, heat, external work and any escaped field. One can instead test a programmed energy **label** with narrower conclusions.

Use $2\cos t$ for the primary score. At 100,000 independent triggers and .025 total adverse bias, reject the calibrated conjunction for a mean above .3268462. Hoeffding gives false rejection below $4\times10^{-17}$ plus calibration risk. A deliberately separate draw of energy and ideal Fourier time gives mean one and missed rejection below $e^{-5000}$ in this design. It violates joint quadraticity. Simulated means were .24275 and .99810. No physical data enter.

Run **python3 -B paymentclock.py**, seed 64023. The simulation propagates each log-energy filter by FFT and folds the intensity. The finite time grid is periodic. At .2 width the 16-cell energy mesh missed the tolerance by giving a score error of $9.2\times10^{-6}$. At 256 cells in each band and 256 in energy the discrepancy is below $6\times10^{-10}$. Trial simulation uses 64 phases per beat. A [two-atom check](paymentclock-atoms.csv) shows why a single pair can mislead. Equal payments of one or two units share a possible energy at frequencies 1 and 2, with affinity .5. At 1.01 and 2.01 it is zero. The theorem requires an entire translating clock.

This removes the need for a covariant **joint** law. The remaining idealization is a clock working for all delays. What can finitely many possible launch dates test without that premise?
