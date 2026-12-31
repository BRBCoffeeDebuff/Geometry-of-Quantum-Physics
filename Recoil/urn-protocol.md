# 28C · Does the receiver itself generate the uniform shares?

28 December 2026 UTC · [Source 154c10a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/154c10a0dffcb817f3f6fa86561d828fb2e51505) · [Single launch](bright.md)

**Question before calculation.** Drive a sequence of fresh full sources and fresh central columns into the same degenerate, lossless oscillators. Record central or active on every launch. Permit an arbitrary choice of analyzer basis on the emitted column, even based on earlier outcomes. Can one uniform random ray reproduce all these records starting from vacuum? Are its squared coordinates accessible before an outcome? Check also what changes for occupied receivers.

## Prior work and precise scope

* [Kumar](https://arxiv.org/abs/cond-mat/0204443), 2002 preprint Eq. (1) and following paragraph, already identifies two-trap bosonic growth with a Pólya urn and gives the uniform limiting fraction. See also [Kumar and Srikanth, Physics Letters A 359, 281–284](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200902209293691302), published 2006, metadata checked. [Shenoy H, Omkar, Srikanth and Srinivas](https://arxiv.org/abs/1110.0320), preprint Eq. (3), writes out precisely the first two coherent additions of stimulated two-mode atoms. Fixed-basis reinforcement, randomized fractions and their use for random numbers are prior work.
* [Fan et al.](https://arxiv.org/abs/quant-ph/0112094), published PRA 66, 024307 (2002), Eqs. (13)–(15), supplies the symmetric many-boson isometry. **Closest result in arbitrary bases.** [Brzić, Grinko, Studziński and Quintino](https://arxiv.org/abs/2603.23628), preprint, Eq. (2), Theorem 2 and Eqs. (10)–(11), identifies the environment of universal symmetric cloning with a measure-and-prepare conjugate channel for every dimension and copy count. Its measure and prepared outputs already give the common-ray formula for fixed positive numbers of input copies and additions. Vacuum follows directly by symmetric integration. No novelty claim for that representation.
* Traced the first idea from the atom model back to the urn and forward to optical proposals. For the second, checked special cases and related work including [Brádler et al.](https://doi.org/10.1063/1.3449555) and the more general 2026 statement. Open manuscripts and indexed searches only. Unverified publication status marked preprint. No inference of priority. What remains is to check the specific pulsed sequence, include center flags and history-dependent readings, and test the proposed role of this random variable in the minimum-distance program. Coherent erasure of the flags is a separate question.

## Frozen comparison

Keep [28B](bright.md) and count actual successful transfers, with no controller returning excitations to the receivers. Use known two-level amplitudes or a fixed resonant pulse for an analytic control. For the quantum comparator propagate the occupation amplitudes independently for all histories. For the classical comparator draw one ray per preparation and choose outcomes independently conditional on that ray and the clock with its recorded past. Compare also a fresh independent uniform ray on each transfer, a model that keeps only fixed-basis population weights with phases erased and an equal-step (unstimulated) control. Do not use the old minimizing selector to generate any outcome.

Use two modes, through four launches, with complex rotated analyzers, common and varying durations, coherent and mixed seeds, and a held-out adaptive three-mode tree. Include central records, zero pulse and no dephasing of the receivers except that implied by measurement. Compare unnormalized complete records by exact Haar monomial integration and independent dynamics. Numerical tolerance $10^{-8}$ per probability and total mass. Check a quadrature refinement in the binary case. Mismatched comparators must give at least one difference above .001. Store complete joint distributions for the held-out cases.

One prospective check uses two resonant, preprogrammed launches from vacuum. Set the first pulse for full transfer and use the same pulse again. Count all launches. Compare the contrast of same versus opposite measured labels with the choice of second basis changed on separate runs. Calibrate individual symmetric flips .02, registration .92 per arm and bound residual bias by .005 per setting. Use one primary contrast, size .01 and nominal power .95. Additional settings are diagnostics. A finite exchangeable law cannot identify the cause of its correlations. Distinguish this target from an assumed hidden race.

## Queries

~~~text
m3906  quantum Polya urn stimulated emission repeated atoms detector clicks Bose enhancement symmetric state reinforced random process spontaneous polarization cavity
m3907  "stimulated emission" "Pólya" urn photons bosons polarization cavity color Bose statistics spontaneous emission preference collapse
m3908  "bosonic" "Polya urn" stimulated emission photons laser modes coherent thermal statistics Markov chain spontaneous symmetry breaking
m3909  "quantum Pólya urn" boson creation operators state estimation stimulated emission de Finetti quantum optics
m3910  "Husimi" Q function quantum cloning channel complementary measure and prepare symmetric qudit anti clones state estimation SU(d)
m3911  "cloning" "complementary" "entanglement breaking" universal quantum cloning channel bosonic measure and prepare arbitrary input
m3912  bosonic channel quantum limited amplifier conjugate channel coherent states heterodyne phase conjugating measure prepare complementary stimulated emission cloning arbitrary states
m3913  "entanglement-breaking" universal cloning channel complementary conjugate coherent states qudit symmetric environment Husimi
m3914  "cloning" "anti-clones" estimation equivalence finite number separable anticlones SU(d) environment joint output symmetric space
m3915  "universal cloning" phase conjugation measure prepare M to N conjugated copies optimal anti-cloner spin coherent state exact integral
m3916  bosonic add photons sequential conditional probability "Husimi" repeated additions Q-function Bayes distinguish polarization coherent state quantum trajectory
m3917  quantum optics repeated single photon addition stimulated emission repeated excited atoms random phase emerges measurement quantum urn
m3918  continuous quantum measurement spin coherent Q Husimi simultaneous qubit measurement POVM quantum trajectory Bayesian update SU(2)
m3919  quantum cloning quantum de Finetti measure prepare coherent states symmetric output channel finite many uses anti-cloning identity
m3920  Pólya urn bosonic stimulation quantum theory of measurement Born rule clicks pointer selection laser statistics distribution
m3921  "quantum" "stimulated emission" "Dirichlet distribution" population frequency modes Bose-Einstein laser statistics random polarization
m3922  "bosonic stimulation" reinforcement "Pólya" laser collapse Born probability light measurement 2026
m3923  quantum Polya urn photon emission boson creation output classical representation POVM reinforcement polarization physics 2025 2026
m3924  "cloning" covariant channel symmetric power SU(d) complement coherent state proof lossless optimal minimum Wehrl entropy Lieb Solovej
m3925  "anti-cloning" "coherent states" measure and prepare k to m conjudits conjugate transpose optimal map cloning environment correlations
m3926  "Optimal physical approximations of pure-state cloning and transposition" Brzić DOI arxiv complementary channels 2026 published
m3927  "Bosonic stimulation and the irreproducibility" Kumar "Polya" DOI physical journal
m3928  Shenoy Unique Quantum Random Number Generator using Bosonic Stimulation DOI Polya urn published
m3929  "optimal physical approximations" transposition channel measure prepare cloning 2026 universal cloning "complementary" previous proofs bosons adaptive measurement
m3930  phase conjugate coherent state cloning finite symmetric complementary environment channel measure prepare Bruß Werner stimulated emission 2026 theorem
m3931  photon addition "urn" quantum adaptive polarization tomography successive emissions environment sequential adaptive output measure prepare Pólya urn stimulated phase erasure
m3932  "Pólya" urn quantum stimulated emission photons sequential exchangeability Dirichlet conjugate prior detector bosonic incoherent temporal sequence misses
m3933  "quantum Pólya" urn beam splitter quantum walk bosonic quantum process emission phase analyzer coherent polarization multi modes 2025 2026
m3934  Pólya urn "bosonic" stimulation natural realization photonic optical laser number Pólya random generator experimental realization 2026 mode experiment
m3935  Bayesian measure prepare spin coherent POVM Pólya urn stochastic process conditional exchangeable quantum instrument predictive distributions adaptive quantum tomography trajectories
~~~

~~~text
m3954  "Kumar" "Srikanth" "stimulation" Pólya urn 359 281 bosonic entanglement urn natural realization DOI
m3955  site:arxiv.org "Kumar" "Srikanth" bosonic stimulation Polya process
~~~
