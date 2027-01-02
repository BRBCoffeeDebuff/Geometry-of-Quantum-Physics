# 89W · Can a random pair from correlated emissions still look like a shared-clock pulse?

2 January 2027 UTC · [Source 5c04e619](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5c04e61909058d3cd4a817857f5a6851e377968c) · [Plan](../RESEARCH_PLAN.md)

## Prior and observable

Drop conditional independence. Sample two distinct arms uniformly at random from $N$ nominal one-photon systems with the same $d$ equally spaced modes. The source may be entangled. Compare the random pair, averaged over one common time origin, with a uniform mixture of two aligned pulses sharing that origin. Target trace distance for the pair. Do not infer an individual state, hidden clock, block product, or trajectory.

* [van Enk and Fuchs, PRL 88 (2002), Eqs. (7–8)](https://arxiv.org/pdf/quant-ph/0104036#page=2) use a common unknown phase for a sequence of coherent optical modes. This differs from a time phase proportional to line number. [Christandl, König, Mitchison and Renner, Commun. Math. Phys., Thm. II.7](https://arxiv.org/pdf/quant-ph/0602130#page=4), [DOI](https://doi.org/10.1007/s00220-007-0189-3), approximate finite exchangeable reductions by mixtures at a cost depending on local dimension. The target here is a particular common-orbit pair, with a bound uniform in the number of lines.
* [Singh and Cerf, Thm. 1, interpretation p. 4 and Appendix E.1](https://arxiv.org/pdf/2604.09410#page=4), [related publication DOI](https://doi.org/10.1103/df89-tdks), derive thermal mixtures from invariance under every energy-preserving unitary and discuss approximate invariance. Their [Appendix E](https://arxiv.org/pdf/2604.09410#page=21) distinguishes this from time-translation invariance. Their exactly invariant blocks are maximally mixed in a fixed energy sector. Here the pair test favors a **single coherent direction** within a sum. Compare [Leverrier and Cerf, PRA 80 (2009)](https://doi.org/10.1103/PhysRevA.80.010102) in phase space and [Kossmann and Zeiss, public 2026 manuscript §5, Thm. 5.3](https://arxiv.org/pdf/2607.23689#page=26) on local fixed point constraints.
* Conditional prediction and finite exchangeability are established. See [finite alphabet Thm. 1](https://arxiv.org/pdf/2204.05033#page=7), [predictive convergence Thm. 1](https://arxiv.org/pdf/1001.2152#page=5), and [Cao, Jabin and Motsch §5.1 Thm. 6](https://arxiv.org/pdf/2104.01302#page=37) on propagation of chaos in a positive half-line exchange dynamics. We have a finite random sample and a static constraint. [89V](onecentroid.md) supplies a bounded-grid transport estimate for independent labels. [89T](pairarrival.md) and its screen identify the pair projector and phase average. Public versions and indexed citation paths only. No assertion of priority.

## Checks fixed before analysis

First try to break the pooled mean by a mixture of opposite common tilts even with arbitrarily many exchangeable emissions. Then replace that statistic by the raw centered product $C=\mathbb E[(i/(d-1)-1/2)(j/(d-1)-1/2)]$ on different emissions. Compare three levels of evidence.

1. A complete frequency-sum histogram and rejection probability should directly bound all pair records invariant under common time translation.
2. Seek a bound depending only on $N$, rejection and the positive part of $C$, uniform in $d$ and tending to zero jointly as $N$ grows and the two errors vanish. Try conditioning on a random prefix and estimating the movement of its predictive cumulative distributions. Check the lack of useful precision at small block sizes.
3. Try to infer that the entire source is a common-clock product. Break that inference by a coherent fixed-total preparation or parity constraint. Quantify which records distinguish the preparations.

Run direct small density and amplitude calculations, compare with a separate recursion counting configurations at a fixed total. Include correlated, independent, random coherent and dephased cases. Compare conditional CDF calculations against direct enumeration and refinements. Hold out $d=7$ and an odd block length with centered integral sum. Require normalized identities and trace inequalities within $10^{-9}$. Seed 89023.

Prospective direct test at $d=3$, 50,000 independent blocks with one pair per block, calibrated projective outcomes resolved by sum including rejections. Bound unreported records and calibration error by total variation 0.0005. Report one simultaneous 99% bound, including calibration bias. Test whether the averaged pair can be certified within trace distance 0.10 at ideal frequencies and no recorded rejections. State exactly what is lost if a shared reference becomes available. All other calculations diagnostic.

## Search log

~~~text
site:arxiv.org finite quantum de Finetti theorem coherent states symmetric subspace product span exponential Hankel conditioning dimension independent stability n particle marginal exchangeable charge fixed total
site:arxiv.org "de Finetti" phase states Dicke global phase twirl unknown phase angular momentum frequency entropy uniform microcanonical reduced density matrix fixed excitation
site:arxiv.org quantum de Finetti theorem exchangeable Hankel tensor rank one symmetric sum product coherent vectors completely entangled subspace
site:arxiv.org "de Finetti" energy preserving passive bosonic states phase space orthogonal invariant microcanonical Fock uniform photon number marginals geometric iid thermal
site:arxiv.org "finite exchangeability" microcanonical bounded integer variables given sum Diaconis Freedman geometric distribution Gibbs conditioning discrete uniform finite alphabet total sums
site:arxiv.org finite exchangeable Gibbs canonical microcanonical conditional iid exponential families uniform sums Borel theorem quantitative truncated uniform geometric distribution mean
site:arxiv.org "de Finetti" "geometric" uniform compositions conditional sum Markov exchangeability Bose Einstein allocations finite rate geometric distribution mixtures
site:arxiv.org exchangeable distribution conditionally uniform sum finite Gibbs de Finetti theorem quantitative exponential family Diaconis Freedman sufficient statistics
site:arxiv.org dimension free propagation chaos finite exchangeable distribution empirical product stationarity Wasserstein Kac model empirical measure quantitative weak convergence Boltzmann
site:arxiv.org quantitative stationary propagation of chaos uniform redistribution Kac model invariant approximate equilibrium empirical bounded Wasserstein entropy chaotic measures
site:arxiv.org "propagation of chaos" discrete wealth uniform reshuffling rates Cao coupling empirical measure Wasserstein exchangeable stationary distribution
site:arxiv.org approximate invariance Kac collisions pair uniform fixed sum equilibrium quantitative de Finetti theorem exchangeable Wasserstein distribution conditional independence
site:arxiv.org microcanonical KMP energy exchange model discrete classical exchangeability spectral gap phase covariant bounded occupations
site:arxiv.org "exchangeable" "phase" quantum de Finetti theorem reference frames laser unknown phase state coherent source quantum optics
site:arxiv.org permutation invariant many body pure state unknown reference quantum de finetti theorem for group coherent states irreducible representations finite bounds testing
site:arxiv.org time translation clock-free invariant measurements product twirl phase relationships de Finetti unknown global phase single-photon coherent mixed states laser phase review
"conditional" "finite" "de Finetti" exponential families sampling given sufficient statistic Diaconis Freedman rates conditional sums
"Gibbs conditioning" "Diaconis" uniform conditional sum finite exchangeability de Finetti exponential families rate 1988
site:arxiv.org "Diaconis" "Freedman" de finetti sufficient statistics exponential family conditioning on sum independent random variables finite discrete
site:arxiv.org "finite de Finetti" quantum "coherent states" symmetry occupation Lie groups product vectors approximations representation theory general compact
site:arxiv.org "dimension-independent" finite de Finetti theorem permutation symmetric trace norm coherent states entropic distant information
site:arxiv.org "finite de Finetti" dimension free hypergeometric binary multinomial TV projection mixture tensors quantum marginals independent measurement
site:arxiv.org "coherent" "de Finetti" laser phase unknown time phase repeated preparations van Enk Fuchs state
site:arxiv.org finite "de Finetti" phase invariance Bose-Einstein mixture quantitative concentration microcanonical classical exchangeable free bosons arbitrary mean
site:arxiv.org general quantum de Finetti theorem "coherent states" finite symmetries Koenig Mitchison coherent states exponential sequences
site:arxiv.org "uniform reshuffling" "Wasserstein" mean-field chaos quantitative equilibrium uniform on unit simplex marginal
site:arxiv.org "finite" "uniform redistribution" Kac walk quantitative n particles exponential law simplex conditional empirical measures Boltzmann
site:arxiv.org "permutation symmetry" quantum conditional de Finetti fixed number Dicke state two-site marginal approximation phase averaging pair test
site:arxiv.org coherent states "exchangeability" "phase" references resource frame quantum de Finetti clock twirling phase invariant laser optical phase conditional mixture
site:arxiv.org "Symmetry-driven thermalization" Singh Cerf de Finetti theorem marginal geometric symmetric phase 2026
site:arxiv.org "de Finetti" "fixed points" Kossmann channels hierarchy local two-body constraints pairwise projective testing product mixtures dimension independent
site:arxiv.org quantum de Finetti coherent Wigner Dicke state local reduced trace distance phase random uniform dephased charge inversion parameter
site:arxiv.org "finite exchangeability" "Gibbs" Diaconis Freedman finite marginal entropy sums exponential family
site:arxiv.org conditioning uniform "product" "finite" dimension-independent exchangeable Gibbs de Finetti bounds mean constraints average two particle Hamiltonian frustration free permutation invariant
site:arxiv.org "de Finetti" "frustration" permutation invariant quantum many body projections local test energy Hamiltonian ground states entangled symmetry subsystems bound mean field
site:arxiv.org "quantum de Finetti" "phase" laser van Enk Fuchs coherent states correlated exchangeable laser output 2026
site:arxiv.org local convergence to equilibrium spectral gap energy conserving Markov chain Kac empirical measure one-step stability chaos pair symmetric statistics
site:arxiv.org empirical distribution proximity Wasserstein1 exchangeable convergence one sample pair heat bath coupling Efron independent uniform mean drift
site:arxiv.org classical finite exchangeability sampling without replacement k fixed distribution counts hypergeometric total variation Diaconis Freedman optimal bound n
site:arxiv.org empirical exchangeability conditional random pair coupling equilibrium uniform microcanonical trace distance canonical typicality reduced k subsystems coherent Gibbs states 2026
site:arxiv.org quantum thermodynamics typicality coherent Gibbs wavefunction equal superposition fixed energy reduced density matrix coherent state sum sector degeneracy 2025
site:arxiv.org predictive martingale finite exchangeability de Finetti Wasserstein empirical CDF forecast conditional distribution predictive classical convergence rates random prefix
site:arxiv.org "de Finetti" Wasserstein martingale differences predictive distribution finite exchangeable pairs dimension free one dimension conditional coupling
site:arxiv.org self decoupling via conditioning k de Finetti quantum classical random variable chain rule martingale variance covariance bounded empirical CDF
site:arxiv.org approximate independence conditioning random subset covariance self decoupling de Finetti Wasserstein prediction error distribution correlation rounding
site:arxiv.org finite de Finetti "predictive" exchangeability Diaconis bounded probability empirical CDF Wasserstein distance law predictive measures
site:arxiv.org "Wasserstein" "predictive distributions" martingale convergence exchangeable conditional variance coupling mean
site:arxiv.org "Wasserstein" "exchangeable" one dimensional Kac martingale finite conditional independent hierarchical measure quantile
~~~

## Additional control before implementing the pair comparison

The parity control suggests keeping any one remainder class of the total modulo $d$. This is closely related to the well-known GHZ ambiguity. [Walck and Lyons, abstract and main result, Phys. Rev. A 79 (2009)](https://doi.org/10.1103/PhysRevA.79.032326), [open manuscript](https://arxiv.org/abs/0808.0859), treat uniqueness for pure qubit states given their proper reductions, including competition with mixed alternatives. The present states are time averaged with $d$ frequency levels, and the distinguishing record must survive that average. Count the GHZ marginal mechanism as prior. Check all proper reductions after common time averaging and the distinguishing success probability of a total-frequency readout.

~~~text
site:arxiv.org same marginals all proper subsystems GHZ phases locally indistinguishable quantum states preserve all reduced density matrices Fourier basis modulo d GHZ mixture generalized
site:arxiv.org GHZ coherent superposition balanced strings parity Fourier basis mixed state proper subsets quantum marginal problem known phases
site:arxiv.org states with the same reduced density matrices undetermined by all marginals generalized GHZ n party d pure phases mixed states qudits
site:arxiv.org "modulo" "GHZ" Fourier transform sum zero strings quantum secret sharing uniform superposition d qudits
site:arxiv.org locally indistinguishable macroscopic coherence energy conservation GHZ phase averaging uniform mixture coherent all proper reduced states modular sum
site:arxiv.org time twirling clock translation GHZ indistinguishable marginal state charge sectors local phase superselection rule globally distinguishable invariant observable sum modulo
site:arxiv.org "parity" "phase averaging" Dicke GHZ unknown phase energy translation symmetry superselection hidden coherence
site:arxiv.org "GHZ" modular sum Fourier basis secret sharing entangled states proper subset marginalized orthonormal qudit secret sums
site:arxiv.org "cannot be determined" reduced density matrices generalized GHZ pure mixed Walck Lyons Feng qudits
~~~

## Direct comparison with resolved flags

Also compare the elementary record bound against the separate upper trace bound for each fixed sum. This is a standard application of the [Fuchs–van de Graaf comparison](https://doi.org/10.1109/18.761271) and the pure-state trace-distance formula with two different weights. See [Lin's lecture notes, §3.5](https://math.berkeley.edu/~linlin/qasc/live_notes_0121.pdf#page=81). Test saturation using pure blocks and their incoherent versions. No novelty claim for these inequalities.

~~~text
generalized trace distance subnormalized states pure state fidelity upper lower trace distance Fuchs van de Graaf inequality non normalized Hermitian states tight
site:arxiv.org "trace norm" positive operators rank one inequality unnormalized fidelity Fuchs van de Graaf bound unnormalized states difference weighted Helstrom pure mixed direct sum
site:arxiv.org tight bounds trace distance pure state fixed fidelity mixed states Fuchs van de Graaf block classical quantum conditional states when attained
site:arxiv.org quantum state certification low-rank target trace distance direct sum block diagonal classical quantum distribution flags projection hypothesis testing fixed outcome probabilities
site:arxiv.org Helstrom distinguishability pure states subnormalized fidelity inequality Watrous positive semidefinite operators trace distance generalized classical quantum
site:cs.uwaterloo.ca Watrous Theorem 3.33 Fuchs van de Graaf inequalities pure states trace norm equation 1.184
site:arxiv.org Fuchs van de Graaf fidelity pure states upper bound generalized trace distance trace norm positive operators Watrous 2018
~~~

## Scope extension after the modular control passed

Ask whether the modular examples exhaust the possible **time-averaged** states of $N\ge3$ labeled photons matching the common-clock predictions on every $(N-1)$-arm reduction. Compare [Aloy, Fadel and Tura, New J. Phys., Theorem 1 and §III](https://arxiv.org/pdf/2001.04440#page=3), [DOI](https://doi.org/10.1088/1367-2630/abe15e), which give general reduced-matrix compatibility conditions for global symmetric states, and the Walck–Lyons pure qubit precedent. Search also covered diagonal symmetric, locally undetermined and high-order independent classical distributions. Test the dimension of the linear constraints and the largest possible trace distance from the clock model. Use fresh sizes including $d=5,N=8$. Keep exact and noisy conclusions distinct.

~~~text
site:arxiv.org quantum marginal problem permutation invariant Dicke diagonal states (N-1) marginals GHZ characterization states full support symmetric mixed weight Hellinger finite hidden parity
site:arxiv.org diagonal symmetric states marginal problem Dicke basis partial trace unique (n-1) marginals phase twirled GHZ binomial distribution alternate parity uniqueness
site:arxiv.org quantum secret sharing states identical marginals arbitrary dimension extremal Fourier total charge modulo d symmetric subspace quantum marginal GHZ qudits characterization
site:arxiv.org permutation symmetric qudit states classification same reduced density matrices all pure mixed locally undetermined GHZ orthogonal partitions marginal problem
site:arxiv.org "symmetric" "Dicke" (N-1)-body diagonal marginal extension symmetric trace conditions polynomials hypergeometric binomial parity bosonic extension
site:arxiv.org finite exchangeability N-1 wise independent exchangeable uniform coordinates residue mod d parity powers binomial conditional on sums classification
site:arxiv.org finite "n-1" wise independent symmetric variables uniform sums modular k-wise independent distributions support extremal
site:arxiv.org quantum state determination all marginal optimal maximum trace distance compatible density matrices maximally mixed GHZ phases diagonal symmetric states Dicke qubit
site:arxiv.org frustration free nearest-neighbor model uniform superposition strings of same total number truncated boson particles ground space rank one fixed sum Hamiltonian Motzkin
site:arxiv.org "Dicke" "same energy" equal superposition qudits all configurations fixed total charge frustration free Hamiltonian unweighted symmetric spin coherent phase
site:arxiv.org "spin" "Motzkin" pair flipping moves conserve sum uniform ground state boundary constrained particle number local hopping spin finite degeneracy
site:arxiv.org "quantum marginal" classical fixed sum modular full symmetric number distribution quantum GHZ states (n-1) party reduced state extension 2026
~~~
