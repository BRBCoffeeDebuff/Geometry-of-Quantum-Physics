# 42L · Can blank fluctuations align two receivers?

29 December 2026 UTC · [Source 9e0abcd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9e0abcdcdebcf5f282051f9663937de2b2766b15) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Fix the chiral vacuum of [42J](twowindows-proof.md). Suppose the reference of the second receiver has an unknown **real sign** relative to the first. Does observing just this field on two separated windows suffice for calibration? How does the required number of independent preparations depend on separation? Keep this question distinct from choosing the direction of complex phase rotation in [PhaseReference](../PhaseReference/README.md).

* [Arias, Casini, Huerta and Pontello, Phys. Rev. D 98, 125008 (2018), Eqs. (5.74)–(5.75), (5.79)](https://arxiv.org/pdf/1809.00026#page=25) give the mutual information of the two current intervals including its leading coefficient, and Eq. (5.80) compares with the general large-distance law. This part is prior work. Seek a separate proof with the same resolvent used in 42J. [Morinelli, Tanimoto and Weiner, Theorem 5.4](https://arxiv.org/pdf/1609.02196#page=21) gives the split property for conformal nets. See also the [later preprint on mutual information and the global index, pp. 1–2](https://arxiv.org/pdf/2612.01718#page=1).
* [Casini et al., Eq. (3.14)](https://arxiv.org/pdf/1905.10487#page=18) identify the information lost by independent regional group averaging with relative entropy. A simultaneous flip leaves the vacuum unchanged. For two signs the average amounts to forgetting the relative flip. Here the same unknown sign persists through the whole experiment. Compare to binary decision error by data processing and Fano's inequality. No priority claim for those steps.
* The [electro-optic experiment, Fig. 1](https://arxiv.org/pdf/2111.02377#page=2) already measures separated vacuum correlations of an electromagnetic field. Its filters, dimension and geometry differ. [42K's references](twoprobes-protocol.md) cover measured sign correlations. [Polyanskiy and Wu, Theorem 2, Eq. (8)](https://arxiv.org/pdf/1806.04195#page=5) bounds conditional information in graphical models. [Synchronization on grids, §1](https://arxiv.org/pdf/1706.08561) treats group labels through noisy edges. Shared field readings at multiple edges can be dependent.
* Checked these public texts, earlier citations and subsequent indexed results across field theory, reference frames, calibration and binary synchronization. Search access is incomplete. The comparison left to make is the cost for this hardware restriction alongside an unrestricted quantum bound and a distributed alternative.

## Frozen comparison

1. The receiver map is known up to one consistent sign on each window. Use the additive algebras. Allow any measurement on $n$ independent copies with the same two unknown polarities. Exclude a reference signal, observations of the gap and preparations correlated with the answer. Require error at most .01 for either sign. Compare with the two semicircle probes of 42K, with independent vacuum loss at efficiency .80 on each, using analogue and one-bit data. Seek matching powers of distance and explicit finite counts. A lower bound from a truncated entropy alone is insufficient.
2. Use half-width one, separations 3, 4, 6, 10, 20 and held-out 40, 80. Compare mode truncation with the published integral and a large-separation expansion. Target 1% relative agreement at the last two points and absolute $10^{-6}$ agreement between independent probability calculations where tractable. Check the sign rule by Gaussian simulations at separation four with seed 4209. Flag deviations over four standard errors. Retain all preparations.
3. Use separation four for the single primary decision with independent bounds on sign agreement bias of .002 in either direction. Check failure under correlated backgrounds. Compare with an array using spacing four and count observations as well as preparations. No claim about a universal photon noise law or a new test of quantum physics.

## Queries

~~~text
1 relative orientation phase reference alignment using vacuum correlations quantum field detector synchronization quantum vacuum homodyne measurement shared vacuum fluctuations
1 vacuum as reference frame phase polarity alignment spacelike correlations quantum fields detector calibration
2 calibrate relative polarity antennas by diffuse noise cross correlation microphone polarity inversion blind calibration ambient noise polarity sensors empirical greens functions isotropic field
2 two probes signs alignment from vacuum fluctuations relative reference local field phase homodyne noise correlations field quadrature
3 synchronization Z2 gaussian observation correlation known covariance sign recovery orientation sample complexity exact recovery path graph binary symmetric channel edge products graph label estimation
3 graph synchronization group Z2 edge testing parity comparison sensor orientation alignment error path graph binary labels reconstruction
4 maximal correlation vacuum spacelike separated two intervals chiral scalar gaussian field mutual information canonical correlations Fock local U(1) current half laplacian condenser
4 site:arxiv.org chiral current entanglement mutual information two disjoint intervals cross ratio small eta Gaussian free field correlations two regions sign pinsker data processing
5 optimal canonical correlation disjoint intervals Dirichlet space spectral angle half Sobolev truncated Hilbert transform Chebyshev cross ratio capacity Grunsky separated disks
5 vacuum cross correlations homodyne reference frame entanglement harvesting detection Maxwell field separate windows phase reference quantum vacuum autocorrelation calibration
6 site:arxiv.org mutual information upper bound detectability state distinguishability Fano Holevo distance multiple copies distinguish product mutual information correlations quantum state binary testing
6 quantum mutual information vacuum correlations upper bound distinguishing relative phase twists local symmetry sectors reflected entropy charge distinguishability group average twirl entropy net neutral scalar chiral
7 site:arxiv.org mutual information twisted symmetry relative entropy charged intertwiner algebra asymmetry twirl chiral CFT global symmetry Z2 localized operator disjoint intervals
7 symmetry resolved relative entropy quantum field disjoint intervals charged moments conjugate by sign charge flip optimal distinguishability symmetry mutual information global states
8 site:arxiv.org electro optic sampling vacuum fluctuations correlating spacelike field two points Riek quantum vacuum correlations temporal offsets second order signal
8 vacuum as shared phase reference sign alignment time bins local oscillators calibration delayed vacuum correlation amplitude polarity two spacetime regions Bell
9 U(1) current mutual information disjoint intervals rigorous entropy proof chiral free boson Casini Longo Xu finite mutual information mathematical proof asymptotic leading chiral current algebra
9 site:arxiv.org rigorous mutual information disjoint intervals chiral U(1) current relative entropy split property finite index Longo Xu gaussian expansion entropy Araki
10 site:arxiv.org quantum reference frame alignment using correlated noise fields vacuum detector synchronization n-copy phase sign alignment quantum frameness twirling relative entropy shared resource Z2 correlation
10 site:arxiv.org stronger lower bound Fano two hypotheses data processing divergence reference Q binary testing central bound classical information
11 relative entropy Gaussian bosonic mutual information log determinant integral covariance resolvent det cross correlations two regions formula log det Riemannian entropy oscillator
11 site:arxiv.org gaussian von Neumann entropy integral log determinant V+i t Omega symplectic eigenvalue mutual information bosonic entropy conditional mutual information
12 mutual information chiral free boson rigorous conformal net modular split mutual information gaussian operators determinant chiral current cross ratio disjoint intervals trace ideal
12 boson covariance mutual information log determinant entanglement cross ratio free chiral current large distance Bramante perturbed vacuum expansions Gaussian matrix resolvent expansion
13 site:arxiv.org chiral net U(1) current split property two intervals Buchholz D'Antoni Longo nuclearity trace class U(1) current model conformal net conformal Hamiltonian split product normal
13 site:arxiv.org mutual information quantum subalgebras strong additivity split net R Longo Xu conformal mutual information U(1)
14 site:arxiv.org automatic split property conformal nets diffeomorphism theorem 1604
14 site:arxiv.org current boson conformal net partition function split property normal product U(1)
15 site:arxiv.org quadratic form testing sign bivariate gaussian correlations optimum sign product test arcsine observation error probability beta distribution for correlation signs correlation receiver polarity
15 site:arxiv.org optimal gaussian covariance sign testing bivariate zero mean product beta distribution binary error one-bit cross correlations
~~~
