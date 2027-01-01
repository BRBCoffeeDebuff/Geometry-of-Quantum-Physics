# 79H · How much motion can a nearly aligned source save while matching the full angular law?

1 January 2027 UTC · [Source 8f33b689](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8f33b689cb969f9b17ff6687dde078929d9a9bc9) · [Plan](../RESEARCH_PLAN.md)

## Question and prior work

Drop the fit of [79G](validfits.md). Assume the [lossless receiver](movetheanswer.md) with mean axial polarization $A=1-\eta$ near one. The hidden pre-choice wave may fluctuate. Require the entire conditional response $p(n)=(1+n_3)/2$. Minimize direct motion in units of the incident action, for an independent uniform analyzer. Seek sharp first and, if possible, second terms at small $\eta$, explicit finite brackets and a comparison using averaged readings only.

* [32F, A cost bound without inverting the transform](../Receivers/hemisphere-proof.md) uses one angular moment. That bound need not be attainable at the required full response. [Nguyen and Vu, Eq. 3 and Prop. 1](https://arxiv.org/pdf/1604.03815#page=2), [EPL 2016](https://doi.org/10.1209/0295-5075/115/10003), optimize distributions over a Bloch ball for a steering criterion involving conditional states. The receiver here needs only one scalar rate for each axis and prices motion.
* The associated support functions and optimal tail choices are familiar. See [Diaye et al., §1, discussion of lift zonoids](https://arxiv.org/pdf/1805.04757#page=2), 2018 preprint version, and [Bernard, Pesenti and Vanduffel, Corollary 3, Eq. 11](https://arxiv.org/pdf/2205.08850#page=15), [Mathematical Finance](https://doi.org/10.1111/mafi.12414). An integrated tail objective for a scalar projection with fixed mean and variance is bounded sharply by matching its quantile to the centered increasing weight. This is a one-direction result. See also [subsequent preprint version of 27 September 2026](https://arxiv.org/abs/2511.08662).
* [Perlman and Wellner, Prop. 2.1 and §3](https://arxiv.org/pdf/1101.0145#page=2), [Symmetry 2011](https://www.mdpi.com/2073-8994/3/3/574), use a circular distribution with uniform projections and discuss uniqueness and Abel inversion. Here the required projection is a different law with high density near its endpoints. Existence, compatibility of every angular constraint, and the vertical cost of that distribution have to be checked.
* Searches include measurement models, quantum steering, optimization of projections, radial laws and subsequent stability work. No equivalent optical tradeoff or matching two-term expansion located in accessible results. A failed search does not settle priority.

## Proposed tests before computation

Write $z=n_3$, $H(z)=\frac12\int_0^z\sqrt{1-y^2}\,dy$ and $V=\int_0^1 H^2$. The tentative leading saving is $\sqrt{V\eta}$. Try a pointwise threshold bound and an independent circular distribution whose one-dimensional projections have quantile $H(2u-1)$. Check positivity of the inverted radius law, simultaneous attainment, limiting uniqueness, and any second coefficient by compactness. A moment-only solution or a single ring of incoming tilts may be suboptimal. If the extremizer fails to exist, preserve the upper bound and the gap. Derive a finite-error test for measured rates without a pointwise continuum confidence band.

Compare a fully aligned classical incident field, a conventional pure single photon, the previous moment bound and the receiver. The initial field is an extra classical premise and the full unit in the final pad is imposed. No fit to count data. Numerically compare direct sampling and an independent one-dimensional integral for the transverse law, including tail latitudes. Use $10^{-7}$ for smooth integrated moments, .001 for fine spatial integration, and .006 for direct frequencies or ensemble motion with at least 150,000 draws per condition and seed 79008. Refine spatial resolution separately. Compare the scaled saving and second term without subtracting two noisy independent means. Include fixed tilt, a broken projection or threshold, held-out angles, and the case of zero defect. Distinguish a demonstrated feasible upper bound from a numerical minimum.

## Search log

~~~text
site:arxiv.org sharp tradeoff polarization visibility Malus law hidden variable model qubit measurement classical field mean imbalance conditional optimal transport constraints
site:arxiv.org bound intrinsic polarization subensembles hidden variable model Leggett Malus law partially polarized marginals local realism optimal qubit
site:arxiv.org minimize redistribution optical energy two ports single photon detector classical wave local measurement model hidden variable optimizing input Stokes vector polarization
site:arxiv.org minimum action transfer polarization wave receiver moving action cost optimum fixed preparation qubit Born law analyzer probability Malus Stokes threshold
site:arxiv.org angular qubit simulation classical protocol optimal cost hidden variable model known polarization mean analyzer random setting hemisphere average transfer optimization
site:arxiv.org vector measure projection random convex set lift zonoid prescribed quantiles optimize average top probability directional projections upper tail spherical distribution sliced Wasserstein
site:arxiv.org integrated quantile projection average all directions sphere maximizer distribution with mean spherical optimal Gini distance spherical cap centered zonoid
site:arxiv.org single qubit steering hidden states subnormalized Bloch sphere distribution critical radius optimal ensembles steering ellipsoids Nguyen geometric median
site:arxiv.org steering ellipsoid critical radius variational optimized measure spherical cap generalized Werner marginal lower bound local hidden state 2026
site:arxiv.org quantum steering local hidden state qubit distribution with fixed first moment Bloch hemisphere conditional expectation response prescribed probability convex roof
site:arxiv.org qubit classical hidden model fixed polarization optimal prediction average absolute value cos analyzer hidden state quenched average bounds sphere harmonic
site:arxiv.org steering hidden states average supporting function qubit projective measurement distribution bias optimal LHS model Werner 2026
site:arxiv.org sharp bound spectral risk measure quantile distortion maximum variance Cauchy Schwarz worst case distribution functions
site:arxiv.org sharp bounds distortion risk measure given mean variance weighted quantile covariance Cauchy Schwarz supremum quantile standardized distortion derivative
site:arxiv.org spherical distributions given marginal distribution two dimensional inversion circular copula Abel inversion prescribed marginals decreasing density condition one marginal rotational invariance
site:arxiv.org unique spherical distributions any given marginal distribution circular copula Khintchine transformation symmetric unimodal radial marginal inverse Abel
site:arxiv.org arcsine semicircle CDF score distribution one dimensional marginal circular distribution semicircular quantile transform radial
site:arxiv.org spherical lift zonoids maximal projection quantile spectral norm multidimensional given moments angular average Gini measure dependent stochastic order
site:arxiv.org constraint radial distribution maximum distortion risk projections variance quantile pairwise dependency multivariate optimal transport maximal spherical projections
site:arxiv.org lift zonoid trimmed regions expected shortfall spectral risk measures random vectors support function projection average mean width quantile set
site:arxiv.org maximal trimmed zonoid regions mean width given covariance random vectors fixed covariance projection quantile radial distribution 2026
site:arxiv.org Gini mean difference maximize random points average distance sphere radial distribution center positive equilibrium uniform disk Abel quantile
site:arxiv.org "circular" "copulas" Perlman Wellner projection uniform marginals rotational distributions arbitrary marginal 2026
site:arxiv.org optical polarization optimal coupling qubit hidden state simulation pure limit directional quantile distortion risk near perfectly aligned
"Robust Distortion Risk Measures" doi Bernard Pesenti Vanduffel distribution moments theorem 2024
"Squaring the Circle and Cubing the Sphere" Perlman Wellner doi 2011
site:arxiv.org second order asymptotics sharp maximum distortion risk large mean spherical constraint radial lift quantile cost stability Cauchy optimal transport
site:arxiv.org stability maximal quantile coupling directional projections sharp optimal transport spherical variance constraint subleading asymptotics
site:arxiv.org circular distributions conditional variance spherical symmetry Stein kernel elliptical law one dimension marginal density conditional second moment
site:arxiv.org asymptotics local hidden states random measurement nearly pure steering polarization critical radii high fidelity threshold 2026
~~~
