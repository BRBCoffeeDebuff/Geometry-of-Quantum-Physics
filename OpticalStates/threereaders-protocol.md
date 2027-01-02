# 56J · Can a random optical basis certify a photon without calibrating a one-photon reader?

31 December 2026 UTC · [Source e9339da](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e9339dac1e6e115b63a2fc84190112443377cca8) · [Plan](../RESEARCH_PLAN.md)

## Claim and distinction from previous work

Use one occupied input mode with unknown number distribution, other inputs vacuum, a fresh isotropic three-mode passive mixer, three fixed independent copies of the same local binary response $f(j)\in[0,1]$ to $j$ photons and no other information. No efficiency curve, monotonicity or calibrated one-photon value. Detector randomness is independent given occupations. Let $C$ be the number reporting on each launch. Can a small average of $(C-1)^2$ certify a high **input** probability of one photon, uniformly over all higher occupations? Seek the sharp constant and simplest derivation. Include both the quiet counter case and arbitrary $f(0)$.

[55A](blindtriple-proof.md) already asks about source certification with a hidden selection of three sites among at least four and allows arbitrary local meters with shared memory. [55C](manymeters-proof.md) improves efficiency sensitivity with more sites. Count these as prior. Here trade the common memory and different meters for just three physical arms. Replace the fixed balanced split by a random basis. If the symmetric independent case already follows for a fixed balanced split, make the comparison explicit.

## Literature

* [Arkhipov and Kuperberg, Proposition 1 and Theorem 5](https://arxiv.org/pdf/1106.0849) give uniform occupation of symmetric states after unitary averaging and its interpretation via random classical probabilities. [Griffiths and Spanò](https://doi.org/10.3150/11-BEJ403) study Dirichlet and multinomial correlations. The uniform triangular lattice here is known.
* [Sperling et al., Eq. (2)](https://arxiv.org/pdf/1701.07640#page=2) ([PRL](https://doi.org/10.1103/PhysRevLett.118.163602)) use multinomial click statistics for detector-independent nonclassicality. [Sekatski et al., Eq. (15)](https://doi.org/10.22331/q-2022-12-13-875) benchmark single photons using characterized response. See also [55A's review](blindtriple-protocol.md). Distinguish nonclassicality from a bound on a specific occupation and trust in the optical transformation from trust in a detector.
* [Robertson and Zeilberger, p. 1](https://arxiv.org/pdf/math/9803149) optimize monochromatic Schur triples. This related coloring problem uses $x+y=z$ and two colors, with different costs. Here $i+j+k=n$ with all permutations and repeated occupations, a continuous response in the unit interval and a cost for deviation from a single positive bit. Searched neighboring set, occupancy, polynomial and optical problems. Public indexes and accessible texts, no priority claim.

## Tests fixed in advance

Compare standard fixed photon number, mixtures, coherent light, parity on two arms, a fixed equal triple, mismatched detectors and shared hidden labels. Check direct multinomial propagation with random complex amplitudes against exact occupation averaging, a distinct finite optimization over responses and a number-independent proof. Use $10^{-8}$ for resolved deterministic checks, separate quadrature and independent sampling, include at least one higher number not used for optimization. Include a sample budget, controls and decision for an input-source test. A number bound inside the quantum model leaves the origin of that number spectrum open.

## Queries

~~~text
1 Haar random interferometer Fock photon input uniform occupation multinomial output single photon certification arbitrary unknown detector click anti-correlation threshold three ports
2 site:arxiv.org Haar random linear optics uniform photon number distribution occupation bose sampling average output Fock states twirling symmetric subspace unitaries
3 site:arxiv.org single photon source verification random beam splitters arbitrary uncalibrated identical threshold detector response one click single optical mode witness single photon component model independent
4 site:arxiv.org detector independent single photon certification identical uncharacterized photon detectors multiplexing quantum nonclassical light threshold click correlations 2026
5 site:arxiv.org max 1 in 3 satisfiability additive triples x+y+z=n integers symmetric exact one coloring monochromatic solutions Schur triples minimum fraction
6 site:arxiv.org extremal probability one success exchangeable Bernoulli multinomial occupancy one rainbow Schur triples one color unique sum conditions interval
7 site:arxiv.org arithmetic combinatorics coloring fractions triples x+y+z=1 monochromatic minimum interval continuous group additive combinatorics
8 site:arxiv.org self testing single photon on off click unknown detector quantum source measurement independent anticorrelation three detectors calibration-free efficiency photon detection
9 site:arxiv.org uniform distribution over Fock states Haar random interferometer boson birthday paradox Arkhipov Kuperberg birthday average over Haar state maximally mixed
10 site:arxiv.org uniform random compositions symmetric tensor Dirichlet multinomial Hahn Krawtchouk multivariate urn exchangeable Griffiths Lancaster correlations
11 site:arxiv.org threshold graph continuous two colour sums x+y<n optimal threshold independent dominating clique split graph minimum weighted quadratic energy graphon
12 site:arxiv.org exact minimum monochromatic solutions x+y+z=n rainbow number sum equation integer intervals zero sum colors monochromatic triples minimum additive combinatorics
13 site:arxiv.org exact minimum monochromatic Schur triples 2 coloring Datskovsky calculus greedy construction 1/22 Robertson Zeilberger
14 site:arxiv.org quantum measurement device independent single photon sensor Bohmann 2026 multiplexing detector independent source witness Sperling click arbitrary input
~~~
