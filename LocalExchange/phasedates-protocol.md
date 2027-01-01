# 76A · How much launch timing can survive a measured energy match?

1 January 2027 UTC · [Source 55d123d1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/55d123d1eb64f32297a6143b5b1cc8a54f444cf7) · [Plan](../RESEARCH_PLAN.md)

## Prior work and smallest useful difference

[75Z](spectralmatch.md) uses filtered spectra and recovers an operator on the illuminated span from exact data. Seek a direct bound on guessing a launch date from **the same successful records** using interference of two randomly delayed copies with measured energy as a phase correction. Keep arbitrary state-dependent marking and all failures, with no response diagonality or stationarity. Include windows on continuous dates. Check when the comparison really tests spectral payment.

* The geometric inequality is familiar. [Landau–Pollak form, Eq. (4)](https://arxiv.org/pdf/quant-ph/0502062#page=4), [PRA](https://doi.org/10.1103/PhysRevA.71.052325), uses angles to two measurement subspaces. [Englert, PRL 77, 2154](https://doi.org/10.1103/PhysRevLett.77.2154) gives the two-way visibility bound. [Bagan et al., Theorem 2, Eqs. (13)–(16)](https://arxiv.org/pdf/1708.03968#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.120.050402), already give the tight multipath guessing curve for path and phase games. Their symmetric optimum is the discrete comparator. See also [Coles, Theorem 1](https://arxiv.org/pdf/1512.09081#page=4), [PRA](https://doi.org/10.1103/PhysRevA.93.062111), and [NJP, Eq. (16)](https://arxiv.org/pdf/2601.13083#page=4), [publication](https://doi.org/10.1088/1367-2630/aeac7b), for entropic comparisons. No priority for the curve or the projection argument.
* [Kiukas et al., Proposition 1](https://arxiv.org/pdf/2011.07239#page=2), [PRA](https://doi.org/10.1103/PhysRevA.105.012205), bound compatible coherence by classical record overlap. [Frequency-resolved two-photon interference, Eq. (1)](https://arxiv.org/pdf/1904.03222#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.123.123603), uses the phase from relative delay and frequency difference. Here a single packet is put in a superposition of delays and the reference for correcting that phase is an independently measured store energy. [64X](guessdate.md) assumes a diagonal energy marginal plus a frequency prediction error. Replace them by a measured phase score. The positive-frequency uniqueness and failure of short scans in [75Z](spectralmatch-protocol.md) remain relevant.
* Searches covered complementarity, energy-resolved delay interference, errors, clocks, postselection, games, symmetry tests and later work. Public papers and partial indexes. No priority claim.

## Prior-work correction after computation

The first review cited 64X and missed its successor [64Y](datepairs.md). On the uniform grid of orthogonal inputs with complete readout, 64Y already uses the pair-phase experiment and tight curve, including the option of an energy correction. [64Z](lastdate.md) and [65A](cycledate.md) treat two intersecting finite windows. Credit that discrete result to 64Y. Retain the general date distribution, arbitrary overlap, subnormalized success operation, continuous-window bound and exact spectral converse in this note.

## Design

Use eight equally likely launch times $2\pi j/8$, a wave with equal amplitudes on angular frequencies 1 through 8, and trial action one. Use one contraction to a marked output with energy and a clock register. Compare no timing, a partial record with .04 of the normalized squared amplitude orthogonal to the constant date component after phase correction, and a perfect record. Primary common efficiency .80. Compare one random pair of dates and one random phase per launch against explicit vector averages to $10^{-9}$. Keep coincident draws. Check at least three phase-grid sizes. Test unequal losses, wrong action, phase aliases, hidden modes, unmeasured phases and timing inferred from an incompatible readout. Include continuous date windows, nonuniform sampling and a source carrying a second label. A point above the bound for a calibrated common instrument breaks the claim. Compare with conventional quantum evolution and wave intensities.

For one compatibility test use two batches of $2^{17}$ launches, fixed four equally spaced phases and a fixed decoder. Use one-sided family risk .001, deterministic bias .002 per unconditional statistic, and signed bounded-score concentration. Simulate 20,000 repeats with seed 76001. Keep all failures. The broken primary control reads out a different register in the timing runs. Other settings are exploratory. Never interpret a phase fit on an exact grid as a universal spectral law.

## Search log

~~~text
site:arxiv.org Englert visibility which way distinguishability unequal priors interferometer predictability duality relation fidelity
site:arxiv.org energy time joint measurement visibility time path distinguishability single photon interferometer frequency phase information delay energy time complementarity
site:arxiv.org time translation covariance quantum measurement observable measurement energy reference frame characteristic function error operational test shift
site:arxiv.org wave packet spectral interference tomography time delayed copies Fourier transform interferometry single photon spectrum energy dependent phase
site:arxiv.org distinguishability fidelity subnormalized states generalized Fuchs van de Graaf inequality positive trace unequal Helstrom
site:arxiv.org interferometer unitary symmetry tester fidelity quantum channels covariant time shift intertwining violation phase overlap block encoding energy conservation
site:arxiv.org delay interference phase random optical quantum Ramsey energy work characteristic function interferometer quantum measurement energy no click outcomes
site:arxiv.org erasure which way visibility corrected phase distinguishability quantum eraser conditional paths Englert Bergou phase feed forward optimal visibility
"Fringe Visibility and Which-Way Information" Englert Eq 1996 visibility distinguishability relation inequality Duke pdf
site:arxiv.org Englert Bergou "quantitative" quantum erasure duality visibility erasing conditional inequalities which way information sorting outcomes
site:arxiv.org Coles entropic interferometer Englert visibility predictability wave particle duality Theorem
site:arxiv.org phase modulated spectral interferometry single photons spectral shear time delay reconstruction phase Davis 2018 phase Fourier
site:arxiv.org watt spectral interferometry measuring spectral phase delay superpositions frequency resolved time bins distinguishability time energy photon
site:arxiv.org quantum measurement incompatibility coherence Hellinger bound Kiukas Schur product joint measurability
site:arxiv.org simple proof generalized wave particle duality predictability visibility imbalance density 2025 2026 quantum optical delay
site:arxiv.org "energy-time" "visibility" quantum erasure complementarity which path delays energy measurements frequency phase compensation quantum
site:arxiv.org multipath interferometry tight wave particle duality average visibility path guessing probability Coles coherence n-slit Bagán entropic 1/N
site:arxiv.org guessing time translation asymmetry wave particle duality games robustness of coherence path distinguishability pretty good measurement
site:arxiv.org general interferometers visibility guessing probability n paths average coherence equality optimal wave particle duality sum square roots
site:arxiv.org conditional min max entropy list decoding sup fidelity distribution point mass probability overlap Hellinger ball classical event sharp
site:arxiv.org clock covariance test symmetry Hamiltonian translational covariance estimation unitary group twirl dark probability Hamiltonian commutator noise symmetry testing hadamard
site:arxiv.org Landau Pollak uncertainty relation arbitrary projectors triangle angle arccos norm overlap subspaces
site:arxiv.org time-translation symmetry test unitary covariance channel twirling change of time explicit quantum circuits Hadamard
~~~
