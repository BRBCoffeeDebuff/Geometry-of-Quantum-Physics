# 70W · Can different directions hide different vacuum scales?

31 December 2026 UTC · [Source d0b9c434](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d0b9c4345d83a9b67c3cecbf7ec479661cf6652f) · [Plan](../RESEARCH_PLAN.md)

## Claim and screen

Keep [70V](twovacua.md) except for uniqueness. Test whether every ordered vacuum moment must be a pairing sum times a moment of just **one** nonnegative variable. Can clustering of just one squared probe force this variable to be constant? Seek a domain proof without assuming a direct integral of locally cyclic vacuum states.

[Buchholz, Longo and Rehren](https://doi.org/10.1007/s10701-022-00629-y), [Props. 2.1–2.2 and (11)–(12)](https://arxiv.org/pdf/2204.00225#page=5), obtain polynomial weights for causal scalar Lie products, then quotient by a choice of central values. [Driessler and Summers, Helv. Phys. Acta 59 (1986), 331–348](https://www.e-periodica.ch/cntmng?pid=hpa-001%3A1986%3A59%3A%3A1439#page=2), abstract and opening discussion pp. 331–332, address sufficient conditions for pure phase decomposition. Unbounded polynomial algebras make such decomposition delicate. We avoid asserting it. The [massless theorem and subsequent discussion](twovacua-protocol.md) motivate the pairing step.

Looked up earlier decomposition work and later citations, central commutators, reducible photon fields, scalar mixtures and stochastic field analogues. Full texts where accessible, partial indexing of older work. No priority inference. The specific question is whether the **mean** Maxwell contact constrains all central fluctuations using a finite-dimensional space of contact coefficients.

## Before proof and numerical check

Fix units $a=c=1$. Allow multiple invariant vectors. Try proving uniform domination of positive spectral tests by their vacuum values using compactness in the finite-dimensional contact space. Try breaking the conclusion with opposite anisotropies of two positive sectors averaging to the given law. Compare a single fluctuating scale with independent scales for two modes and conventional unmodulated Gaussian waves. The instruments measure real quadratures, so this part has a classical comparator with identical distributions.

Independent simulations of joint Gaussian pairs of correlation 0, .3 and held-out −.6 at two sample sizes. Check Wick fourth predictions from direct samples to five estimated standard errors. Check directional perturbation by least squares against local first-order contact including held-out directions, residual below $10^{-9}$ for common scale and above .01 for broken control. Seed 70023.

One planned test uses independent preparations of two orthogonal real modes, both of unit nominal variance. With squared scales .25 or 1.75 equiprobable, count both readings in [−.5,.5]. Compare independent scales with one shared draw. In 30,000 pairs reject independence from 7,620 coincidences, requiring both exact errors below .001 after a total .003 absolute event bias including losses. Calibrate both gains, residual covariance, common reference drift and misses with independent injections. This tests the prepared correlation of gains alone.

## Search log

~~~text
"Klein Gordon" "center" scalar fields common random scale nonunique vacuum free fields commutator decompositions central Maxwell
"central commutators" Maxwell field degenerate vacuum two point function local field Wightman free "mixture"
site:arxiv.org "cluster" convex mixtures quasifree scalar fields Gielerak convex Schwinger functionals Wightman truncated functions
site:arxiv.org scale mixture free field gaussian non ergodic Maxwell generalized free field fourth moment random amplitude
site:arxiv.org "causal Lie products" Maxwell central extension Klein Gordon polynomial citation Buchholz Rehren
"ground states" translationally invariant operators vacuum projection cluster property ergodic mean asymptotically abelian Haag Kastler decomposition
site:arxiv.org "non-unique vacuum" "Wightman" decomposition extremal invariant states cluster property positive spectral decomposition field
site:arxiv.org Maxwell field unique free field commutation relations arbitrary spectral measure helicity Poincare covariance Landau Peierls quantization
site:arxiv.org "scale mixtures" Euclidean quantum field theory white noise generalized random fields Gaussian Schwinger clustering
"massless" local "convex" "two-point" field identical vacuum Wightman central random Planck constant
"central" "Planck constant" quantum field theory central operator prequantization reducible representations random variable
site:arxiv.org "Wightman functions" "ergodic decomposition" cluster theorem GNS unbounded fields algebra
"Schwinger functionals" "Gielerak" convex generating functional combinations published
"Gielerak" "Non-Gaussian" quantum fields convex Schwinger mixtures 2018 "cluster"
"mixtures" "Wightman" "Gaussian" truncated sector limits QFT clustering scale mixtures of generalized free fields 2026
"vacuum" "central decomposition" Wightman literature Borchers algebra factor uniqueness of vacuum field
"decomposition" "Wightman" states symmetry breaking Borchers Araki degenerate vacuum direct integral
site:arxiv.org "mixture" field theory unique vacuum Wightman Källén-Lehmann representation non clustering generalized free Gaussian fourth
site:arxiv.org "Causal Lie products of free fields" subsequent citations universal electromagnetic field 2025
site:arxiv.org "reducible" "commutators" Maxwell quantization Czachor operator-valued commutator microcausality non canonical
"extremal decomposition of a Wightman state" 1986 HPA uniqueness vacuum representations polynomial Wightman field
"Decomposition" "Wightman" quantum fields extremal decomposition 1986 Yngvason degenerate ground state "polynomial algebra"
"Buchholz" "Longo" "causal Lie" "central elements" Klein Gordon Wightman non-Gaussian mixture 2025 massless
"vacuum degeneracy" one particle massless Maxwell commutator central functions equal time canonical order uniqueness positivity field strengths Haag
~~~
