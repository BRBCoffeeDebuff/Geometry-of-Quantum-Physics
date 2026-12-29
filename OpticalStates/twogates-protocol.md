# 41U · Can two clock readings replace a shaped reference?

29 December 2026 UTC · [Source 2f20192](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2f2019256908b898a30555f228cc2a8f6d77c7f4) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

For a pure positive-frequency pulse in the first three Laguerre shapes, keep the [41T spectrum](twinpower-proof.md) and add cumulative probabilities for an ideal Fourier time measurement on identically prepared launches. Assume a calibrated width and time origin first. Seek uniqueness of the cost and test the stronger uniqueness of the state separately.

* The [phase retrieval survey, Theorem 4.8 and Pauli problem discussion on pp. 37–38](https://arxiv.org/pdf/1901.07911#page=31) gives zero-reflection ambiguities and the general two-marginal question. [Shkarin, Proposition I](https://arxiv.org/pdf/1209.1225#page=2) gives Pauli partners under different functional assumptions. [Jaming, Theorem 5.5](https://arxiv.org/pdf/1009.3418#page=20) recovers finite Hermite expansions at suitable pairs of fractional Fourier orders. The ordinary time-frequency angle and our one-sided Laguerre family are outside that argument.
* [Mallat and Waldspurger, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1404.1183#page=8) use complete wavelet modulus data on two scales for analytic signals. [Phase retrieval for wide-band signals, §4](https://arxiv.org/pdf/1905.04095#page=3) treats derivative data and additional intersecting segments. One spectral histogram and a few Fourier time bins are different observations.
* The [minimum-phase energy-delay theorem](https://wiki.seg.org/wiki/Appendix_N:_The_energy-delay_theorem) and all-pass filters are the closest signal-processing analogues to a cumulative energy difference on reflecting a zero. Attribute the ordering principle and the one-factor filter to prior work. The remaining issue is the number of fixed deadlines needed when the zeros themselves can vary and the desired output is a cost invariant under conjugation.
* Searched earlier and later Pauli pairs, finite Hermite and Laguerre expansions, wide-band uniqueness, minimum-phase pulses, temporal modes and Fourier interferometry. Journal articles, manuscripts and indexed excerpts accessible. Citation pointers establish context only. No priority conclusion.

## Frozen comparison

1. Assume an exact normalized spectral density and a clock with known offset. For degree up to two, compare the full Fourier time histogram with one or two arbitrary fixed deadlines, allowing thresholds to coincide with nodes. Try to break sufficiency with conjugate states, real or repeated zeros, independent retiming and finite timing noise. Analyze whether the state itself is identifiable. Keep the spectral energy measurement separate from the stated Fourier clock.
2. Use the [41T example](twinpower.md) at deadlines 0 and 1 in units of twice the pulse width. First deadline is primary. Classify the two promised inputs from the fraction before 0. Bias at most .01 per prediction and one-sided error .01 using a midpoint. Compare continuous and finite resolution. A second example should deliberately put a zero at the first deadline and use the second only as a diagnostic.
3. Check the analytic result against time integration and an independent frequency calculation, refine window and resolution separately. Compare random complex roots and hold out clock drift. Algebra tolerance $10^{-9}$, refined numerical tolerance $10^{-7}$, seeds 4127 and 4128. For a finite error budget explain when the measured gap fails. Treat every trigger as part of the record.

## Queries

~~~text
1 Pauli problem phase retrieval wave function polynomial times exponential half line positive support Laguerre functions position momentum Pauli partners gamma function
2 Pauli partners analytic signal one-sided support positive frequencies same modulus Fourier transform rational functions polynomial Pauli problem Cauchy wavelets pulse reconstruction
3 uniqueness Pauli phase retrieval finite sums of Laguerre functions halfline positive frequencies analytic signal endpoint power law intensity zero flipping
4 Pauli problem finite linear combination Hermite functions Fourier transform phase retrieval polynomial times Gaussian counterexamples Pauli pairs Jaming Shkarin fractional Fourier
5 single photon phase retrieval time frequency intensity measurements ambiguity Pauli partners 2026 temporal mode tomography quantum wavefunction
6 positive frequency half-line Pauli partners phase retrieval analytic signals same modulus on two axes Fourier modulus uniqueness Hardy space continuous Cauchy wavelets
7 all pass filter Pauli ambiguities zero flip one root time domain cumulative energy delay nonnegative minimum phase theorem Blaschke product continuous time zero flipping phase retrieval
8 minimum phase signal energy delay theorem all-pass filters partial energy integral Blaschke factors continuous time pulse delay Hamiltonian photon
9 Pauli pairs rational functions position momentum half-line support polynomials exponential Shkarin Pauli problem nontrivial partners
10 analytic waveforms same temporal intensity spectral intensity marginal constraint Pauli partners unique analytic positive frequencies ultrashort pulse phase
11 phase retrieval modulus of function and derivative ambiguity Hardy Blaschke zeros Wronskian analytic Pauli partners polynomial Cauchy Laguerre rational functions real Pauli partners
12 redundancy Pauli phase retrieval positive half line Hermite Laguerre functions two transforms |f| |Fourier f| Laguerre polynomial generalized eigenfunctions Pauli problem nonuniqueness
13 Akutowicz zero flipping time domain partner cumulative energy phase retrieval continuous minimum phase energy concentration identity one zero derivative group delay all pass
14 phase retrieval finite sums Laguerre polynomials Pauli partners pulse Fourier positive half axis time of arrival measure phase reconstruction nonuniqueness finite order pulses
15 quantum Pauli problem conjugate reflected zeros equal momentum position distributions polynomial wavefunctions rational functions analytic signals temporal support
~~~
