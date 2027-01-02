# 80D · How far must a closed memory move to make two answers independent?

1 January 2027 UTC · [Source 3976b731](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3976b7319b991e8bf9c3b77f23d8d3c8c6d11101) · [Plan](../RESEARCH_PLAN.md)

## Claim and screen

Take the [80C memory](fixedmenu.md) with uniform initial and final area and the same polar axis. The first A selects a north cap of area fraction q, the next A one of area fraction p. For a given joint rate r, bound the greatest angular displacement on the unit sphere and the resulting time at independently limited speed. Seek sharpness only over endpoint couplings. Separate continuity and incompressibility at intervening times.

* [Nelsen and coauthors, J. Multivariate Analysis 90 (2004), 348–358](https://www.sciencedirect.com/science/article/pii/S0047259X0300157X) and [Tankov, J. Applied Probability (2011), Theorem 1 and Eqs. (4)–(5) in the preprint](https://arxiv.org/pdf/1004.4153#page=3) give pointwise bounds on a bivariate distribution with uniform margins and known values. In the one-point case the upper envelope is an attainable copula, equivalently an exchange of neighboring intervals. Treat that construction as prior. Our claim specializes it to worst angular motion and the joint reading at a finite delay. No general new coupling theorem is claimed.
* [Anandan and Aharonov, PRL 65 (1990), 1697](https://doi.org/10.1103/PhysRevLett.65.1697), projective path length and energy uncertainty, gives the state speed convention. [Okuyama and Ohzeki, PRL 120 (2018), 070402](https://doi.org/10.1103/PhysRevLett.120.070402), [Eqs. (15) and (18)](https://arxiv.org/pdf/1710.03498#page=3), use Liouville-space overlap for classical densities. A uniform density can stay unchanged here while individual labels move.
* [Gebhard, Nonlinearity](https://doi.org/10.1088/1361-6544/adffd9), [Theorems 1.3 and 1.5](https://arxiv.org/pdf/2409.16886#page=3), treats perfect mixing under an energy constraint for one-coordinate initial profiles. We prescribe a cap event and a trajectory speed bound. Intervening density is a separate issue. Follow-up search included infinity transport, classical speed limits and copula restrictions. Older journal texts were partly accessible only by abstracts or later citations. No exact detector comparison located, with no priority inference.

## Test plan before numerical work

Use two independently prepared excitations in live lossless gates, binary mixing and both output records. Usual quantum and fresh classical rank models give AA rate qp. Compare a continuous private memory transported during the entire interval between readings including the first readout response. Require a common axis, no outside randomness or instantaneous kick, a certified upper speed integral L and uniform endpoint distributions. For the weaker mathematical bound even randomized couplings within that displacement are allowed.

Use balanced settings with L=.25 radian for a one-sided design. Include 1,500 independent pairs. Count every pair and allow total absolute AA bias .01 including missed records. Reject the calibrated memory below .313 observed AA if its proved floor gives risk below .01. No scanning or retrospective choice. Require independent calibration of initial state, speed, axis, gates and detectors. Record when that is unrealistic.

Check the minimum AA probability by minimum cost bipartite assignment with forbidden large motions on polar quantiles and a smaller full sphere grid. Compare with passive rotations and an unrestricted area rearrangement. Test zero travel, no restriction, equal and unequal settings, complements and exchange of the two gates, with held-out .15/.65 and .7/.35. Use 100, 200, 400 polar bins or finer and require absolute error within three bin masses for aligned splits. Check a case in which the displacement premise fails. Seed 80004, at least 150,000 independent simulated points per sampled case, joint tolerance .006. Grid results count as quadrature. A certified smaller motion achieving the desired rate would break the bound.

## Search log

~~~text
site:arxiv.org quantum speed limit for classical spins sphere phase space probability distributions Wasserstein speed limits deterministic observable overlap populations detector memory Liouville
site:arxiv.org sharp bounds bivariate distribution copula support diagonal strip restricted distance uniform marginals one point shuffle min transport maximal displacement
site:arxiv.org sharp lower bound copulas given point constraints L infinity Wasserstein bounded transport displacement one dimensional independence quantile uniform marginals events overlap
site:arxiv.org Frechet bounds bivariate distributions constraint support |X-Y| at most epsilon bounded differences optimal transportation fixed marginals overlap rectangle
site:arxiv.org "optimal transport" "L infinity" one dimensional increasing rearrangement quantile L-infinity minimal cost map compact distributions
site:arxiv.org speed limits transport of classical probability distributions continuity equation bounded speed Lipschitz test function observable finite-time probability event geometric cap
site:arxiv.org advection passive scalar mixing sharp speed limit local mixing bounded velocity two phases moving unit speed interface time incompressible separation bound Otto
site:arxiv.org speed limits classical mechanics phase space statistical speed limit probability density Liouville overlap classical dynamical system time energy uncertainty
site:arxiv.org qubit angular speed Bloch sphere Fubini Study Anandan Aharonov spectral diameter quantum speed limit generator angle top classical spin
site:arxiv.org maximal shift of probability mass infinity wasserstein transport distance partial transport spherical cap area preserving flows independence Bernoulli
site:arxiv.org minimum time mixing flow incompressible surfaces area preserving sphere discs Hamiltonian distance phase cap overlap bounded velocity nontrivial speed limit
site:arxiv.org geometric detector threshold serial correlations repeated binary labels independent settings memory uniform random threshold motion angular speed distribution hidden qubit overlap
"copulas" "with given value at a point" Nelsen Roger bounds pointwise best-possible theorem lower upper copula shuffle one value constraint Tankov
"bounds on copulas" prescribed value point (a,b) best possible upper bound 3 copulas shuffle M for given C(a,b) extremal distributions
site:arxiv.org "improved Fréchet" single point upper bound given copula value Tankov quasi copulas maximum bivariate Nelsen sharpness explicit (a,b)
site:arxiv.org shuffles of min "local" bounds given value of copula point upper lower measures concordance distribution Nelsen pointwise supremum
site:arxiv.org "Sharp bounds" "copula" C(a,b) shuffle M one point function extremal distance Spearman footrule Kendall tau
site:arxiv.org minimal mixing time subsolutions interface velocity L infinity incompressible transport passive scalar mixing Gebhard
site:arxiv.org "classical speed limit" probability distribution classical dynamics Liouville Flemming quantum Deffner Okuyama 2018
"Geometry of quantum evolution" Anandan Aharonov speed Fubini Study 1990 PhysRevLett speed angle variance formula
site:arxiv.org "minimal" phase space transport quantum speed limits distributional observables maximal transport cost speed limit Wasserstein Liouville spin ensemble
site:arxiv.org L-infinity comparison "maximum" "supermodular" copula pointwise Fréchet bounds concordance cost submodular joint distributions transportation
"support" "copulas" bounded bands difference uniform marginals sharp minimum C(u,v) |X-Y| interval Frechet lower upper pointwise distribution bounded displacement restriction
site:arxiv.org "bounded displacement" "Wasserstein" marginal mass transport probability semicircle cap length coupling diagonal band copula order
"Improved Frechet bounds" "Tankov" doi theorem 1 correction counterexample 2011
"Best-possible bounds on sets of bivariate distribution functions" Nelsen DOI 2004
site:arxiv.org "improved Fréchet" "Tankov" "Theorem 1" increasing set counterexample Lux Papapantoleon
site:arxiv.org "Lipschitz" "Wasserstein" infinity speed limit optimal transport classical speed time distribution bounded velocity cap probabilities trajectory transport physics 2026
~~~
