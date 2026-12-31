# 45Z · Can every filtered preparation still be a light history?

30 December 2026 UTC · [Source 3ddee0f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3ddee0ff614b0d28a1794da473654fbb090b9747) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[36H](clock-proof.md) gives a Gaussian match between two wave histories under mixer and clock postulates. [45Y](twodimmers-proof.md) supplies a family of returns after reciprocal filtering. Ask if the *same* match can hold on every surviving preparation. First test three pairwise returns for a balanced preparation and attenuation of either branch. Allow any dimensions and check a common random mixture of triples. Keep the question separate from an arbitrary classical measurement on light.

* [Marwah and Lütkenhaus, Phys. Rev. A 99, 012346](https://doi.org/10.1103/PhysRevA.99.012346), [Theorem 1 Eq. (19) and Corollary 2](https://arxiv.org/pdf/1809.05187#page=5) characterize multimode coherent Gram matrices via logarithms with phase branches. Their Theorem 2 treats closure. In particular the absolute overlap depends on Euclidean distances. A triangle check of three magnitudes is elementary prior geometry. [Ikeda et al., Theorem 1](https://doi.org/10.1016/j.jmaa.2022.126048) treat bounded composition operators on analytic reproducing kernel spaces. No global affine-map assumption or bounded composition theorem will be needed here.
* [Galvão and Brod, Phys. Rev. A 101, 062110](https://doi.org/10.1103/PhysRevA.101.062110), [§A Eqs. (2)–(4)](https://arxiv.org/pdf/1902.11039#page=2) give the tight pure-state interval of a third overlap. The lower endpoint at equal near matches is directly relevant. [Giordani et al., Phys. Rev. Research 3, 023031](https://doi.org/10.1103/PhysRevResearch.3.023031), [Eq. (1), Fig. 3 and Table I](https://arxiv.org/pdf/2104.09235#page=6) implement three photonic overlap measurements against a common diagonal basis. The expression with two positive terms and one negative is established. Their classical set differs from mixtures of coherent histories. Compare their printed values descriptively. These data were already visible in the search. No prospective inference on them.
* Related graph inequalities and experimental refinements include [Wagner et al.](https://doi.org/10.1103/PhysRevA.109.032220), [the photonic processor, Fig. 4 and supplementary Fig. S6](https://doi.org/10.1126/sciadv.adj4249) and [interferometric visibility, three detector states](https://doi.org/10.1098/rspa.2026.0596). [Park et al., PRL, supplement §B Eqs. (28)–(35)](https://arxiv.org/pdf/1505.01470#page=8) ([DOI](https://doi.org/10.1103/PhysRevLett.114.190402)) optimize three signed Wigner samples at a right triangle, a different geometry. [Mičuda et al.](https://doi.org/10.1103/PhysRevLett.109.180503) use number-dependent attenuation with probabilistic compensation on restricted states. An unrestricted coherent beam with that filter need not have the inverse and binary transmission law of 45Y.
* Search included overlap witnesses, candidate constants, related distance inequalities, applications and subsequent citations. Access to preprints, abstracts and indexed fragments. The precise scalar bound below may be known elsewhere. No priority claim.

## Prospective calculation

Call the two returns to the original $A,B$ and the cross return $C$. Test whether one metric with match $\exp(-d^2)$ can fit all three. Check the candidate sharp inequality $A+B-(27/16)C\le1$ under arbitrary common mixing of triples, and compare the unweighted version. Determine the largest quantum value and the corresponding dimmer setting. Avoid a separate decision for every setting. Test unequal input, zero attenuation, the uniform limit, phase errors, a power-only comparator and changes in the distribution of labels across pairs.

Verify by numerical global optimization and by explicit amplitudes, an independent matrix calculation and a coherent occupation-number expansion, tolerance $10^{-9}$ for resolved cases. Use held-out transmissions and report truncation separately. Include a one-decision experiment retaining all trials and requiring independent validation of what is meant by a return. State why the same comparison cannot on its own exclude classical wave processing or test gravitational holography.

## Queries

~~~text
1 Gaussian reproducing kernel Hilbert space self adjoint weighted composition operator bounded invertible real Gaussian kernel affine map Hermitian
2 site:arxiv.org selfadjoint weighted composition operators Fock space bounded invertible kernels affine Hermitian Gaussian
3 site:arxiv.org composition operators Gaussian RKHS bounded affine real space reproducing kernel kernels Ikeda
4 site:arxiv.org quantum operations preserving all pure coherent states necessarily Gaussian affine linear transformation Kraus coherent states
5 site:arxiv.org quantum nonclassicality classical coherent preserving operations reversible filters noiseless attenuation beam splitter coherent states probabilistic
6 site:arxiv.org quantum transformations sets coherent states probabilities reversible mapping coherent states unitary linear optics log inner products
7 site:arxiv.org 'invertible' 'weighted composition operators' Fock spaces adjoint Gaussian weights
8 site:arxiv.org quantum filter maps coherent states into coherent states linear optics analytic attenuation beam splitter nonclassical filtering truncation quantum scissors invertible
9 site:arxiv.org Gram matrices coherent states Hadamard logarithm euclidean distances Lovitz three pure qubit states coherent states closure approximable
10 site:arxiv.org pure states coherent states triangle inequality negative log fidelity quantum Bhattacharyya angle triangular distance Bures metric
11 site:arxiv.org distance sqrt minus log fidelity triangle inequality quantum states negative log cosine metrics qubits geodesic
12 site:arxiv.org coherent state Gram matrices Hadamard powers logarithm three states criterion embedding optical coherent state constellations
13 site:arxiv.org quantum optics coherent states Gram logarithm three coherent states triangle inequality distance dimension compression Lovitz applications
14 site:arxiv.org quantum noiseless attenuation filter single photon qubit path nonclassical output cat no-go optical coherent states Wigner number vacuum attenuation projector
15 site:arxiv.org optimal triple bound overlapping dissimilarity quantum geometry triangle inequality coherence overlap coherent states qubits exclusion
16 site:arxiv.org transition probabilities repeated filter qubit pure state Lüders optical dimension witness coherent states triangle inequality three overlaps
17 "1.19055" "coherent" overlap Gaussian coherent states inequality classical 3 points quantum
18 "1.19055" phase space quantum nonclassicality Leggett Garg Gaussian temporal correlation
19 Gaussian function witness three points quantum nonclassicality phase space coherence triangle 2 exp(-x^2) exp(-4x^2) 1.19055
20 site:arxiv.org coherent states inequality overlaps 1.19055 Wigner triangle coherent state nonclassicality 3 states Galvao Brod
21 site:arxiv.org overlap witness coherence three states R photonic indistinguishability 1.25 qubits experimental tests Galvao 2025
22 site:arxiv.org gram matrices coherent states Marwah Lutkenhaus quantum fingerprinting overlaps constraint positive mixture linear witness coherent states nonclassicality
23 site:arxiv.org three coherent states overlap nonclassicality distance Gram matrix coherent state overlap dimension inequalities Wigner Gaussian kernel fingerprinting 2025
24 site:arxiv.org Gaussian violation Leggett-Garg correlation Gaussian decay 3/2^(4/3) dephasing 1.19
25 site:arxiv.org three point test nonclassicality gaussian sum two positive one negative coherent states Wigner 2^(-1/3) coherent states three point
26 "27/16" "coherent states" overlap triangle inequality coherent states Gaussian kernel
27 "27/16" Gaussian kernel triangle inequality 1-exp(-x^2) bound Gaussian distance quasi metric overlap 16/27
28 site:arxiv.org "16/27" kernel overlap Gaussian triangle inequality exp nonclassicality coherence witness optical states
29 Gaussian kernel triangle inequality relaxed triangle inequality coherent state fidelity Schoenberg exp negative squared distance metric preservation
30 site:arxiv.org 2025 Galvao overlap inequalities coherence qubits witnesses bounds three states weighted classical three vertex graph
31 experimental test witnesses of coherence overlaps three states quantum bounds measured 1.25 interferometry coherence 2025 2026 photon overlaps 3 qubits maximum
32 site:arxiv.org experiment coherence witness h3 overlap inequalities three states maximum interferometry coherence h_3 optical experiment Galvao 2025
33 site:arxiv.org experimental basis independent coherence overlap inequalities h3 photonic relational coherence witness 2026 qubits experiment
34 site:arxiv.org experimental three quantum states pairwise overlaps coherence witness Bargmann invariant three polarization photons triple states optical 2024 2025
35 site:arxiv.org 2209.02670 overlaps cycle graph coherence witness maximum 5/4
~~~
