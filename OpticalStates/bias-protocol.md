# 44L · Least information in a classical record of a qubit direction

30 December 2026 UTC · [Source 3e4efa5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3e4efa5bd82412baa06b75c335971667163246e6) · [Plan](../RESEARCH_PLAN.md)

## Claim and limits of the search

[44K](region.md) used a cosine preparation of a rotating dial. [32F](../Receivers/hemisphere-proof.md) derives a particular hemispherical response from a separate energy cost. Here remove both the assumed response region and that mechanical cost. Ask for the infimum of $I(X;M)$ when $X$ is a uniform direction on a circle or two-sphere, $M$ is an arbitrary classical record made before the analyzer is chosen and it must reproduce $(1+x\cdot y)/2$ for every pair. Include all side information available for producing the answer. This is a constrained classical representation problem. It presumes the probability table.

* [Kochen and Specker as reviewed in 32F](../Receivers/hemisphere-protocol.md), [Montina, Eqs. (10)–(13)](https://arxiv.org/pdf/1206.2961#page=4), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.109.110501) and [later discussion, §II A 2](https://doi.org/10.1142/S0217732315300013) already give the hemisphere model and the spherical value $2-1/(2\ln 2)$ bits as an upper bound for the relevant simulation cost.
* [Montina, Pfaffhauser and Wolf, Eq. (15) and following](https://arxiv.org/pdf/1301.4441#page=4), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.111.160502), report numerical verification and extrapolate the planar value $1+\log_2(\pi/e)$. [Montina and Wolf, Fig. 2 and discussion on pp. 11–12](https://arxiv.org/pdf/1512.03257#page=11), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.93.042315), give a lower bound of about 1.238 bits for the general projective channel from finite settings. Compare [Theorems 1–2, Eq. (52), Lemma 1](https://arxiv.org/pdf/1402.6299#page=6), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.90.012309), already using dual optimization and a cap comparison. The [two-bit, one-shot question](https://doi.org/10.1103/PhysRevLett.130.120801) has different resources.
* The analytic tool is prior mathematics. See [Burchard and Hajaiej, Theorem 2, extended Riesz inequality](https://arxiv.org/pdf/math/0506336#page=4), J. Funct. Anal. 233 (2006), including spheres, and [Christ and Iliopoulou, Theorems 1.1 and 1.5](https://arxiv.org/pdf/1808.08368), preprint consulted for the circle. Apply only to bounded nonnegative decreasing kernels of distance, shifting by constants as necessary.
* Followed the communication, information, rearrangement, hidden variable and simulation literature through indexed later results. Several articles accessible as manuscripts or excerpts only. No priority inference. Both target numbers are already known. The specific proof to seek is a matching **lower** bound on uniform-input mutual information for all measurable single-system preparations and arbitrary randomized responses. Avoid inferring an operational communication rate without a separate argument.

## Fixed challenges

1. Require joint measurability, a standard Borel message and independent later measurement choice. Allow arbitrary stochastic response, hidden randomness and unbounded record dimension. Check singular conditional laws and exact matches at identical and antipodal settings. Try rearranging the posterior and a deterministic answer set, using increasing zonal polynomials and a relative entropy inequality. Identify any assumption that gives an artificial advantage to a hemisphere. Hold out the full sphere when testing the circle argument.
2. Verify finite polynomial bounds with independent azimuthal integration, spherical sampling and increasing order. Compare the exact known preparations with distorted shapes, nonuniform densities and a deliberate failure at the diagonal. Use an independent finite-message optimization or exhaustive response tables for small cyclic inputs. Target deterministic $10^{-8}$ on resolved low-degree identities. Separate the limit from numerical accuracy.
3. Explain what the bound says about bias versus communication and source action. Give a prospective finite diagnostic if available. A mutual information value involving an inaccessible record is not by itself a laboratory observable. No inference of physical memory in a photon, signalling or extra geometry.

## Queries

~~~text
1 site:arxiv.org optimal classical simulation qubit channel equatorial circle hidden variables minimum mutual information preparation Montina Kochen Specker lower bound qubit equatorial
2 site:arxiv.org entropy optimality Kochen Specker model simulating equatorial correlations one bit minimal classical communication hemisphere hidden variables Toner Bacon 2025 2026
3 site:arxiv.org minimal amount measurement independence violation singlet equatorial correlation one sided mutual information cosine hidden variable Pearle Hall
4 site:arxiv.org equatorial quantum channel exact communication simulation phase hidden cosine probability density optimality entropy 1 bit Kochen Specker Montina
5 site:arxiv.org spherical rearrangement convolution Riesz rearrangement circle sets probability kernel on circle Baernstein Bures optimal entropy nonnegative functions
6 site:arxiv.org classical simulation probability single qubit prepare measure information lower bound mutual information Montina optimal conjecture 2025 Kochen Specker proof
7 site:arxiv.org Riesz Sobolev rearrangement compact connected abelian groups Christ Iliopoulou superlevel convolution arcs equality
8 "equatorial" "Kochen-Specker" "1.2088" classical qubit simulation mutual information log 2π - 1 bits classical simulation qubit equator Montina
9 "1.2088" communication simulation exact qubit classical channel singlet equatorial classical measurement information simulation "bits"
10 site:arxiv.org Montina 1.28 optimal proof Kochen Specker qubit communication lower bound equiprobable mutual information sphere 2024 2025 2026
11 site:arxiv.org "communication" "equatorial" Montina "information" planar classical simulation exact asymptotic 1.21 qubit classical cost planar singlet equator quantum channel
12 site:arxiv.org one sided dependence 0.2088 bits Bell equatorial Hall optimal mutual information Kochen Specker
13 site:arxiv.org minimal communication cost noiseless quantum channel proof qubit Kochen Specker model optimal Riesz rearrangement 1.28
14 site:arxiv.org "Kochen-Specker model" "optimal" capacity qubit simulation classical communication cost Montina 1.28 sphere lower bound conjecture
15 "1.28 bits" "qubit" optimality communication complexity Montina classical simulation quantum channel rank-1 lower bound 2026
16 site:arxiv.org exact simulation quantum qubit channel shared randomness communication cost minimum average entropy lower bound one bit Renner Kochen Specker 2024 2025
17 site:arxiv.org "classical communication" "equiprobable" qubit simulation capacity lower bound communication complexity 1.27865 noiseless qubit shapes spherical symmetry
18 site:arxiv.org "qubit" classical simulation "complexity" Montina Wolf classical simulation lower bound 2026 channel rank-one orthogonal measurements conjecture asymptotic cost
19 site:arxiv.org "one-sided" "mutual information" measurement dependent models classical singlet simulation Bell lower bounds Kochen Specker qubit all measurements spherical caps 0.27865
20 "1.2088" qubit "Montina" communication classical proof lower bound classical simulation capacities PRL equation 15 equatorial 2013 Wolf 2014 2025
21 "asymptotic communication complexity" "qubit" Montina optimal Kochen Specker Montina Wolf lower bound entropy additive qubit 1.2786 quantum channels articles 2026
22 site:arxiv.org "Kochen-Specker" "communication" "optimal" qubit channel classical simulation all projective 1.2786 1.28 communication 2023 2024 2026
23 "1.2786" "qubit" asymptotic cost classical simulation optimal Montina sphere lower bound noiseless channels qubit mutual information Kochen Specker
24 site:arxiv.org "Communication Complexity of Channels in General Probabilistic Theories" "qubit" Montina simulation algorithm lower bound equation exact
25 site:arxiv.org communication cost Bell correlations 1.2088 simulation planar asymptotic exact lower bounds 0.2088 bits information mutual Montina Wolf equatorial
26 site:arxiv.org "optimality" "Kochen-Specker" "model" asymptotic qubit simulation lower bound entropic channel optimality Renner 2026
27 site:arxiv.org sphere isoperimetric inequality Montina Wolf communication complexity lower bound classical simulating quantum channels Riesz convolution Kochen Specker 1.2786
28 "1.238" "qubit" "1.28" asymptotic Montina simulation communication complexity 2025 2026 optimal qubit
29 "1.238 bits" communication asymptotic qubit simulation optimal Kochen Specker
30 "qubit" "asymptotic communication complexity" quantum processes "1.238" channel lower bound best known conjecture simulation 1.28 1.279 arxiv
31 site:arxiv.org qubit simulation classical communication "1.278" Kochen Specker qubit Montina lower bound projective probabilistic theories classical protocols mutual information classical simulation optimality qubit
32 site:arxiv.org Baernstein Taylor spherical rearrangement inequality monotone kernels functions sphere indicator spherical cap inequality convolution Theorem
33 site:arxiv.org "mutual information" "Kochen-Specker model" channel capacity 2026 classical model qubit hidden variable lower bound approximation
34 site:arxiv.org "Kochen-Specker model" optimal communication classical qubit Haar entropy simulation binary projective measurement hidden variable Markov hidden information 2025 2026
35 "Baernstein" "Taylor" sphere rearrangement theorem nondecreasing kernel monotone spherical rearrangements pdf surface measure Theorem 2
36 site:arxiv.org "Baernstein" "Taylor" "sphere" nondecreasing K dot product rearrangement inequality theorem O Neill spherical
37 site:arxiv.org Riesz spherical rearrangement Baernstein Taylor proof entropy on sphere polarizations "Theorem" integral f g convolution spherical monotone kernel
38 site:arxiv.org common randomness nonlocal capacity Montina optimal solutions asymptotic lower bound classical communication "1.28 bits" Kochen-Specker protocol 2026 lower bound
~~~
