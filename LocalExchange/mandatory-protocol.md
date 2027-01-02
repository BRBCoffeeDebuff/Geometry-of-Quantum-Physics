# 80K · Does a universal one-arrow update have to forget the old arrow?

1 January 2027 UTC · [Source 0c5952d9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0c5952d9bf54484bd75bce162ad4bdae4b4009f2) · [Plan](../RESEARCH_PLAN.md)

## Prior screen

[80J](readturn.md) found a cheap coupling for one uniform initial arrow. Now require a single measurable stochastic update on the arrow alone for each first setting and realized sign, independent of preparation and future settings, and correct joint projective probabilities for **all pure inputs**. Can the kernel retain dependence on the previous arrow within an outcome? What angular cost then follows?

* [Ruebeck, Lillystone and Emerson, Quantum 4, 242 (2020), §4.1.1, Eq. (16)](https://arxiv.org/pdf/1812.08218#page=6), [journal DOI](https://doi.org/10.22331/q-2020-03-16-242), give the independent cosine redraw and comment explicitly on its loss of dependence on the earlier ontic state. See also [Ruebeck's thesis, §2.5 and the qubit model](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/57f8decf-20c0-4dce-a8a6-97c8fd61312b/content#page=38). This establishes sufficiency. We ask necessity under the same hemisphere response and a preparation-independent update on that sphere.
* [Montina and Wolf, arXiv:2307.03134, Theorem 1 and pp. 6–7](https://arxiv.org/pdf/2307.03134#page=6) derive information loss under other assumptions. Entropy decrease alone does not specify a transition law. [Tezzin, Amaral and Hance](https://doi.org/10.1103/65zd-1lys) address counterfactual conditioning. Here we allow stochastic state replacement.
* [32F](../Receivers/hemisphere-proof.md) and the [80J screen](readturn-protocol.md) cover the sign transform and the unique preparation for a pure target. For the other direction of the calculation, [Breiding, Bürgisser, Lerario and Mathis, Advances in Mathematics](https://doi.org/10.1016/j.aim.2022.108361), [Eq. (2.13) and Theorem 2.26(1)](https://arxiv.org/pdf/2109.14996#page=14), give injectivity of the cosine transform on projective measures. We use this established theorem, giving a short sphere check as well.
* Followed the known independent update through later measurement and ontology work, and searched Markov kernels, tomography, optics and integral geometry. No explicit necessity proof for these exact hypotheses was found in the reviewed sample. The conclusion could already be known as an application of these results. No priority claim.

## Pre-computation decisions

Compare the standard joint law $P(y,z\mid s,a,b)=(1+y\,s\cdot a)(1+yz\,a\cdot b)/4$ for a pure qubit to fixed sign responses of the old and new arrows. The kernel can use private randomness, but not a retained input label, preparation context, earlier outcome history beyond the stated arguments, or the future setting. Use unnormalized probabilities, including zero-probability branches. Identify which null sets are relevant. An old-arrow-dependent kernel passing every test within this class defeats the claim.

Check even-degree cosine multipliers by independent Legendre quadrature, through degree 20 including odd controls. Check conditional integrals with scrambled discrete directions and deliberately drop all but finitely many preparations. Test the independent redraw and the 80J height update on pure inputs, including an aligned state and a tilted second reading. Seed 80011, at least 180,000 arrow samples per ensemble, joint tolerance .006, mean movement tolerance .005 radian. Distinguish numerical conditioning, finite preparations and exact uniqueness. Include a test of the failed update at the held-out setting if its predicted effect survives. This is a statement about a model class, not direct evidence of physical erasure.

## Search log

~~~text
"Kochen-Specker model" "state update" independent previous ontic state necessary unique qubit Ruebeck Lillystone ontological reset conditional distribution sphere
"Kochen-Specker model" measurement update "independent" ontic state qubit unique transition kernel cosine post-measurement reset measurements
site:arxiv.org "Kochen-Specker" "ontic" "independent of the previous" update qubit rank 1 measurements all pure states ontological model state update unique
site:arxiv.org "Kochen-Specker model" "update rule" single qubit measurement sequential Markov hidden variable epistemic state transition kernel measurement retrodiction unique
site:arxiv.org "Kochen-Specker model" "measurement" "reset" qubit contextuality information erasure hidden model all inputs Montina Wolf rank one
site:arxiv.org uniqueness of the qubit Kochen Specker model sequential projective measurements reset always ontic state rank-one noncontextual measurement transitions 2026
site:arxiv.org "Kochen-Specker model" "transformation" post-measurement qubit kernel context independent redraw epistemic maps
site:arxiv.org ontological models pure states complete statistical experiment postselected hemisphere density rank-1 state update Markov kernel Kochen-Specker model
site:arxiv.org qubit Leggett-Garg single qubit ontic model hidden variables reset previous state memory time translation entropy measurement information erasure sequential 2025
site:arxiv.org "cosine transform" even measures sphere injectivity zonotope projection Cauchy cosine Funk Hecke kernel absolute value Rubin
site:arxiv.org "cosine transform" hemispherical "positive" odd measures section Lambertian transform injective inversion S^2 support hemisphere theorem
site:arxiv.org "Kochen Specker model" qubit disturbance minimum state transition rank one projection single qubit intermediate measurement hidden communication lower bound memory reset
site:arxiv.org "Kochen-Specker" "Lüders" state update compatible ontological models Montina 2026 contextuality qubit measurement Bayesian rule
site:arxiv.org "state update" "ontological models" qubit information conditional independence Markov kernel new result 2025 2026
site:arxiv.org "rank-1" "Kochen-Specker" "update" qubit information erasure transition matrix ontological model independent Lüders quantum theory no go
"independent of the previous ontic state" "Kochen" Specker state update qubit disturbance reset followups exact uniqueness
"Kochen-Specker model" "state update" qubit necessary rank one epistemic measurements past reset Leifer Montina Wolf theorem
site:arxiv.org sequential measurements reset memory Kochen Specker positive hemisphere convex geometry cosine transform hidden ontological state qubit classical simulation Markov random sphere
site:arxiv.org spherical cosine transform injective even measures function absolute dot product proof Legendre even all eigenvalues harmonic
site:arxiv.org Lambertian "clamped cosine" spherical harmonic coefficients even odd frequencies Basri Jacobs low frequency lighting 9
site:arxiv.org testing conditional independence protocol Markov kernel prepare and measure pure qubit states hemisphere sign single system transformation previous hidden arrow projective measurements
site:arxiv.org "quantum measurements" "information erasure" hidden classical computer qubit entropy memory results 2026
~~~
