# 40P · The price in time of a narrow energy fraction

29 December 2026 UTC · [Source 74fc2a4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/74fc2a400f4354a66ee56565c4070a5e26b3763a) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Use the partial-output setting of [40O](fraction.md) with two distinguishable positive-frequency fields and no residual clock. Take an input wave and a second one compressed by a known factor. Does a single receiver preserving the scale action on the full amplitudes have to trade the probability of a specified energy share against timing coincidence more severely than two receivers allowed to retune? Test actual success probabilities from two randomly interleaved measurement settings. Compare probabilities per launch. No inference about signed physical energy from negative Fourier coefficients.

## Closest results

* [Landau and Pollak as reviewed in this paper](https://arxiv.org/pdf/cs/0512030#page=2) treat simultaneous time and bandwidth concentration. [Generalized Landau–Pollak relation, Corollary 4](https://arxiv.org/pdf/0707.4450#page=6) gives an upper bound on the sum for POVMs. [Recent confidence formulation, Theorem 2](https://arxiv.org/abs/2605.04484). [40K](persist-protocol.md) follows prolate concentration into more recent estimates. Take concentration operators and optimizing a sum by its largest eigenvalue as prior.
* [Direct characterization of ultrafast energy-time entangled photon pairs, Fig. 2 and supplemental Eqs. (10)–(11)](https://arxiv.org/pdf/1710.11541#page=3) measures frequency and time distributions. [Sum frequency measurement, introduction](https://arxiv.org/pdf/1912.11505#page=1) emphasizes compatibility of the frequency **sum** and arrival time **difference**. Here the spectral event is a *fraction* of the sum. [40O's screen](fraction-protocol.md) includes extended phase matching and positive frequency correlations.
* [32S](../Receivers/energygate-protocol.md) concerns a gate on a single clock with a mean-energy constraint. Here positive frequencies of a pair impose a finite support at each total. The extra comparison is changing that total while preserving the entire complex wave in the fraction coordinate. The usual bound for two unconstrained Fourier windows need not be sharp. Screened also spectral window methods, covariance, simultaneous optimization across bandwidths, and energy-time measurements with losses. Public preprints or manuscripts, selected abstracts, no exhaustive citation graph or priority inference.

## Before calculation

Take the standard positive-frequency Fourier arrival measurement with identically calibrated delays. Use angular frequencies and the same action conversion on both ports. Two incident total-frequency probabilities are uniform on $[0.999b,1.001b]$ for $b=2,14$, equally weighted. Set the time unit so a coincidence has $|t_y-t_x|\le1$. The share criterion is $0.35\le y/(x+y)\le0.45$. Measure either the share or the coincidence with equal probability. Compare the best common shape with separate best shapes for the two bands. The objective is the average pass probability across the four settings. Keep losses, no pair and ambiguous records as failures. The alternative can use one shape per band, with no change within a band. Challenge the full symmetry with a phase change at identical fractional intensities. Check how a reset of the time unit, detection jitter, losses, count conditioning and omission of positive-frequency support change the result.

Use direct Fourier integration of measured amplitudes and a separate sinc operator. Vary spectral and time discretizations independently. Seek certified score brackets within $10^{-5}$, with ordinary numerical agreement better than $10^{-8}$ at the reference settings. Hold out a band center of 6 and centered fraction 0.5. For one primary comparison use an absolute bias budget 0.002 per score. If the guaranteed gap exceeds twice the budget, take a threshold halfway between the certified bounds and choose the smallest equal sample per setting giving size and miss at most 0.01 by Hoeffding. If not, report the required precision. Variants are diagnostic only.

## Queries

~~~text
1 site:arxiv.org time frequency entangled photons relative arrival time frequency difference joint spectral intensity Fourier conjugate relative frequency uncertainty biphoton positively correlated photons arrival time difference
1 site:arxiv.org ultrafast joint frequency time measurement photons entropic uncertainty relations relative time difference frequency sum conjugate time frequency observables
2 site:arxiv.org joint measurements of frequency difference and arrival time difference uncertainty concentration Landau Pollak time frequency entangled photons positive frequency bandwidth prolate spheroidal
2 site:arxiv.org Landau Pollak concentration time frequency uncertainty principle positive energies Hilbert space optical time frequency windows direct integrals
3 site:arxiv.org time frequency positive energy POVM entropic uncertainty relation time energy photons prolate spheroidal overlap bin loss semi bounded Hamiltonian entangled photon pair
3 site:arxiv.org prolate spheroidal function uncertainty relation spectral temporal photon single photon time arrival filtering simultaneous concentration rectangular time bandwidth Landau
4 site:arxiv.org joint temporal intensity joint spectral amplitude entangled photons relative time difference Fourier transform positive correlation time frequency splitting coincident Giovannetti biphoton width
4 site:arxiv.org frequency correlated down conversion Hong Ou Mandel delay difference width positively correlated monitoring arrival times chirp energy difference time difference
5 site:arxiv.org uncertainty principle sharp Landau Pollak bound sum probabilities projections prolate spheroidal wave functions finite bandwidth simultaneous concentration time frequency
5 site:arxiv.org optimization time band limiting operator fixed frequency support finite interval localization constrained concentration non-asymptotic eigenvalues Slepian band spectrum
6 site:arxiv.org two photon Hilbert space total frequency relative time measured difference conjugate frequency difference wave function time positive frequencies Franson sum joint arrival ultrafast
6 site:arxiv.org relative time observable photon pair energy fraction relative energy time covariant joint detector arrival difference spectral measure
7 site:arxiv.org maximum probability arrival time distribution time frequency concentration bandlimited prolate spheroidal operators arbitrary positive operator measure majorization Slepian
7 site:arxiv.org frequency and time bin entropic uncertainty relation photons prolate spheroidal smooth conditional entropy overlap quantum key distribution arrival time finite bandwidth
8 site:arxiv.org nonlocal temporal correlations joint spectral temporal intensities measurement frequency resolved detector timing resolution losses energy time photons direct measurement frequency joint spectrum 2025
8 site:arxiv.org measurement of temporal correlations of energy-time entangled pairs quantum frequency comb positive frequency correlation time sum frequency difference
9 site:arxiv.org uncertainty relations finite band position momentum concentration sum projections eigenvalues maximal sum probabilities bandlimited wavefunction approximate Landau Pollak generalized prolate
9 site:arxiv.org simultaneous energy concentration time multiple bandwidths Slepian functions optimum multiple intervals common waveform frequency scale dilation averaged kernel
10 site:arxiv.org positively correlated photon pairs time synchronization arrival sum frequency difference measurement prolate uncertainty concentration frequency entangled photons scale invariant state spectroscopy Franson EPR conjugate variables
10 site:arxiv.org affine covariant frequency ratios scale photon relative time difference dilation time bandwidth joint quantum measurement prolate temporal entanglement
11 site:arxiv.org rigorous bounds validated eigenvalues sinc kernel integral operator polynomial Legendre approximation prolate spheroidal functions Taylor certified computation Sylvester
11 site:arxiv.org generalized uncertainty relations shape of probability region two positive measurements maximum sum eigenvalues numerical range Landau Pollak POVM
~~~
