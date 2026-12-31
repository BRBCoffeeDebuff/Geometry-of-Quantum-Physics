# 57L · Can every analyzer be tested by taking medians of shadows?

31 December 2026 UTC · [Source 931a8fe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/931a8fed7607ca2ddc684b8e066516906d284afe) · [Plan](../RESEARCH_PLAN.md)

## Question and screen

Find an exact criterion for **any finite number** of outcomes with the fixed cosine record of [57H](spherepair-proof.md). Determine the greatest uniform visibility at which every qubit measurement can be read. Test the trine as the candidate worst measurement. Treat numerical optimization as a search for counterexamples. A universal claim requires a proof.

* [Breiding et al., Adv. Math. 402 (2022), Theorem 2.26](https://arxiv.org/pdf/2109.14996) gives injectivity of the cosine transform on projective measures. [Aubrun & Lancien, Proposition 2.5](https://arxiv.org/pdf/1309.6003) gives the zonoid representation. These supply the even part of a response, with the odd part constrained by positivity and normalization. The support function of an integral of feasible functions is the basic convex tool. Here one can maximize directly.
* [Oszmaniec et al., Lemma 2 and supplement](https://arxiv.org/pdf/1609.06139) and [Guerini et al., Theorem 1](https://arxiv.org/pdf/1705.06343) characterize randomized projective measurements. [Pretty-good simulation of all quantum measurements by projective measurements, preprint Theorem 4](https://arxiv.org/pdf/2501.09339) analyzes projective simulation including ancillas. [57K](fourcorners.md) separates the present question from projective simulability. See the [comparison to Renner and Zhang & Chitambar](fourcorners-protocol.md) for related noisy universal simulations.
* [Coordinate-wise median, Theorem 1](https://arxiv.org/pdf/2007.00903) treats approximation by an actual planar facility location. Here the optimum in each **one-dimensional projection** is paid separately, then averaged. Searched related geometry, facility location, vector measures, steering, simulated measurement and noise thresholds. Unrelated results and limited citation coverage. No priority inference for the reduction or geometric inequality.

## Decision before computation

Compare the support function for all cosine readers with that of conventional positive effects at fixed weights and summed slopes zero. Identify any gap with the ratio between an average of projected median costs and the Euclidean geometric median cost. If possible reduce to at most four locations. Require exact agreement on the trine, the regular tetrahedron and a line. Include a degenerate zero weight, dominant weight and skew cases. Check the continuous average by a second integration method and direct random directions. Target $10^{-7}$ deterministic on resolved controls, six standard errors in random checks, seed 55712.

For exploration use piecewise linearity in weights and a polytope width or equivalent spherical integral to search for a ratio **below** $\sqrt3/2$ in three dimensions. Include coplanar and noncoplanar inputs. Refine independently before accepting a counterexample. A failed numerical search is inconclusive. Keep distinct any exact result for smaller classes, guaranteed universal lower bound, and unproved conjecture. No new laboratory observable is assumed beyond the analyzer rates.

## Queries

~~~text
1 expected deviation median random projections geometric median approximation ratio one dimensional projected Fermat Weber cost Euclidean L1 random spherical projection
2 site:arxiv.org weighted geometric median projected median radius approximation random projections star Steiner ratio mean width 1-median Euclidean sum absolute deviations average line projection
3 site:arxiv.org median random linear projection geometric median cost expected cost sliced Wasserstein geometric median min sum distance approximation 1-median Euclidean random one dimensional average
4 site:arxiv.org 'projection' 'median' mean width geometric median three dimensions sum largest projection zonoid permutahedron 1-summing projection constant hyperplane L1 Jung
5 site:arxiv.org projective simulation all qubit POVMs projective simulability optimal noise visibility threshold universal tetrahedral noisy classical measurements random measurement antipodal response
6 site:arxiv.org qubit 'Kochen-Specker' qubit noisy POVM general simulation trine hemisphere noisy measurement hidden-variable cosine density visibility 0.866
7 site:arxiv.org weighted Fermat Weber problem random projection onto lines weighted median expectation Euclidean intrinsic volume 0.866 distance median inequality
8 'geometric median' 'random projection' cost lower bound on mean 1 median Euclidean 'median' projection dimension reduction expected sum distances preservation Cauchy
9 "projection median" "geometric median" projected median cost Fermat Weber mean absolute deviation average projections inequality ratio
10 site:arxiv.org average projection 'geometric median' random direction k median Euclidean projection onto line cost preservation estimators low dimensional approximation 2025 2026
11 site:arxiv.org projected median approximation guarantee strategyproof facility location randomized coordinate median random rotation geometric median approximation ratio 2D 3D mechanism
12 site:arxiv.org universal projective simulation qubit POVMs depolarizing noise simulability octahedron 2026 'trine' all POVMs Toner Chitambar Renner
13 site:arxiv.org cosine transform 'range of vector measure' support function bounded measurable selection zonoid Aumann integral weighted median convex body
14 site:arxiv.org qubit hidden variable prepare and measure optimal common record noisy distribution cosine Kochen Specker 'generalized measurements' classical exact qubit simulation 2026
15 site:arxiv.org qubit 'all' measurement projective simulability depolarization critical visibility 0.8165 tetrahedron optimal universal bound Oszmaniec optimal conjecture proof
16 site:arxiv.org inverse cosine transform sphere injectivity range support projection body functions qubit POVM compatibility infinite measurements integral zonoid
17 site:arxiv.org 'median' 'projection' geometric median mean width random projection inequalities cost Euclidean geometric median one-dimensional averaging spherical directional median coordinate
18 site:arxiv.org 'Jung' unequal balls radii expansion factors pairwise intersecting Euclidean weighted dilation theorem R^n Dekster hyperconvex constant
19 site:arxiv.org 'joint measurability' 'geometric median' piecewise Fermat Torricelli qubit observable classical simulable hidden state model qubit all measurements visibility
~~~
