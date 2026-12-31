# 40V · Two clicks with a finite low-frequency cutoff

29 December 2026 UTC · [Source c389997](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c38999766384ec0df2f42daee57adacd7385234e) · [Plan](../RESEARCH_PLAN.md)

## Claim and sources

The ideal count in [40U](octaves.md) gave no cost for arbitrarily low frequencies. For its one incoming current excitation, can we certify an unconditioned two-detector coincidence rate in a finite band? Seek a bound without estimating an entire count distribution or resolving the particle and hole used as internal coordinates.

* [Bischoff and Tanimoto, Lemma 3.3 and §4, Lemma 4.2 and Theorem 4.3](https://arxiv.org/pdf/1111.1671#page=19) give the opposite commutators of the current with a fermion and its conjugate, and the one-pair representation. See [von Delft and Schoeller, §4.C](https://arxiv.org/pdf/cond-mat/9805275#page=12) for particle-hole oscillators. [40U's search](octaves-protocol.md) records prior work on production by an inner function.
* [Goldstein et al., Eq. (14), Fig. 3](https://arxiv.org/pdf/1208.0319#page=3) give the energy sum rule for the inclusive outgoing spectrum, which counts each outgoing photon per incident photon. [Inelastic decay from integrability, PRX Quantum 5, 020323](https://doi.org/10.1103/PRXQuantum.5.020323), [Eqs. (53), (G25)](https://arxiv.org/pdf/2308.15542#page=34) give the sum rule and a free-fermion spectrum. The Kondo expression is especially close to the product of phase factors at two different shares. Treat the shifted-phase mechanism, inclusive rather than exclusive spectrum, and energy sum rule as prior. Here take the general neutral phase multiplier from 40U and test a finite lower cutoff on the current modes.
* [Direct detection of down-converted photons, Fig. 3](https://arxiv.org/pdf/2405.00411#page=4) measures finite-band emitted power in a driven device. Its power spectrum is different from two valid clicks in a particular launch. The [earlier detector comparisons](../PhaseRouting/FollowUp/README.md) distinguish indivisible records from classical waves. A balanced splitter with vacuum in its other port and independent losses has the familiar binomial count statistics. No claim of a new detector principle or of priority. Screened original articles, public manuscript versions, neighboring models, later work and selected abstracts. Forward citation coverage incomplete.

## Fix before calculation

* Use the uniform relative band $[0.999,1.001]$ in units of a reference angular frequency, with $\theta=\pi/12$ and the exact infinite ladder. Keep [40U's conservative one-excitation loss](octaves-bound.csv) for the primary comparison. Define a hard quantum by a frequency in $[0.02,1.01]$ in those units. No access to the actual incident frequency per trial. Seek a lower bound uniform over this source band. Report separate costs for invisible low energy and for single high-energy remnants.
* One input excitation, a balanced splitter after the junction, vacuum in the unused port, two on/off receivers with efficiency at least 0.80 for each in-band mode. Use a common coincidence window, one launch per reset, no accidental double counting. Count all launches. The primary comparison is against a number-preserving 40T junction having zero ideal coincidences. With absolute bias at most 0.005 per probability after calibration, choose a threshold midway between the guaranteed limits and the smallest integer sample meeting both one-sided Hoeffding bounds 0.01 if feasible. No secondary tests for rejection. Treat independent loss and false counts separately. Give a classical comparator and retain the cost of actually measuring a finite-time event.
* Derive the inclusive spectrum. Check energy balance, phase sign and normalization using an independent finite fermion-to-boson calculation with explicit number distributions at small discrete total. Verify the identity, translation, an intentionally wrong sign, a discontinuous phase edge or a rapid phase winding, a broadening cutoff and a held-out second band at $\sqrt2$. Refine energy lattice, resonance range and frequency threshold independently. Seek $10^{-10}$ consistency on finite spectra and $10^{-5}$ or better stability on the primary integrated energy estimates. Numerical illustrations cannot replace uniform event bounds.

## Queries

~~~text
1 site:arxiv.org inelastic photon scattering incoming single photon number frequency resolved spectrum impurity Kondo Toulouse photon energy conservation integrable Josephson circuit
1 site:arxiv.org inelastic photon spectrum dynamical susceptibility scattering exact form factors massless boundary sine Gordon current photon scattering soft photons energy distribution
2 site:arxiv.org bosonization fermion particle hole excitation average plasmon number occupation energy difference finite differences fermion wavepacket current operators momentum density chiral boson
2 site:arxiv.org chiral fermion particle hole pair plasmons photonic scattering quantum Hall edge photon HOM photon counting chiral bosonization number density
3 site:arxiv.org fermionic bosonic correspondence current mode annihilation particle hole states hook partitions Schur polynomial cycle counts bosonic description fermion excited state Kac Moody charge
3 site:arxiv.org boson fermion correspondence bosonic modes occupation number single fermion Schur hook energy partition single particle entanglement Young diagrams
4 site:arxiv.org soft photon detection threshold inclusive scattering energy count multiple photons bounds infrared radiation microwave photon splitting frequency conversion number resolving detector efficiency
4 site:arxiv.org gamma photon down conversion waveguide frequency-resolved energy resolved spectral distribution multiple photons inefficient counting losses input microwave quantum impurity Kondo
5 site:arxiv.org exact quantum impurity photon splitting single photon frequencies energy spectrum form factor Toulouse point scattering probability elastic inelastic soft emission Veniard 2025
5 site:arxiv.org time domain measurement single photon inelastic down-conversion experiment many photons superconducting circuit resolved modes energy resolved frequencies 2026
6 site:arxiv.org Longo Witten endomorphism current boson fermion number distribution scattering photons measurement particle production observable Tanimoto Bischoff second quantization
6 site:arxiv.org charge density particle hole excitations normal ordering chiral one electron hole bosonization electron quantum optics exact plasmon scattering statistics energy total
7 microwave photon inelastic scattering exact solution photon splitting boundary integrability form factors resonant level formula frequency outgoing energy Kondo Toulouse photon light matter exact 2024 2025
7 inelastic cross section differential exact single photon boundary integrability microwave form factors processing inelastic spectrum photon scattering total probability energy sum rule Kondo impurity
8 site:arxiv.org bosonization current annihilation fermion hole partition commutator creation density chiral current boson fermion correspondence on real line charge normal ordering formula current photon occupation
8 site:arxiv.org mathematical introduction bosonization von Delft Schoeller commutator annihilation fermion creator density fluctuation exact boson current mode commutator
9 site:arxiv.org fermion hole pair boson number average hook partition boson fermion correspondence bosonic mode occupation single particle hole Berenstein coherent states Young diagrams
9 site:arxiv.org bosonization quantum Hall edge excitations coherence photon quantum optics radiated photons single electron hole pair emitted plasmon number spectral density microwave photons
10 site:arxiv.org detection threshold probability multiple photons photon splitting inelastic energy resolved soft photon spectrum Josephson junction flux energy conservation inelastic conversion experimental output frequency finite bandwidth detector lower bound 2026
10 site:arxiv.org measurement average photon number frequency resolved photon downconversion Josephson junction inelastic spectrum energy threshold first two moments witness pairs
11 site:arxiv.org 'Inelastic decay from integrability' photon splitting cross section closed expression spectrum Toulouse point energy resolved
11 site:arxiv.org 'Inelastic decay from integrability' exact microwave spectral photon output operational full counting statistics threshold charge 2025
12 site:arxiv.org 'inelastic' 'inelastic spectrum' low outgoing frequencies photon elastic channel single photon microwave photon conserving energy equation sum rule softer photons number Josephson
12 site:arxiv.org 'photon' differential distribution single photon missing soft photons spectral witness higher moments counting outgoing energy bound energy conservation circuit QED inelastic scattering
~~~
