# 56V · Can two fluctuating coordinates supply a whole count record?

31 December 2026 UTC · [Source 2d441b8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2d441b813d9b929a2302d97304cf96ce7ff5f34f) · [Plan](../RESEARCH_PLAN.md)

## Question

Replace the deterministic writing of [56U](counttail-proof.md) by an independent random displacement on two orthogonal zero-edge profiles. The only informative record in this comparison is a centered isotropic Gaussian pair with variance $v\ge1$ per coordinate in whitened units. Blank has $v=1$. The source may vary $v$ with dimensionless input action $u$. Can a single intensity-blind reader deliver the entire Poisson distribution of mean $\lambda_0+\eta u$, with positive background, for *all* $u\ge0$? Seek an exact minimum variance function or bounds that separate necessary input work from arbitrary processing. Test uniqueness of the radial response, bounded recording cost and sensitivity to an ordinary linear variance law.

## Relevant work

* [Varró, Eqs. 24–26](https://arxiv.org/pdf/quant-ph/0610184#page=16) ([Physica Scripta](https://doi.org/10.1088/0031-8949/75/2/008)) already takes the integer part of an exponential wave energy to obtain a geometric variable. The paper discusses thermal radiation and introduces an energy unit. This step supplies no new quantization argument.
* The connection of a geometric permutation size with independent Poisson cycle numbers is classical. See the Shepp–Lloyd discussion [p. 9 of the 2020 ECP article](https://doi.org/10.1214/20-ECP352) via indexed excerpt. [Zhou and Carin, Theorem 1, Eq. 4](https://arxiv.org/pdf/1209.3442#page=4) ([IEEE TPAMI](https://doi.org/10.1109/TPAMI.2013.211)) and [Lemma A.1, Eq. 20 in their related paper](https://arxiv.org/pdf/1209.1119#page=11) give exactly the negative-binomial to Poisson conversion and Bernoulli algorithm. Earlier related work includes [Quenouille, 1949](https://www.jstor.org/stable/3001917) (bibliographic match). Treat the conversion as established.
* Use the [binary testing references](counttail-protocol.md) for the restriction from a single threshold. The comparison left here is whether a bound on required preparation for one threshold is sharp **simultaneously** for every output count and every strength in this particular wave model. Search included optical noise, stochastic experiments, permutations, count data and detector tomography. Access limited to public texts and search records. No claim of priority.

## Checks in advance

Take the 0.04 background and 0.8 efficiency in 56U and hold out other backgrounds. Compare the conventional Poisson law, an ordinary intensity-sensitive wave meter with shot noise, and a fixed reader taking only the Gaussian sample. Use a generating function and independent probability sums (absolute error below $10^{-8}$), direct simulation of the two quadratures, a second sampling method and a reader omitting the proposed conversion. Test zero background, signal absent, saturation, later thinning and high intensities. Distinguish mean from peak writing cost, units of recorded action from a count, and visible count predictions from a test of the underlying field.

## Queries

~~~text
1 Gaussian scale family simulates Poisson counts Markov kernel gamma process negative binomial Chinese restaurant tables Poisson distribution
2 Gamma Poisson cycle counts negative binomial identity Poisson distributed number tables Zhou Carin Chinese restaurant process logarithm Quenouille
3 random permutation cycles geometric distribution Poisson number of cycles exact length generating functions
4 Classical Gaussian optical thermal light photo-count distribution Bose Einstein geometric coherent Poisson counts intensity fluctuations
5 comparison of statistical experiments exact simulation Poisson distribution from Gaussian variance exponential Markov kernel Blackwell
6 quantum optics classical Gaussian fluctuations noise changing variance reproduce coherent state count histogram Poisson hidden variables detector threshold
7 site:arxiv.org Poisson logarithmic negative binomial CRT Poisson number of tables negative binomial gamma process cites Zhou Carin augmentation
8 Quenouille logarithmic distribution Poisson negative binomial paper 1949 doi Stirling numbers Antoniak 1974
9 site:arxiv.org thermal coherent light negative binomial Poisson gamma photon count distribution classical Gaussian field Mandel detector
10 Poisson process lengths of gamma subordinator jumps conditional on total gamma size largest jumps exponentially tilted gamma distribution Poisson Dirichlet counts
11 Gaussian noise transducer photon number resolving classical simulation geometric counts to Poisson counts with nonlinear postprocessing optical detection
12 Zhou Carin negative binomial process count mixture modeling doi 2015 Poisson theorem 1
13 site:arxiv.org Gaussian random field thermal radiation variance Mandel formula photocounts thermal light no coherent displacement exponential intensity distribution
14 site:arxiv.org CRT(r,p) Zhou Carin conditional tables distribution negative binomial regression gamma processes 2023 2025
15 exponential floor geometric number of cycles uniform random permutation Poisson distribution threshold detector exponential scale simulation optimal
16 gamma exponential variable quantization floor geometric distribution Bose Einstein Planck radiation integer part intensity Varró
17 optimal Markov garbling exponential random variable to Poisson number events Blackwell experiment Neyman Pearson all intensities scale family
18 site:arxiv.org fractional part blackbody radiation exponential geometric integer part Varró Bose thermal light
19 'Negative Binomial Process Count and Mixture Modeling' DOI 10.1109 TPAMI Zhou Carin volume 2015
20 site:arxiv.org "Zhou and Carin" "CRT" tables Poisson distributions negative binomial further applications counting Poisson 2016
21 cycles of permutation geometric size Poisson Feller coupling Shepp Lloyd book Theorem independent Poisson size
22 site:arxiv.org "Shepp and Lloyd" geometric length Poisson cycles uniform permutation random independent
23 site:arxiv.org Zhou Carin "Chinese restaurant table" Bayesian count process 2019 augmentation theorem
24 can Laplace transform of radial response determine unique detector thermal state probing tomography photon distribution
~~~
