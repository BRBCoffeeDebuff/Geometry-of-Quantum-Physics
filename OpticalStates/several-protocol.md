# 41E · Can several modes together guarantee exactly one?

29 December 2026 UTC · [Source 062a902](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/062a902a00a6c65e01c8627d67c10b52acf30536) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Allow a finite set of orthonormal smooth density annihilators as in [41D](resolved-proof.md). Sum the measured occupation numbers, ignore other modes and charge, allow unrestricted drive strength. Seek deterministic total one, including a mixed one-particle state in the accepted modes. Separately, as the number of channels grows, can controlled shifts and rotations make the error tend to zero? Test the smallest two independent directions before extrapolating.

* [Beenakker and Schomerus, PRL 93, 096801, Eq. (15) and the last page](https://arxiv.org/pdf/cond-mat/0405018#page=4) derive a superposition of binomial laws for radiation in a detection band at a biased contact. Following this line to [finite temperature, Eq. (1.1)](https://arxiv.org/pdf/1001.4389#page=1) and [Hassler and Otten, first page and second-order coherence analysis](https://arxiv.org/pdf/1509.00485) distinguishes sub-Poisson variance and suppression of pairs from deterministic total number. The input, coupling and observable differ from counting diagonal density oscillators themselves.
* [Dasenbrook and Flindt, PRB 92, 161412(R), pp. 1–3](https://acris.aalto.fi/ws/portalfiles/portal/26798731/PhysRevB.92.161412.pdf#page=2) discuss coherently split neutral pairs and their entanglement. Their witness does not settle the unconditional occupation of a subspace of currents. See also the [41D search](resolved-protocol.md) for the current algebra and Slater determinants. [41B](wavecount-proof.md) establishes a bound on many accepted modes at a particular minimum of the drive cost.
* Rank-one spaces are elementary cases of the bounded-rank matrix literature. See [de Seguins Pazzis, historical discussion on p. 2](https://arxiv.org/pdf/1004.0298#page=2) on Flanders and successors. We need the common factor property even for small subspaces and give a direct argument. A rank-one Hankel block is already treated in [41A §2](onepole-proof.md). For neighboring joint spectral methods compare [Cayley–Hamilton tuples, Theorem 3.7, preprint](https://arxiv.org/pdf/2603.27713#page=19) on commuting isometries of finite defect. Our analytic matrices need not be isometries. A scalar winding argument alone cannot handle a vector of functions of constant norm.
* Access includes public articles, preprints, snippets and abstracts. Searches covered multichannel radiation, the one-pair analogy, fermion bosonization, rank-one tensor spaces, analytic matrix families and holomorphic disks. No exhaustive citation index or priority claim. The observable and logical distinction between single and several modes are the focus.

## Fixed comparison

1. Test exact total number one. Look for a counterexample to inference from the marginal law. Use separated energy levels and a shared vacancy, then reverse the particle and vacancy. Keep a finite number of measured modes with unrestricted excitations elsewhere. Distinguish nonattainment at finite size and the supremum as size changes. Compare conventional quantum counting, a classical field with Poisson readout, and a prepared mixed single.
2. On a ring shift one input by $-1$ and the other $m-1$ by $+1$ in a group of $m$ channels. Balance total charge using separate channels. Rotate the special direction uniformly over the group, and accept all $m-1$ first-harmonic differences. Test $m=2,3,4$, then $5,6,8$ and held-out nonuniform complex rotations. Evaluate probabilities with explicit fermion occupations and check with one-body blocks or determinants. Verify the absence or presence of second moves. Include unequal splitting, a disconnected channel, the reversed shifts and two independent groups. Target errors below $10^{-10}$ in probabilities and covariance. Vary level depth and clock grid independently. State how many channels, energy and accepted modes the approximation uses.
3. Use $m=3$ against a guaranteed one-quantum preparation with the same normalized single-event mode distribution. Midpoint cut on unconditional singles, .02 independent absolute systematic allowance per model, independent repetitions, one-sided size and miss at most .01. Count all other variants as diagnostic. State losses that could imitate the result, and what cannot be inferred about fundamental physics.

## Queries

~~~text
1 site:arxiv.org fermionic current modes bosonic single total number measurement deterministic one photon multimode subspace Slater electron source orbital entanglement shot-noise current correlations
2 site:arxiv.org linear subspace decomposable tensors rank-one matrices common factor Segre variety maximal linear spaces
3 site:arxiv.org vector valued analytic maps holomorphic disk proper maps into ball boundary sphere Dirichlet energy area vector inner function Blaschke inequality multiplicity
4 site:arxiv.org holomorphic functions Hardy spaces vector inner functions matrix Hankel singular values Dirichlet energy holomorphic curve in ball normalized weighted evaluation
5 site:arxiv.org rank one tensor space sum of squares lifts repeated rank subspace images kernel bounded rank matrices Flanders theorem rank 1 common
6 site:arxiv.org equilibrium quantized injected electron antibunching multi mode microwave photons emitted electronic Slater Fock states mesoscopic single photon deterministic probability
7 fermion current excitations exact single photon output transported Fermi sea counting statistics bosonic modes deterministic number chiral edges
7 bosonic number in density modes fermions bosonization quantum optics deterministic photon electron quantum optics levitons
8 analytic matrix family commuting eigenvalues spectral projections Riesz Kato analytic perturbation theory finite eigenvalue splitting theorem
8 joint spectrum commuting matrix tuple multivariable eigenvalue perturbations analytic normal boundary
9 linear subspace rank one tensors common factor Segre variety lines rank one matrices classification
9 Hankel rank one operators exponential symbol Kronecker theorem finite rank
10 point contact single photons anti bunching cumulants photon counting statistics 2024 circuit QED microwave radiation fermionic quantum Hall edge emitted nonclassical photons bosonization
10 optical state of radiation levitons single photon chiral density wave number states
11 chiral bosonization fermion level one su(N) neutral Cartan currents weight spreading charge number fundamental representation single particle hole several channels boson
11 single fermion delocalization multiple channels electron shot noise photon probability 1-1/N bosonization density excitation antibunching
12 electron hole quantum optics photon emission multichannel quantum point contact multi channels emitted photons particle hole pairs neutral plasmon conversion leviton Fock state
12 single photon bosonization many channels single particle hole photon emitter current waveguide Fermi sea
13 Beenakker Schomerus photon counting shot noise multimode citations finite temperature general counting statistics multichannel photon antibunching quantum Hall 2025 2026
~~~
