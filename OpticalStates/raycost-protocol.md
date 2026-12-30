# 43W · Which constraint keeps a ray map from collapsing?

30 December 2026 UTC · [Source 1d2ed0c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1d2ed0c5098cd8763ac61d589c3a85ef28ad934c) · [Plan](../RESEARCH_PLAN.md)

## Screen

For two input controls, specified up to common phase, measure the summed disk cost of the **rank-one output projector**, with the Hilbert–Schmidt metric. Average over the input sphere and Haar bases. Ask whether a least-cost pure qubit response must preserve all transition probabilities. Try zero mean Bloch vector as a testable balance condition, then replace balance by smooth bijectivity and unit degree. Compare the price of both assumptions. The observable uses two programmed outputs, with no comparison of vector phases. This changes the measurement of [43V](ballflow.md).

* Closest spectral argument found is [Guerra, Lamy and Zemas, (2.7)–(2.10) and Remark 1.4](https://arxiv.org/pdf/2305.19886#page=6), manuscript. They use centering by a Möbius transformation and a Poincaré gap for the ordinary spherical gradient. See their discussion of Topping and the earlier sphere results. Their [subsequent Theorem 1.3](https://arxiv.org/pdf/2401.06593#page=3) studies quantitative stability for a conformal energy with a volume constraint. [Rupflin, Theorem 1.1](https://arxiv.org/pdf/2305.17045#page=2), manuscript, studies the ordinary gradient at fixed degree. Changing input measure is a physical intervention in this problem. We need an absolute angular frequency, a different spectral gap and an explicit failure or proof with the **original** measure.
* [Brezis, Mironescu and Shafrir](https://doi.org/10.1051/cocv/2016037), published, discuss distances between homotopy classes in critical and higher Sobolev norms. [Recent work on fractional maps](https://arxiv.org/abs/2602.15715), preprint, addresses regularity. Neither justifies a degree bound for our lower order cost by itself. Reuse the trace calculation of [43V](ballflow-proof.md) with zero charge.
* The overlap measurement is established physics. See [Nguyen et al., p. 1](https://arxiv.org/pdf/2103.10219#page=1), public experimental manuscript, on measuring the trace product by a SWAP test. Wigner symmetry is the comparison after overlap preservation has been shown, and the Bloch sphere is already standard for qubits. No claim of priority. Public searches included indexed follow-ups. Full citation and journal coverage unavailable.

## Frozen comparison

1. Start with smooth preparations on the input Bloch sphere, pure outputs in the same dimension and uniform settings. Compute the cost spectrum, equality cases, a quantitative bound on departures and the effect of bias. Try a Möbius squeeze by real stereographic scaling as an adversarial smooth homeomorphism. Try an area-preserving longitude twist by $\beta z$ for a balanced nonlinear map. Compare ordinary gradient cost, fractional cost and fidelity. Identify any assumed part of the Born rule.
2. Compare independent sphere harmonics with actual phase scans. Resolve the identity, twists $\beta=\pi/2,\pi$, held-out 2.3, and scale factors 2, 4, held-out 7. Target agreement within $10^{-6}$ for these resolved cases. Refine angular and spatial grids separately. Include aliasing and constant-output controls. Extend scale logarithmically to check concentration and distinguish unresolved data from a proved limit.
3. Primary comparison uses two prepared settings of equal longitude at heights $1/2,-1/2$. Measure antisymmetric frequency for fresh independent pairs, comparing isometry against the $\pi$ twist. Use .01 size and miss, absolute total bias .1 of contrast. Set the rejection count from these values before any real experiment. Held-out scans are predictions, no optimization over pairs. Compare with the same classical Jones outputs and standard quantum preparations. This is a response-law test.

## Queries

~~~text
1 site:arxiv.org qubit pure states Bloch sphere nonlocal Dirichlet energy balanced map Wigner theorem preserving transition probabilities
2 site:arxiv.org balanced maps sphere barycenter spectral gap Poincare inequality quantitative rigidity sphere valued maps rotation
3 site:arxiv.org fractional Sobolev degree Möbius sphere maps bubbling energy degree Wigner harmonic
4 site:arxiv.org Hersch lemma conformal barycenter moment zero first eigenvalue sphere equality
5 quantitative stability for sphere maps rigidity harmonic Möbius L2 spectral gap balanced maps sphere
6 site:arxiv.org fractional sphere energy averaged absolute angular momentum axis random rotation quantum spin Bloch sphere coherent tomography
7 site:arxiv.org fractional Sobolev critical degree sphere maps sp n subcritical homotopy degree bubbles
8 Guerra Lamy Zemas Sharp quantitative stability Möbius sphere 2305.19886 DOI 2025
9 site:arxiv.org quantitative stability Poincare sphere maps sphere linear approximation O(n) Zemas 2025 sphere-valued
10 Bloch projectors Fubini Study distance Wigner maps CP1 spherical harmonic minimum fractional energy projective transformations coherent measurement
11 site:arxiv.org Hellinger overlaps measurement swap test mixed states Ekert measuring overlap Wigner
12 site:arxiv.org conformal volume balanced maps sphere to sphere eigenvalues Li Yau Hersch 2025
13 site:arxiv.org subsequent 2026 quantitative stability sphere fractional Sobolev harmonic maps Zemas
~~~
