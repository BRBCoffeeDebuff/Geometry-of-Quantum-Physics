# 72X · Can one pulse test a common action across different frequencies?

1 January 2027 UTC · [Source ad6e9745](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ad6e97450153cb69bd3d19fa114607d1b766025b) · [Plan](../RESEARCH_PLAN.md)

## Target and screen

First ask what exactly closed resonant conversion forces for a finite set of mode energies. Drop it if a simpler comparison survives. Then test whether [72W's single finite displacement](onepush.md) extends to a multimode wave with a single clock and calorimeter. Assume the usual independent oscillator algebras, finite positive normal frequencies, possible hidden multiplicity, stationarity and a faithful Gibbs law for the measured energy. Allow arbitrary degeneracies at equal clock totals and no initial assumption of energy additivity for the calorimeter. Which directions fail when the pulse misses some frequencies or several have the same frequency?

* [Harper, Bustamante and Nazarenko, Theorem 1](https://arxiv.org/pdf/1212.3156#page=4), [J. Phys. A](https://doi.org/10.1088/1751-8113/46/24/245501), identify quadratic invariants from the null space of the triad matrix. The conversion count is established Manley–Rowe reasoning. See also the repository on [octave conversion](../Fields/energy.md), [finite passivity comparisons](../ActionScale/order.md) and [equal-frequency mixing](mixscales.md). Do not count a pump or a discarded mode as a closed exchange.
* [Tufarelli et al., assumptions A1 and A2 after Eq. (19)](https://arxiv.org/pdf/1109.2022#page=3), [PRA](https://doi.org/10.1103/PhysRevA.85.032334), use nonzero couplings and nondegenerate frequencies to generate displacements by waveform control. [Dark-mode theorems, Theorem 2](https://arxiv.org/pdf/2312.06274#page=13), arXiv version, discuss rank inside degenerate subspaces. Here one fixed pulse and its **clock translates** must suffice for the operator implication. No ability to choose its amplitude continuously is granted in that step.
* [72W's entropy and work sources](onepush-protocol.md) supply the equality condition. See [work distributions on quantum fields](https://doi.org/10.1103/PhysRevLett.122.240604), the [displacement calculation](https://arxiv.org/pdf/2008.09146#page=8), [PRA](https://doi.org/10.1103/PhysRevA.102.052219), and [later work in curved spacetimes](https://arxiv.org/abs/2510.08265). Known work formulas do not require us to identify an independent energy observable with the generator of the applied clock in advance.
* Also screened a more restrictive alternative for a later comparison. [Dephasing thermometry](https://doi.org/10.1007/s11128-017-1605-z), [heat cost, Eq. (2)](https://arxiv.org/pdf/2305.03436#page=2), [PRA](https://doi.org/10.1103/PhysRevA.108.062421), and [quench sensing](https://doi.org/10.1038/s41467-021-26868-7) connect fringe data and oscillator spectra. The current question allows interacting physical energies. Some sources were available only as preprints, abstracts or excerpts. No priority claim for combining these facts.

## Registered comparison

Use oscillator displacements with squared magnitudes one half on each of two modes. In dimensionless test units fix inverse temperature and candidate action to one. Primary frequencies are $(1,\sqrt2)$, held-out commensurate pair $(1,2)$. Match the mean deposited energy by changing the physical energy coefficients by $(+.6,-.6)$. Compare total clock change, work and the score in [72W](onepush.md) with the proposed dimensionless clock change clipped to $[-4,4]$. The scores are bounded, work is measured separately. The pair of oscillator models is a simplified control for a more general theorem. Compare unbounded exponential moments only analytically or using stable sums. Include an unilluminated mode and equal-frequency dark combination. Measure the conditioning of the time orbit when the frequencies approach one another. Compare one isolated sum resonance and the full set of resonances on three commensurate modes.

Use matrix exponentials at cutoffs 16, 32, 64 and an independent product of two known oscillator difference laws. Check agreement on the bounded score to $10^{-6}$ at the largest dimension. Compare integer exchange ranks and the real span of displacement differences. Use .005 absolute combined bias for the registered clipped score. At 500,000 trials for each of three independent components per specified case compare to the predicted midpoint. Require Chebyshev risks under .001 or report the actual requirement. Seed 72024, five standard errors plus .0001. Pilot 5,000. The secondary pair and other controls do not select this test. Calibrate frequency support, response to every occupied direction, inverse pulses, independent temperature and energy, clock resolution, discarded modes, losses and actuator work. Compare classical wave intensities separately from projective clock readings.

## Search log

~~~text
site:arxiv.org nonlinear optics generalized Manley Rowe invariants clusters resonant triads conservation laws null space nonlinear wave mixing reactions
site:arxiv.org resonant wave systems conservation laws collision invariants energy wave action commensurable modes three waves
site:arxiv.org controllability multimode harmonic oscillator single drive distinct frequencies phase space displacement simultaneous addressability
site:arxiv.org bosonic Gaussian systems controllability linear drive rank Kalman distinct frequencies unreachable dark mode degenerate
site:arxiv.org excitations translation orbit cyclic Weyl operator single smearing field algebra generated by time translations one oscillator CCR
site:arxiv.org complete passivity a temperature alpha automorphism modular group equality canonical KMS time clock state restricted channel
site:arxiv.org Hamiltonian identification multiple oscillators common energy frequency relation quantum conversion distinct frequencies E= hbar omega work
site:arxiv.org thermodynamic work multi mode quantum oscillator displacement multiple frequencies compound Poisson characteristic function work distribution heat
site:arxiv.org work measurement quantum field theory Weyl displacement characteristic function thermal equilibrium Ramsey scheme thermal spectrum
site:arxiv.org Weyl operator algebras generated by cyclic orbit Weyl displacements time translations real subspace symplectic commutant
site:arxiv.org "Quadratic invariants" discrete clusters Hamiltonian modes resonances null space Harper Bustamante Nazarenko
site:arxiv.org "dark-mode" theorem bosonic networks degenerate modes sideband cooling linear interaction
site:arxiv.org Kalman decomposition quantum linear systems controllability dark modes optical networks
site:arxiv.org gaussian quantum system "controllability" free rotations Weyl displacements first moments multimode oscillator Lie rank
site:arxiv.org "time translations" spherical Weyl operators "von Neumann algebra" standard subspaces local cyclicity timelike tube
site:arxiv.org KMS displaced states Araki-Woods relative entropy work displaced quasifree state quantum field thermodynamic spectral measure entropy
site:arxiv.org "work distributions" relativistic quantum fields linear coupling Ramsey coherent state thermal characteristic function
site:arxiv.org "frequency" "work" displaced multimode forced oscillator energy change temperature verify equilibrium spectroscopy energy gap
site:arxiv.org common oscillator addressed by single probe qubit reconstruction oscillator network tomography displacements commensurate frequencies
site:arxiv.org single qubit reconstruction oscillator network multimode phase space measurement Tufarelli displacement condition frequencies distinct recently
site:arxiv.org "dark-mode theorems" quantum networks DOI Phys Rev A rank 2025
site:arxiv.org "multimode" oscillator thermal equilibrium cavity work spectral function harmonic oscillator Gaussian Gibbs Jensen thermometer
site:arxiv.org thermometry spectral densities optical probe interferometric characteristic function single dephasing Ramsey bath harmonic oscillator coth temperature
site:arxiv.org direct estimation temperature of bosonic bath dephasing qubit spectral density filter function coth Ramsey 2026
site:arxiv.org quantum harmonic oscillator thermometer optimal probing heat dissipation dephasing Ramsey bath temperature work precision
site:arxiv.org non equilibrium spectral temperature thermometry Jensen convexity average thermal occupations Gibbs distribution oscillator fluctuation dissipation theorem coth effective temperature
site:arxiv.org "fluctuation dissipation" "Jensen" thermal bath effective temperature work sum rule generalized Gibbs thermometry single qubit
site:arxiv.org optimization filter function spectroscopy harmonic environment engineered displacement qubit probes non thermal modes energy equilibrium test temperature
~~~
