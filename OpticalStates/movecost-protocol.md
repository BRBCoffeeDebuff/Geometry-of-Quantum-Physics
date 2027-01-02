# 57D · Can a distance from blank replace a list of hidden modes?

31 December 2026 UTC · [Source ef97d01](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ef97d014d356a5c24f5c978d7b3b9833d79e218b) · [Plan](../RESEARCH_PLAN.md)

## Question

Take one attenuator with known intensity transmission $t$, independent standard Gaussian noise at the unused port and arbitrary blank and pulse distributions at the input. Remove the hidden sign or phase, the number of modes in the bound and the common Gaussian input law. Assume a budget on the **minimum** mean squared change between input distributions in whitened coordinates. Can an arbitrary positive reader of the output reproduce both calibrated click rates? Test whether a bound remains sharp if the input blank is arbitrary, and say what happens without an independently justified budget.

## Overlap

* [Balle and Wang, Theorem 8](https://arxiv.org/pdf/1805.06530#page=5) ([ICML](https://proceedings.mlr.press/v80/balle18a.html)) gives the exact excess of one Gaussian test probability over a multiple of another for a bounded displacement. [Contraction of $E_\gamma$, Lemma 3, Definition 1 and Prop. 1](https://arxiv.org/pdf/2012.11035#page=8) treats the Gaussian contraction coefficient under an amplitude constraint. These are the inner comparison. There is no new Gaussian testing identity here.
* [Polyanskiy and Wu, Theorem 4 and Corollary 6, Eq. 58](https://arxiv.org/pdf/1405.3629#page=13) give cost-constrained total variation curves in arbitrary dimension. [Privacy amplification by mixing and diffusion, §4](https://arxiv.org/pdf/1905.12264#page=5) uses couplings for Rényi bounds. [Input constrained channels](https://arxiv.org/pdf/1512.06429#page=1) concerns mutual information and related tradeoffs. The remaining application is the unequal-weight event comparison at fixed quadratic **transport between preparations** with an unbounded displacement distribution. Check the concave envelope and its optical implication directly.
* Search included smoothing, communication, testing, optimal transport, mixture bounds and privacy. Preprint versions and public indexed excerpts used where journal access was unavailable. No claim of priority. [57C](oneattenuator-protocol.md) covers the optical setting and [56R](extralight-proof.md) supplies the noise and action calibration.

## Plan

Keep [57C](oneattenuator.md) as the first example, with the displaced-blank budget given by the squared norm of the mean shift. Check if that budget is an independent premise. Compare the ordinary optical probability and entropy-only bound, verify the scalar envelope with independent optimization and normal draws, and try adversarial rare shifts, large dimension and non-Gaussian blank. Use $10^{-7}$ deterministic tolerances where resolved and separate sampling error. Choose one finite future test and distinguish an exclusion under fixed budget from a universal limit on detectors.

## Queries

~~~text
1 sharp hockey stick divergence Gaussian convolution Wasserstein cost average squared distance Gaussian smoothing f divergence cost constraint optimal transport contraction distribution
2 site:arxiv.org Gaussian additive noise E_gamma hockey stick divergence Wasserstein W2 cost average input power contraction curves Polyanskiy Wu Asoodeh Diaz
3 Gaussian mechanism optimal hockey stick divergence expected squared sensitivity random Gaussian displacement f differential privacy random sensitivity bound average over distance
4 site:arxiv.org transport inequality Wasserstein smoothing hockey-stick divergence Gaussian convolution privacy amplification coupling quadratic transport expected square distance
5 site:arxiv.org Gaussian channel constrained total variation divergence contraction strong data processing non-linear cost gamma hockey stick curves optimal transport Asoodeh Calmon
6 site:arxiv.org advected gaussian mollifier wasserstein inequalities analytic gaussian mechanism normal mixture privacy expected norm of displacement E gamma bound
7 site:arxiv.org strong data processing contraction Eγ divergence additive Gaussian channel arbitrary moment costs nonlinear bounds hockey stick divergence Polyanskiy Wu Tutuncuoglu Diaz Dobrushin
8 site:arxiv.org hockey stick divergence Gaussian mixture average sensitivity expected square cost privacy coupling dominating pairs Wasserstein mechanism Abramovich
9 site:arxiv.org "hockey-stick" "Wasserstein" "Gaussian" E gamma divergence diffusion channel non linear data processing moment constraints privacy
10 site:arxiv.org convolved measures Gaussian noise tight contraction curve total variation f divergence E gamma optimal coupling cost input Euclidean distances
11 site:arxiv.org gaussian smoothed Kullback-Leibler divergence Wasserstein square inequality Gaussian convolution KL divergence heat semigroup coupling additive noise
12 site:arxiv.org finite signal energy detector receiver operating curve Gaussian average power constraint threshold detection Neyman Pearson analytic Gaussian divergence
13 site:arxiv.org Asoodeh Diaz contraction coefficient ergodic E_gamma divergence Gaussian kernel Fano iterations Theorem gamma hockey stick explicit
14 site:arxiv.org "Gaussian" "hockey-stick divergence" contraction coefficient energy constraints Diaz Asoodeh diffusion Wasserstein
15 site:arxiv.org privacy amplification by iteration E gamma strong data processing Gaussian noise hockey stick curves optimal joint convexity
16 site:arxiv.org curves for hockey stick divergences probability distributions energy constraint Wasserstein cost additive noise expected cost Gaussian blackwell testing
17 site:arxiv.org "Gaussian" tradeoff functions random differential privacy approximate Gaussian DP parameter mixtures concave bound squared sensitivity privacy loss
18 site:arxiv.org contraction of E gamma divergence cost Gaussian kernel Doeblin curves unbounded input variance hockey stick distortion
19 site:arxiv.org hockey stick Wasserstein joint coupling gaussian privacy expected square distance randomized sensitivity pair Gaussian mechanism sharp bound concave hull
20 site:arxiv.org Gaussian mechanism probability perfect privacy blanket expected squared displacement cost amplification convex dual likelihood ratio hockey stick
21 site:arxiv.org concentration of measure privacy coupling PLD hockey stick divergence transport cost gaussian smoothing sensitivity Mixture amplification average case squared l2
~~~
