# 55U · Which real port mixtures can recognize the same phase plane?

30 December 2026 UTC · [Source e8550d5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e8550d5113d09d349bb932d088853c3909e8aa91) · [Plan](../RESEARCH_PLAN.md)

## Question

Start from [55T](realcircles.md) with real inputs grouped into $m\ge2$ calibrated pairs. Assume the *same* real mixing coefficients apply to both entries of each pair. A proposed invisible change of phase traces a great circle of unit inputs. Check its output power in each real combination of pairs at three equally spaced positions. When do unchanging powers force a simultaneous rotation in all occupied pairs, with either overall orientation? Count independent settings if the norm is supplied. Try a new combination with complex weights that did not occur in calibration. Quantify stability. State exactly which portion of a phase convention the mixer already supplies.

## Nearest work

* [Balan, Casazza and Edidin, Theorem 2.8](https://www.sciencedirect.com/science/article/pii/S1063520305000667), published ACHA (2006), restated with a short proof in [Cahill et al., Theorem 2.1](https://arxiv.org/pdf/1305.6226#page=3), arXiv version, identify the complement property for real phase retrieval. [Bandeira et al., Theorem 18](https://arxiv.org/abs/1302.4618) ([ACHA](https://www.sciencedirect.com/science/article/pii/S1063520313000936)) treat quantitative stability. The partition proof and real phase retrieval criterion are prior work. Check precisely what is inherited with a known norm and two counterrotating parts.
* [Evans and Lai, Theorem 2.3](https://arxiv.org/pdf/1709.08836#page=5), arXiv version, characterize conjugate phase retrieval by real vectors. Reconstructing an arbitrary complex vector up to conjugation and phase is stronger than detecting a circle of constant powers. [Alexeev et al., Lemma 2](https://arxiv.org/pdf/1110.3548#page=5), arXiv version, recall the full spark Vandermonde construction.
* [Nuchi, Main Theorem](https://arxiv.org/pdf/1407.4549#page=2), arXiv version, characterizes Hopf fibrations by fiberwise homogeneity. We ask about finite readouts of individual planes without assuming a fibration. [Note 06](../IndependentSources/README.md) uses the commutant of all local ray projectors. [Note 23B](../StateGeometry/pairs.md) assumes complete pairwise density coordinates and reversible face actions. [Note 08](../PhaseReference/README.md) shows why independently isolated sites cannot identify the relative sign without additional resources.
* Screened isoclinic subspaces, frame stability, complements with a known norm, real pure-state tomography, realification, earlier sources and later work. Public text and indexed abstracts only. No priority claim.

## Predeclared checks

Test the normalized-mask threshold, two complete real bases and the failure of a poorly chosen basis pair. Include a four-path Hadamard mixer, disconnected supports, generic real masks, an ill-conditioned family and a held-out complex combination selected to reveal a missed sign. Use independent real branch evaluation, proof by mask partition and a separate rotational average. Target $10^{-8}$ on exact checks. Show how errors measured at calibrated settings bound unseen port modulation and how a small signal can be missed. The conventional calculation is field addition followed by power or a controlled quantum projection. Do not infer an absolute orientation from power or imply a microscopic click.

## Queries

~~~text
1 pairwise isoclinic two planes real space complex lines common complex structure equiangular isoclinic subspaces Hoggar Wong
2 site:arxiv.org characterization complex lines pairwise isoclinic planes real equi isoclinic phase retrieval complex structure realification
3 site:arxiv.org Hopf great circle fibrations isoclinic fibers distance equidistant characterization real Hilbert complex structure
4 site:arxiv.org real quantum mechanics pure state two dimensional planes equivalence classes transition probability reconstruction isoclinic
5 site:arxiv.org isoclinic subspaces complex structures two planes criterion isoclinic tight fusion frames realification cycle signs
6 site:arxiv.org complex projective space characterization probability transition reciprocal planes quantum reconstruction real space phase invariance
7 "pairwise isoclinic" "complex lines" 2-planes counterexamples common complex structure orientation real equi isoclinic planes determinant
8 "isoclinic" "Hopf fibration" equidistant fibers Wolf Wong parallel great circles Clifford translations orthogonal J
9 "complex lines" "isoclinic planes" sign matrix planes Coxeter Lemmens Seidel Grishukhin Et Taoui dim 2
10 "isoclinic" complex projective space "two-planes" isogonal planes polygon signs cycle product complex lines characterization
11 "isoclinic" "complex structure" 2-planes characterization oriented Hopf pairs families general real linear algebra
12 site:arxiv.org equi-isoclinic planes realification real equi isoclinic tight fusion frames determinants signature matrices
13 site:arxiv.org phase retrieval by projections complex lines realification planes Cahill Casazza Edidin norm retrieval
14 site:arxiv.org conjugate phase retrieval real frames complex vector complement property phase retrieval full spark minimum measurements Evans Lai
15 site:arxiv.org real phase retrieval stability strong complement property Lipschitz lower bounds frames Bandeira Cahill Mixon Nelson
16 site:arxiv.org complex phase retrieval conjugate real frames characterization rank two projections weak complement property full spark 2025
17 site:arxiv.org equi-isoclinic planes are complex lines iff orientations signed graph common lines Grassmannian arXiv 2026
18 "phase retrieval" "unit sphere" 2n-2 normalized real signals measurements weak complement property subspaces orthogonal
19 site:arxiv.org real phase retrieval normalized vectors norm known phase retrieval dimension 2n-2 determined up to sign
20 "phase retrieval" "norm is known" complement property normalized measurements orthogonal complements 2n-2 full spark
21 real pure state tomography real-valued 2d-2 observables normalized vectors phase retrieval projections on sphere orthogonal complement
22 site:arxiv.org phase retrieval orthogonal vectors complement property normalized real orthogonal projective design stability
23 "phase retrieval" "two orthonormal bases" real phase retrieval full spark 2n-1 normalized orthogonal matrix all minors nonzero
24 "phase retrieval" "complement property" 2N-1 real full spark Balan Casazza Edidin two bases stability
25 "phase retrieval" "Saving phase" Injectivity Stability DOI Bandeira
26 site:arxiv.org phase retrieval Parseval frames full spark real phase retrieval two orthonormal bases convolution Haar
27 site:arxiv.org full spark harmonic frames concatenated identity orthogonal matrices square minors complement property real totally nonsingular orthogonal matrices Cauchy
28 "On signal reconstruction without phase" theorem 2.8 Balan DOI phase retrieval
29 site:arxiv.org real solutions phase retrieval stability sparse phase sensing 2026 full spark complement property frame constants
~~~
