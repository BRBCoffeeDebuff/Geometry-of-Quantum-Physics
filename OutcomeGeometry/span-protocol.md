# 35C · Every distance in a finite time window

29 December 2026 UTC · [Source af47c76](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/af47c763e4fac0bc7ba40d86978b992cf0a83121)

Take two positive-frequency orbits with the same finite action $A$, same mean energy and the same minimum squared distances from their respective initial waves at **every** delay $|s|\le T$. Is the coherent comparison phase fixed inside the interval? Bound the possible error relative to $A$ and $s/T$. Check compact bands, finite resolution and removal of the energy premise. Keep the absolute time of a wave separate from the delay between translated copies.

## Literature

* [Jorgensen and Niedziałomski, Example 7.14](https://arxiv.org/pdf/1212.3047#page=27) give different positive definite extensions of the same local exponential. [Recent discussion of response extension](https://arxiv.org/pdf/2309.02566#page=3) discusses additional analytic information. Local nonuniqueness by itself is established. The local exponential example has a cusp at zero and does not provide a finite first absolute moment for our cosine spectrum.
* [Analytic signal, Eqs. 16–17](https://arxiv.org/pdf/1105.5402#page=3) relates the missing quadrature to the Hilbert transform. [Lucarini et al., Eqs. 5–8](https://arxiv.org/pdf/physics/0302001#page=5) give multiply and singly subtracted dispersion relations, in particular Eq. 8 for the imaginary part divided by the argument. Use this known method with the slope at zero supplied by the energy. Their variables concern optical susceptibility, not a finite action measure of temporal displacements.
* [35B](delays-proof.md) gives the full-curve uniqueness argument and a three-time alias. Searched extension of correlations, spectral gaps, analytic signals, optical dispersion, finite observation and quantum noise. Checked a selection of preprints and search metadata. No claim of priority. The aim is an explicit positive-frequency pair with matched energy, an error estimate and a reproducible interference comparison.

## Frozen checks

Use $T=1$, unit action and the time convention $C(s)+iS(s)=\int e^{i\omega s}d\mu$. Measure the mean plus rate from two balanced paths controlling the reference and the translated pointer with the quarter-turn analyzer of 35B. For a pair of spectra the ordinary coherent law gives the same attenuation on the window and a phase to calculate. A rule supplied only the matched distances, action and energy predicts no difference if it predicts this experiment. Primary delay .85, hold out .1, .25, .5, .75, .95, zero and delays outside the window. Fix the first candidate as a positive sinc-to-the-sixth envelope with two cosine modulations centered at times 2 and 3, with equal unit support radii in the real correlation. Match the moments before inspecting the contrast. Retain any failure. Include a control with only one modulation.

Use direct spectral quadrature and an independent time-domain integral. Target agreement within $10^{-8}$ on the primary quadrature difference, with convergence of action and mean energy checked separately. Quantify finite band leakage and the precision cost. For one two-sided comparison to equality allow an independently bounded systematic difference of .0001, .01 two-sided risk under equality and .01 miss probability for the specified effect. If this allowance is too large, report the problem. No optimization over delay or normalization for that comparison.

## Search ledger

~~~text
n8034  local Fourier transform characteristic functions identical on interval different measures Levy continuity uniqueness probability distributions characteristic functions agree near origin moments perturbation spectral gap
n8035  truncated Hilbert transform analytic signal phase ambiguity finite observation interval hidden tails moment constraints Kramers Kronig subtracted difference estimate
n8036  finite spectral range subtractive Kramers Kronig extrapolation error cubic sum rule higher order Hilbert transform causality susceptibility optical phase
n8037  positive energy autocorrelation Fourier cosine transform on finite interval nonunique phase Hilbert uncertainty truncated inverse problem correlation function extension spectral measure
n8038  positive definite functions extension Krein interval difference moments spectral gap Fourier measure local agreement extensions nonanalytic Hilbert transform positive frequencies
n8039  phase recovery limited band subtracted Kramers Kronig extremal analytic functions positive measures Cauchy integral finite Hilbert transform uncertainty bound phase distance
n8040  coherent states geometric phase matching dephasing function over entire interval inaccessible Hilbert transform positive bath spectral density finite data quantum spectroscopy bounds
n8041  site:arxiv.org characteristic functions equal on interval Fourier transform measures extension local positive definite functions uniqueness Krein Jorgensen counterexample
n8042  site:arxiv.org multiply subtractive Kramers Kronig relations truncated bandwidth error control extrapolation sum rules phase finite interval Hilbert
n8043  site:arxiv.org subtracted Kramers Kronig phase recovery finite bandwidth truncation error bound dispersion integral moment constraints
n8044  site:arxiv.org analytic signal imaginary part real part known interval positive definite correlation local extension missing phase Hilbert bounds tails
n8045  site:arxiv.org harmonic analysis measures Fourier gap characteristic function moments spectral positive definite extension real interval phase sign
n8046  site:arxiv.org exact nonuniqueness inverse noise spectroscopy finite time window dephasing reconstruct spectrum correlations filter antisymmetric noise quantum probe
n8047  site:arxiv.org finite time knowledge real autocorrelation complex phase one sided Fourier spectrum Kramers Kronig inverse signal positive definite
n8048  site:arxiv.org spectral gap signed measures Hilbert transform difference finite time autocorrelation phase retrieval positive-definite cosine function moment problem
n8049  site:arxiv.org coherent states expectation transient phase response measurement dephasing half-sided spectral density Kramers Kronig zero temperature exact
~~~
