# 42H · How many different chambers can expose an occupation?

29 December 2026 UTC · [Source 13004d1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/13004d12db5b0c19bfd8b851b5791679d50989a0) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and search

For a single fully addressed input channel with positive frequencies and passive splitting, what is the least number of distinct static exponential storage rows per trial needed to exclude every occupation of $n$ or more by an exact zero rate of $n$ stored? Each row can be repeated, with the same physical stop and complex rate for that repetition. Compare a common variable stop across the apparatus to independent variable stops. Scan over open sets on fresh copies, independently of the source. Challenge the result by trying to match **all** number records with and without an $n$ sector.

* [Del Valle et al., Eq. (1)](https://arxiv.org/pdf/1203.6016#page=4) give the $N$-sensor, frequency-filtered correlation relation, including degenerate sensors in the discussion following it. [Two-photon spectra](https://arxiv.org/abs/1211.5592) and [colored intensity correlations](https://arxiv.org/abs/1406.0964) develop this setting. Here each arm stores a mode once and the target is nonvanishing for every nonzero symmetric input, rather than reconstructing a particular emitter model.
* [42B](randtime-proof.md) supplies the exact pair test. [42G](fourtimes-proof.md) shows why detecting an occupation and reconstructing its density are different. The [classical Lagrange formula in de Boor, p. 60 of the article, PDF p. 15](https://arxiv.org/pdf/math/0502036#page=15) gives the coefficients used in simple-pole decomposition. [Louis, 1981](https://doi.org/10.1002/mma.1670030102) treats finite-direction projection null spaces. Use their mathematical ideas as prior work. The optical obstruction has to survive every continuous tuning and assignment to arms.
* [Michael et al., Eq. (8)](https://arxiv.org/pdf/1602.00008#page=4) use alternating binomial weights to match all lower moments of photon number. This cancellation is known. The task is to combine it with identical lower reduced states and a blind highest-order amplitude. The [earlier moment study](burst.md) concerned a different input class.
* Searched photon spectra, simultaneous filters, multiphoton tomography, limited projections, divided differences and photon-number moment codes. Used indexed references, open texts and related later papers. The Louis article was seen at abstract level. No priority claim.

## Frozen comparison

1. Test the proposed minimum of $n-1$ distinct rows with a common stop, and $\lceil n/2\rceil$ with independent stops, $n\ge2$. Use a Vandermonde factor times tangential derivatives on a compact positive-frequency seed to try to defeat every smaller bank. Check the full distribution, loss and coherent postprocessing. Explicitly separate a single input mode, an input channel with many frequency modes and inaccessible degrees of freedom.
2. First numerical case $n=3$. Use carrier 10 and half-band one. Start with the product of $(1-x^2)^8$ on the relative band. Use third powers of all three derivative differences and a single Vandermonde. Try first powers as the broken control. Check symmetry, normalization, one-row storage, two different rows at a common time, time and pitch refinement, independent integration and full probabilities. Use seed 4207 and absolute tolerance $10^{-7}$. Tests on higher sectors can use exact polynomial cancellation. Avoid interpreting any grid as a statistical sample.
3. Even and odd binomial lamps with the sector shapes obtained by tracing down the triple. Compare a balanced three-way splitter with no filtering, three equal filters, and two distinct filters in the three arms with one row used twice. All trigger records, efficiencies .70, .60, .65, independent dark probabilities .001, systematic allowance $10^{-5}$ on each dark-corrected triple score, each error at most .01. Primary decision is direct broadband. The filtered controls and tuning scan are exploratory. Report overlap of calibration intervals and keep failed designs.

## Queries

~~~text
1 frequency filtered higher order photon correlations n-photon spectra N Lorentzian sensors equal frequencies spectroscopy resolved coincident population identical filter quantum tomography
1 detecting higher order photon number occupation frequency time diagonal Lorentzian filters hidden multiphoton Fock states
2 three photon wave function temporal filtering equal time dark triphoton state diagonal n photon wavefunction orthogonal projected same exponential spectral correlation measurements
2 triphoton tomography temporal spectral wavefunction photon correlations three photon quantum state reconstruction multimode spectrometer
3 uniqueness multivariate generalized Stieltjes transform restricted diagonal on simplex symmetric polynomial repeated knots divided differences Dirichlet averages Carlson function
3 restricted Radon transform kernel finite directions vanishing X-rays compactly supported functions difference differential operator projections
4 photon subtraction higher order correlation functions determine photon number distribution inverse Bernoulli loss even odd binomial photon statistics factorial moments distinguishability
4 photon number distribution indistinguishable lower order reduced density matrices even-odd binomial code quantum optics
5 multisymmetric tensor polynomial tomography shared measurement settings grouped identical copies coherent powers distinguishability boson quantum tomography limited measurement settings multiphoton
6 finite direction Radon transform ghosts functions vanishing X rays proof derivatives finite number projections nonuniqueness theorem Louis
6 Vandermonde determinant antisymmetrization partial fractions interpolation divided difference formula higher poles identical factors
7 site:arxiv.org N photon correlations sensors del Valle Gonzalez Tuddela frequency and time filtered n-photon correlation functions 2012
7 site:arxiv.org binomial quantum codes equal moments photon number distribution even odd Michael et al
8 site:arxiv.org quantum tomography n photon boson reduced density matrices normal ordered moments photon number binomial inversion Stokes tomography fixed photon number sector
8 site:arxiv.org bosonic tomography superselection rule correlation functions distinguishability multiphoton polarization tomography order N
9 site:arxiv.org finite X-rays ghosts compact support projections Fourier directional derivative non uniqueness Radon transforms limited number projections
9 arxiv divided differences survey de Boor reciprocal product formula explicit sums determinant
10 "binomial" "moments" site:arxiv.org Michael silveri binomial bosonic codes equal moments distribution photon number
10 "factorial moments" photon distribution reconstruct click statistics order photon number Thomas Sperling arxiv multimode
11 Bosonic mode tomography minimum number ports measurement n-photon states identical photons projection separability linear optical passive inversion Banchi arxiv
11 time frequency filtered N-photon correlations tomography nonuniqueness identical measurements different arrival filters equal time joint density detection
~~~

## Follow-up before treating a partial set of independent stops

The two endpoint designs above motivated a resource question after the initial triple computation. With several groups of chambers, each group sharing one stop, determine the trade between the number of distinct rows and the number of different stop times. The further search again returned [del Valle et al., Eq. (1)](https://doi.org/10.1103/PhysRevLett.109.183601), which allows multiple sensor times but aims at calculating the correlation. Treat this extension as exploratory and require the proof to cover arbitrary groupings. No new experimental test or priority claim.

~~~text
12 minimum number independent times for detecting n photons time frequency correlation equal sensor time groups Lorentzian filters number distinct settings grouped count completeness
12 equal time distinct frequency sensors N photon filtered correlation projection kernel number distinct times independent detectors photon correlation vanishing
13 higher order coherence photon counting many time optical detection number independent arrival times frequencies multi-time correlation functions reconstruction photon tomography n body marginal
13 photon number tomography photon bunching correlations permutation grouped measurements N bodies bosonic states same channel filtered field
~~~
