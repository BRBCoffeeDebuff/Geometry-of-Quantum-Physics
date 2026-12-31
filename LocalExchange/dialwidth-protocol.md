# 65B · How wide must a translating clock become near the optimal dial score?

31 December 2026 UTC · [Source 63fff631](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/63fff6314e31ee91f0c474a740ffcba5410de411) · [Plan](../RESEARCH_PLAN.md)

## Narrow claim and originality

Take the orthogonal delayed copies of [64X](guessdate.md) at **all integer shifts**. The extra output is an integer timestamp whose distribution translates with those shifts. The dial reads it modulo $n$. Use [64Y's phase score](datepairs.md) with an arbitrary phase label. Bound the loss in a single window using the timestamp distribution. Try to find the sharp leading product of time variance with the loss near the optimal dial. Check whether a joint measurement attains it, and distinguish a shift by one slot from continuous translation.

* [Nishiyama, Eq. (8)](https://arxiv.org/pdf/2010.13548#page=2), arXiv version, bounds overlap at given means and variances. [45-series comparison](../OpticalStates/quietsum-proof.md) and [a wave gain comparison](../WaveHistory/gain-proof.md) already use the argument. Combining it with [64Z](lastdate.md) is a baseline. It need not price all intermediate dates.
* [Busch, Kiukas and Werner, Eqs. (23)–(24)](https://arxiv.org/pdf/1604.00566#page=15), [JMP](https://doi.org/10.1063/1.5030101), treat number and angle uncertainty by supporting lines and ground states. [Werner, pp. 4–5](https://arxiv.org/pdf/1601.03843#page=4), [Frontiers of Physics](https://doi.org/10.1007/s11467-016-0558-5), describes covariant joint observables via seed states. [Lahti et al.](https://arxiv.org/abs/1702.02070), [J. Phys. A](https://doi.org/10.1088/1751-8121/aa83bc), address number on a half-line. Reconstruction by a sliding sequence and phase, Bloch reduction and harmonic oscillator uncertainty are established techniques.
* The specific cost combines a periodic reward for returning to a date with a finite summed phase score and actual timestamp variance. Searches covered discrete uncertainty, lattices, envelope limits, prior clock tests and later work. Indexed texts and excerpts only. No priority claim.

## Prospective comparison

Use $n=4$ and spacing $2\pi$ in inverse angular units with a flat action spectrum on $[1,2]$. Compare a Gaussian sequence, a periodic modulation of its amplitudes and a freely optimized sequence at fixed variance penalty. Propagate finite superpositions explicitly. Check a predicted large-width constant to 1% at standard deviation 64 by parameter refinement. Hold out other dial sizes and short widths. For a finite falsification use a calibrated timestamp histogram at width parameter 2 with modulation, a shifted-input check and an alternative that secretly uses the ideal phase score on pairs. If possible retain a preselected direct score on this histogram. Use 200,000 independent launches for the phase family, seed 65002, reject excess above .03 with total systematic allowance .008. Check whether the registered margin leaves power.

## Search log

~~~text
site:arxiv.org Hellinger distance moment lower bound mean variance Nishiyama shifted distributions fidelity Bhattacharyya overlap translation classical measures
site:arxiv.org quantum uncertainty relation unitary operator shifts variance angular momentum Massar Spindel Jackiw Mathieu function number phase Bhattacharyya translated wavefunction
site:arxiv.org time frequency phase estimation sequence number phase uncertainty cyclic shifts record clock repeated arrival distributions autocorrelation unitary translation
site:arxiv.org clock time covariance measurement joint continuous frequency spectrogram time POVM phase space discrete Weyl clock Gabor sequence number angle measurement optimal kernel localization
site:arxiv.org "phase and number" uncertainty offset variance phase sharpness tight bound ground state tridiagonal sine measures circle uncertainty Busch Werner
site:arxiv.org number phase uncertainty exact minimized angular variance optimal phase estimation translated coherent clock energy waveform 2025 2026
site:arxiv.org periodic graph uncertainty principle effective mass spectral band edge variance Bloch states ground state lattice harmonic confinement envelope small potential
site:arxiv.org number angle uncertainty minimum variance autocorrelation ground states angular moment discrete shift variance periodic lattice dispersion Mathieu
site:arxiv.org Breitenberger uncertainty periodic localized discrete sequences optimal variance first harmonic tight circular distribution
site:arxiv.org lattice quantum harmonic trap effective mass Bloch periodic hopping weak confinement lowest eigenvalues expansion first band effective mass theorem envelope
site:arxiv.org discrete phase space Gabor optimal window variance frequency interval pulse windows phase quantum Werner measurement uncertainty number angle
site:arxiv.org "discrete" "periodic" lattice "wave packets" uncertainty relations effective mass Heisenberg tight dispersion harmonic 2026
site:arxiv.org "Number and angle" Werner uncertainty relations optimal tradeoff Mathieu ground state Busch Kiukas circular variance
site:arxiv.org joint measurement "angle" "number" phase space covariant seed states rotation circle Werner Kiukas Lahti 2015 uncertainty relations
site:arxiv.org "discrete uncertainty" regular sequences discrete time continuous frequency exact minimum uncertainty time product Mathieu optimal signal 2013
"Nishiyama" "A tight lower bound for the Hellinger distance" journal doi
"Sharp uncertainty relations for number and angle" Busch Kiukas Werner journal doi
"Uncertainty relations for general phase spaces" Werner publication doi
~~~
