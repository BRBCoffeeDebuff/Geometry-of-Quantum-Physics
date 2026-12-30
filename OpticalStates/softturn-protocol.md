# 45N · Can smooth independent local responses suppress all coincidences and misses?

30 December 2026 UTC · [Source eef5648](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eef5648b90d621feaa06ba4c00ffa95d987722a7) · [Plan](../RESEARCH_PLAN.md)

## Comparison and prior results

Use the [two-lamp setup](onecut-proof.md) with full transmission and $x=\sin^2\theta$, $0\le\theta\le\pi/2$. Replace the [answer strings](reversals-proof.md) by two conditional probabilities after specifying all common causes but before independent local noise. The physical constraint under test is an upper bound on mean **conditional** squared speed of their square-root probability vectors. Test how small the probability of seeing two equal detector bits can be, including both misses and doubles.

* [Ito and Dechant, Phys. Rev. X, Eqs. (1)–(2)](https://doi.org/10.1103/PhysRevX.10.021056) and [Nicholson et al., Nature Physics](https://doi.org/10.1038/s41567-020-0981-y) give the underlying speed and fluctuation inequality. Compare [extended convexity](https://doi.org/10.1103/PhysRevA.91.042104), [Nair, Eqs. (12)–(14)](https://doi.org/10.1103/PhysRevLett.121.230801), [44B](localangle-protocol.md), [44E](divider-proof.md) and [recent speed limits](https://arxiv.org/abs/2504.04790). Their use here concerns conditional, two-sided noisy responses in a common-cause model. The observable histogram measures less.
* For the equality construction, [Wang and Louis, Biometrika 90 (2003) pp. 765–775](https://doi.org/10.1093/biomet/90.4.765) introduced the bridge law. [These Eqs. (1)–(3)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3082943/) and [this later preprint, Eqs. (2)–(3) and Proposition 1](https://arxiv.org/pdf/2412.04744#page=3) give the exact logistic mixture and conditional variance fraction. Also [James, Annals of Applied Probability, Eq. (1.1)](https://doi.org/10.1214/09-AAP660) on the ratio of independent positive stable variables. Use those formulas as known. Ask whether they solve the simultaneous optical extremum and are forced by equality, rather than introducing a free fit.
* Endpoint-only transitions resemble [Mussardo et al., Eq. (2.1)](https://doi.org/10.1016/j.nuclphysb.2004.10.061) and the [38R winding price](fold-price.md). Prioritize the actual measured single-port curves and an interval test. [45K](quietshare-protocol.md) covers optical anticorrelation. Searches included detector models, information inequalities, finite intervals, random intercepts and later citations. Some medical statistics full pages challenged automated requests, so checked the indexed equations against the public preprint. No priority claim.

## Freeze before computing

1. Write $p,q$ for the conditional probabilities of left firing and right **not** firing. Assume a setting-independent mixing law and conditionally independent records. The two angles $\arcsin\sqrt p,\arcsin\sqrt q$ must be absolutely continuous with mean squared angular speeds averaged over the two sides bounded by $K$ at each setting. For exact complementary marginal rates, seek a sharp lower bound at every angle simultaneously, checking $K=1,2,4$ and nonintegers. Test equality, limiting thresholds, non-independent records, singular responses and reconstructibility of $K$ from an ordinary scan.
2. Numerically integrate densities independently and check via sampled thresholds and private coins. Compare different quadratures and derivative checks, especially near endpoints. Target $10^{-8}$ absolute for resolved integrals. Derive an interval diagnostic that uses measurements in place of differentiating an observed curve.
3. Primary instrument test for $K\le2$ uses endpoints $\pi/6,\pi/3$ and an independently uniform random angle between. Use efficiency .90, independent dark probability .0002, up to .01 same-mode two-photon fraction with the rest one. Allow .002 systematic error on each bounded probability or normalized mean used, family error .01 and miss below .01. Preserve all records, compare coherent light and the strongest surviving alternative. Specify what would give a physical upper bound on $K$.

## Queries

~~~text
1 site:arxiv.org classical Fisher information detector error transitions integrated probability variance Cramer Rao classical speed limit time binary events instantaneous information inequality stochastic speed limits Dechant
2 site:arxiv.org Fisher information local hidden variables detector responses single photon beam splitter anticorrelation fidelity continuity regularity no coincidences angular Fisher
3 site:arxiv.org smooth hidden variable models Fisher-Rao conditional probabilities photon detection exclusion local realism measurement simulation information geometry Kolmogorov
4 site:arxiv.org Fisher information integrated probability binary transition error functional speed limit integrated variance mismatch probability duration classical thermodynamic uncertainty speed limit Nishiyama
5 site:arxiv.org sine Gordon finite interval minimizing path prescribed length kink energy first integral finite size Dirichlet boundary elliptic function
6 site:arxiv.org integrated conditional variance independent Bernoulli detector anticorrelation Malus law Leggett inequality Fisher speed transition classical photodetection threshold coincidence
7 site:arxiv.org integrated Fisher information order parameter Modica Mortola phase transition elliptic integral fixed endpoint Dirichlet time geodesic optimal transport action
8 minimum integral uncertainty bias binary angular response Fisher information path length sharp lower bound integrated variance quantum speed limits observables Dirichlet sine-Gordon finite interval
9 site:arxiv.org Bayesian Fisher information posterior mmse conditional probability Bernoulli threshold logistic speed limits Fisher-Rao path thermodynamic speed limits 2026
10 site:arxiv.org Ito Dechant spin speed uncertainty integrated Fisher information time average variance Cramer Rao Nicholson observable speed limit arbitrary endpoint binary system PRX equation
11 site:arxiv.org sine Gordon strip Dirichlet finite size classical equation Jacobi amplitude elliptic energy Mussardo Riva Sotkov
12 site:arxiv.org transition probability variance integrated observable Fisher speed limit uncertainty equality logistic rate integrated dissipation geometry classical 2025 2026
13 site:arxiv.org Leggett models conditional subensemble hidden variable Malus law perfect anticorrelation contextuality Branciard binary local outcomes independent
14 site:arxiv.org quantum metrology Fisher convex mixtures classical mixture conditional measurement probabilities information bound unitary generator variance Braunstein Caves
15 site:arxiv.org optical semiclassical photodetection response function slope single photon anti-coincidence beam splitter classical wave detector threshold variable transmittance local detector anticorrelation
16 site:arxiv.org logistic random threshold intercept mixture slope derivative average Bernoulli variance Fisher Rasch model logistic mixture bridge marginal conditional inverse link
17 site:arxiv.org Fisher information threshold localization spike tuning heterogeneous population sigmoid response optimal curvature logistic response efficient coding
18 site:arxiv.org perfect coincidence single photon classical models fisher information measurement detector threshold hidden variables Leggett Malus suppression local Fisher speed limits bernoulli
19 site:arxiv.org Modica Mortola energy one dimensional optimal profile transition sine Gordon finite length Fisher metric double well density mobility optimal transition classical point process
20 site:arxiv.org Fisher geometry probabilistic classifier smoothing integrated uncertainty variation sigmoid minimisation Fisher information hiding variable signal posterior rotations phase parameter superresolution
21 site:arxiv.org arbitrary quantum measurement noise independent channel Fisher information tradeoff optimal sigmoid Josephson classical information geometry binary probability integrated variance
22 Wang Louis bridge distribution logistic marginal conditional exact coefficient phi logistic normal odds random effects density formula 2003 DOI equation
23 site:arxiv.org bridge distribution logistic Wang Louis conditional marginal logistic bridge random intercept variance intraclass correlation conditional variance phi distribution exact 2024 2025
24 site:arxiv.org bridge random effect distribution logit marginal Wang Louis Mellin ratio stable distribution Lamperti density logistic identity
25 site:arxiv.org random intercept logistic latent variable conditional Fisher information bridge variance response probability Fisher loss exact bound binary data processing
26 "bridge distribution" logistic marginal phi "intraclass correlation" binary outcomes Fisher information exact correlation formula 1 phi
27 "logistic" "bridge distribution" random logistic effects connection photons Bell stochastic Malus response anticorrelation optomechanical
28 "bridge density" Wang Louis phi cosh "marginal" mpmc function logistic distribution equation density 2003 equation 2
29 site:arxiv.org "bridge" "Wang and Louis" random intercept logistic regression density cosh phi spatial 2025
30 "A unifying framework" "Proposition 3.4" doi bridging marginalized random intercept effects distribution clinical trial statistics
31 site:arxiv.org Lamperti random variable density ratio stable variables Stieltjes transform James Lamperti type laws sin pi alpha Cauchy Stieltjes 1+z^alpha equation
32 site:arxiv.org logistic bridge distribution spatial marginal random effects Wang Louis closed form bridge characteristic function odds frailty 2024 2025 statistical modeling
33 site:arxiv.org Fisher convexity information Fisher correlation conditional probability detector quantum Cauchy integration random variable sensitivity measurement classical Fisher phase noise equations QFI convex bound
~~~
