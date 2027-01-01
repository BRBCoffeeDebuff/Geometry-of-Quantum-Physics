# 71P · Can a common vacuum zero fix the scale?

[Index](README.md) · [Prior work and test design](vacuumzero-protocol.md) · [Program](vacuumzero.py) · [Data](vacuumzero-data.csv) · [Integrals](vacuumzero-integrals.csv) · [Modes](vacuumzero-modes.csv) · [Risks](vacuumzero-trials.csv) · [Replay](README.md#replay)

**Imagine setting the zero on an energy meter.** You can subtract one number, fixed for that instrument at its current resolution. Or the instrument could track a feature of the field and remove a different background each time. For a field whose overall strength can fluctuate, the two procedures need not agree.

In our Maxwell model, **a single numerical zero and a finite limiting energy variance force a constant scale**. This holds even if two fields always fluctuate together, the loophole in [the mixer](mixscales.md). But the same formula for a field-dependent background works in every sector and allows fluctuations. The distinction concerns what is subtracted from the raw square of a field. It is more demanding than saying that the instrument always uses the same algorithm.

![With a common numerical zero the mixed scale variance grows. Subtracting the central background keeps it finite.](vacuumzero.png)

## Which physical assumption connects energy and the clock?

Use the [free pair matrix](travelfrequency.md) with $c=1$, strength $a>0$, and [70W](onecenter.md) with central multiplier V of mean one. Let $m_2=\|V\Omega\|^2$. Take as a **physical calibration** the Maxwell energy density $\lambda(E^2+B^2)/2$, with positive constant $\lambda$ fixed by a field and work standard. In these units $\lambda a$ has units of action. Use the ordinary positive time generator K, in angular frequency units. Remove the vacuum contribution locally, with the precise prescription specified below.

For the free quadratic charge, with the vacuum term removed in each sector, one obtains on finite wave packets

$$
H_{\rm field}=\lambda a V K .
$$

Here is a way to verify this as a quadratic form. Represent the moments by a measure for $v\ge0$ and place ordinary unit-strength Maxwell fields multiplied by $\sqrt{av}$ in each fiber. This realizes the polynomial inner products and all translations by [70W](onecenter.md). Restrict matrix elements to the polynomial span. No unique representing measure or sharp observable for V is required. In transverse plane-wave normalization each positive-frequency electric amplitude has coefficient $\sqrt{|k|/2}$ times a unit polarization, and the magnetic polarization is $\widehat k$ crossed with that polarization. The spatial integral pairs two annihilators at $k,-k$, for which the magnetic and electric products cancel, and likewise for two creators. Mixed terms at equal k add. After vacuum subtraction, the two orderings and two fields give one coefficient $|k|$ per polarization. With the usual measure $d^3k/(2\pi)^3$ the resulting number-weighted integral is the time generator because modes evolve as $e^{-i|k|t}$. Restoring the fields' strength gives the formula.

This computation can be made first with finite sums in a box excluding zero momentum. In the continuum take the spatial integral of the normal-ordered **matrix elements** on smooth finite-particle packets away from zero, using Fourier inversion. Their finite spectral moments permit the polynomial scale factors. This statement is about the charge form. It does not assert strong convergence of sharp spatial cutoffs or self-adjointness of a product of minimal operators. With a scalar subtraction and a nonconstant scale the leftover uniform background prevents this same finite total charge in general.

Thus the per-field law of [71O](twoledgers.md) follows for this free-field calibration. Neither the measured stress formula nor its coefficient is fixed by the time geometry alone.

## One worldline, one time width

At a fixed point, smooth **each field before squaring** by a spatial Gaussian of standard deviation $\epsilon$, with Fourier multiplier $e^{-\epsilon^2 |k|^2/2}$. Average the resulting energy density with a normalized Gaussian in t of standard deviation $\tau>0$. Write Y for this unrenormalized average. Use vacuum vectors of the smears, with expectations in $\Omega$. At finite $\epsilon$ these integrals of products exist on the vacuum by the Gaussian cutoff and the second and fourth moments. A time average of one quadratic operator is distinct from making a sequence of sharp field measurements.

By angular integration each electric or magnetic component has two-point function

$$
C(t)=\frac{a}{6\pi^2}\int_0^\infty k^3 e^{-\epsilon^2 k^2}e^{-ikt}\,dk .
$$

The six components have vanishing off-diagonal correlations at this common spatial point. In particular the mixed block is odd in wave vector. Hence

$$
\mu_\epsilon=\langle Y\rangle=3\lambda C(0)=\frac{\lambda a}{4\pi^2\epsilon^4}.
$$

The [ordinary Wick calculation](vacuumzero-protocol.md) gives the fixed-scale centered variance

$$
D_{\epsilon,\tau}=\frac{(\lambda a)^2}{12\pi^4}
\int_0^\infty\!\!\int_0^\infty k^3 l^3
e^{-\epsilon^2(k^2+l^2)-\tau^2(k+l)^2}\,dk\,dl .
$$

There are six components and two cross contractions each with prefactor $\lambda^2/4$. Positive frequencies **add** because the ordered product uses $C(t)^2$. Put $s=k+l$ and $u=k/s$. At zero cutoff the u integral is $\int_0^1 u^3(1-u)^3du=1/140$ and the s integral is $3/\tau^8$. Thus

$$
D_{\epsilon,\tau}\nearrow D_{0,\tau}=\frac{(\lambda a)^2}{560\pi^4\tau^8}
\quad\text{as }\epsilon\downarrow0.
$$

## What the common scale adds

The full fourth moment multiplies **all** pairings, including the disconnected one, by $m_2$. In particular $\langle Y^2\rangle=m_2(\mu_\epsilon^2+D_{\epsilon,\tau})$, and $\langle V\Omega,Y\Omega\rangle=m_2\mu_\epsilon$. Consequently

$$
\begin{aligned}
\mathrm{Var}(Y)&=(m_2-1)\mu_\epsilon^2+m_2D_{\epsilon,\tau},\\
\|(Y-\mu_\epsilon V)\Omega\|^2&=m_2 D_{\epsilon,\tau},\\
\|(Y/\mu_\epsilon-V)\Omega\|^2&\le\frac{m_2}{35}(\epsilon/\tau)^8 .
\end{aligned}
$$

This is a vacuum-vector calculation independent of which moment measure represents V. Subtracting **any scalar** leaves variance unchanged. At fixed $\tau$, bounded variance as $\epsilon\downarrow0$ is therefore equivalent to $m_2=1$. Then $\|(V-1)\Omega\|=0$, so centrality forces identity on the polynomial orbit. In that case the scalar $\mu_\epsilon$ also removes the mean. All dimensions agree since time and length coincide in the chosen units.

**Counterexample to a stronger inference.** Take $v=.8$ or $1.2$ equally, so $m_2=1.04$. The single operator prescription $Y-\mu_\epsilon V$ has bounded vacuum variance. Indeed its vacuum vectors converge in norm. In the paired momentum integral for their squared difference replace the spatial exponential by the squared difference of the two half-exponentials at different cutoffs. The integrable zero-cutoff expression dominates it. This prescription uses the same central variable that a field bracket can encode. It needs no observer reading a hidden label. Finiteness of *some* renormalized stress fluctuation does not exclude this model. A finite microscopic cutoff or a zero-integral time filter also escapes the divergent mean contribution. A state-independent rule need not be a scalar subtraction.

## Checks, and what an instrument would have to measure

[Two momentum integrals](vacuumzero-integrals.csv) use separate frequency coordinates and a sum and fraction with analytic sum integration. At $\epsilon=2$, eight nodes differ by .000166 before normalization. At 96 they agree to $10^{-9}$ throughout. [Finite oscillator matrices](vacuumzero-modes.csv) use Gaussian time quadrature and both scales at two frequencies, recovering the centered quadratic variance and the mode energy off the truncation edge. A classical real Gaussian process with identical symmetrized covariance replaces $C^2$ by $(\Re C)^2$. This gives half the sum integral and half an integral with $k-l$ replacing $k+l$. The latter diverges as resolution improves, already from a fixed-width strip around $k=l$ at large k. [Numerical control](vacuumzero-data.csv). Treating the quantum recording as a pre-existing real waveform would give the wrong variance even at fixed scale.

The [conditional design](vacuumzero-protocol.md) requires an actual readout of **the raw smeared quadratic observable**, one per independent preparation with the stated moments in each sector. A photon counter or a conventional background-subtracted photodetector does not provide this by default. Assume independent calibration of resolution, field units, the raw mean and the measurement coupling. At $\epsilon/\tau=.5$ count $|Y/\mu_\epsilon-1|>.10$. In sector v the normalized mean is v and the variance is at most $v^2(.5)^8/35$. With at most .01 absolute reading error, classification failure for 1 versus .8 or 1.2 requires a deviation of at least .09 from the sector mean. Chebyshev and .01 further probability bias including losses give null event rate at most .02378 and alternative at least .97015. Reject above ten events in twenty independent trials. The [Hoeffding risks](vacuumzero-trials.csv) are each below .000145. These are design calculations only. Resampling a global sector, realizing the raw measurement and keeping this calibration are all unestablished.

**Assessment.** A local time average exposes the common multiplier that passive transfer cannot see. The conventional normal-mode argument remains the simplest route to total energy. The apparent gain in explaining a fixed scale depends on a stronger premise about the physical energy zero. Neither its necessity nor a numerical universal value, a discrete detector outcome or a departure from quantum theory has been demonstrated.
