# 81F · Which four-setting proposals fail using the split fractions alone?

1 January 2027 UTC · [Source d71e6b23](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d71e6b2307076a823795ed46f2992e7fc5f97699) · [Plan](../RESEARCH_PLAN.md)

## Prior work and purpose

Try an inexpensive screen for the remaining [four-setting uncertainty](rimwords.md) before a global angular search. The smallest wiring cost is at most the uniform average over fixed wirings. Each realized demand is one of two complementary values. Can we maximize this average over arbitrary dependence, given only the individual split fractions? Does the maximizing table apply to the minimum? Quantify the excluded range and also the effect of changing a balanced split slightly at fixed azimuth.

* [INSEE, Handbook of Spatial Analysis, ch. 10, p. 266](https://www.insee.fr/en/statistiques/fichier/3635545/imet131-n-chapitre-10.pdf#page=12) describes the standard cumulative-probability systematic sampler using a uniform start. Append a dummy interval if needed to complete the last unit. [Chauvet, Bernoulli, §4, Algorithm 2](https://arxiv.org/pdf/1211.5442#page=9), [DOI](https://doi.org/10.3150/11-BEJ380), discusses a distinct systematic algorithm with successive subsamples. Do not claim a new sampler.
* [Order-statistic transport preprint, Theorem 2](https://arxiv.org/pdf/2611.39372), and the [81E screen](rimwords-protocol.md) address dependence and expected extrema. Here the quantity averaged is a geometrically weighted sum of order statistics. The common prefix property of the two complementary levels needs checking. Treat Jensen interpolation as standard.
* Additional searches on coupling, angular perturbations and sharp bounds for dependent order statistics found no identical design filter. Search limitations remain. Avoid priority claims.

## Proposed checks

Derive the sharp average bound for any number of settings. Check against independent linear optimization and genuine sphere points, including the five-setting example and the four-setting candidate. Use seed 81006, mean tolerance .004 on samples and $10^{-8}$ in optimization. Test the incorrect substitution of minimum for average, perturb two balanced inputs, and give a non-grid upper bound on how far the four-axis minimum could exceed one. No new physical test unless a sharper accessible prediction follows.

## Search log

~~~text
site:arxiv.org binary probability coupling random mask four variables geometry projected hemisphere angle perturbation exact pair probabilities qubit hidden variables expected ordered sums
site:arxiv.org randomized rounding hyperplanes robust perturbation orientation sign changes cosine angular spherical projection Lipschitz
site:arxiv.org inverse relation angle sign expectation hemispherical classical qubit Kochen Specker projection hidden variables joint binary correlation signature angular uncertainty
site:arxiv.org low dimensional moment problem sign matrix geometric realizability SDP SO(2) planar correlations cutoff pairwise measurement thresholds weighted maximum
site:arxiv.org sharp upper bound expected order statistics dependent variables finite marginals threshold coupling optimal linear combinations
site:arxiv.org certified branch bound first order angular relaxation probability mass polytope orthant perturbation simple Lipschitz integral inequality direction threshold
site:arxiv.org conditionally independent hemispheres quantum sequential qubit model deterministic eligibility hidden variable capacity sphere classical measure four directions azimuth
site:arxiv.org "arcsine law" sign correlation classical random projection shift Gaussian halfspaces angular constraints orthogonal signs
site:arxiv.org dependent rounding cumulative sums preservation prefix discrepancy exact floor ceiling systematic sampling ordered pivotal Deville systematic
site:arxiv.org dependent rounding "prefix" sums discrepancy floor ceiling Gandhi Knuth two-way rounding probabilistic cumulative
site:arxiv.org systematic sampling cumulative probabilities random start classical survey sampling ordered pivotal inclusion probabilities Deville fractional part sum indicators unbiased
site:arxiv.org dependent randomized rounding prefix discrepancy one permutation intervals floor ceiling cumulative sums random offset Bernoulli indicators
site:arxiv.org expected convex function sum dependent Bernoulli countermonotonicity minimizers floor sum joint mixability floor ceiling Bernoulli extremal negative dependence
site:arxiv.org convex order smallest sum Bernoulli marginal distributions negative dependence optimal transport joint mixability 2024 2025 2026
"Madow" systematic sampling probability proportional to size cumulative sums one uniform random number algorithm arxiv
site:arxiv.org "Madow's" sampling algorithm inclusion probabilities uniform algorithm sampling cache k subsets
site:arxiv.org "systematic sampling" "Madow" sum interval probabilities inclusion random start index i uniform cumulative sums unequal probabilities Algorithm 2026
~~~
