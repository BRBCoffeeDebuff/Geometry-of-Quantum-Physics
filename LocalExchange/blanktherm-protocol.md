# 75W · Can three temperatures identify the deposit when the total varies?

1 January 2027 UTC · [Source 9550c7ae](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9550c7aeb5b39b8f6e91e4d90d4ab18097668457) · [Plan](../RESEARCH_PLAN.md)

## Question and closest results

Drop the fixed total energy of [75U](warmreturn.md). Use three equally spaced inverse temperatures on just the local store, a test for one known pure ready state on fresh thermal preparations, and the reverse return to the original full input. Keep an arbitrary fixed state on the other modes independent of that preparation. Test exact identification of an unknown local energy and its location. Seek finite guarantees about the actual forward ensemble, including the failure when the other modes have very small populations. Do not presume a ladder.

* [29I](../LoopPhase/exchange.md) already uses three thermal settings and reversal to check measured energy balances. Its [proof](../LoopPhase/exchange-proof.md) uses energetic averages and a proposed label-to-energy conversion. [33D](../ActionScale/swap-proof.md) tests a specified energy gap with two copies and a swap. [29G](../LoopPhase/thermal.md) addresses initial energies. The target now is an unknown **final local amount** in a marked sector from binary counts, with an unobserved remainder that need not be thermal. [75T](sameflag.md) explains why a fresh preparation outside the forward experiment matters.
* A single exponential gives constant effective energy, as in [Maas, Eqs. (80)–(81)](https://arxiv.org/pdf/1712.04721#page=58), [Prog. Part. Nucl. Phys.](https://doi.org/10.1016/j.ppnp.2019.02.003). [Ostmeyer et al., p. 2, Eq. (3) and discussion](https://arxiv.org/pdf/2510.15500#page=2), arXiv, treat recovering sums of exponentials. A rank-one two-by-two moment matrix for a positive measure and the log convexity of a Laplace transform are elementary prior facts. We test when the thermal rates actually have this form and what they certify on the forward state.
* Search included Arrhenius curves, spectral estimation, moment inequalities, blank normalization, thermometry, Gibbs weights and later inverse spectroscopy. Public papers and indexes. No priority claim. [The 75U literature review](warmreturn-protocol.md) also applies.

## Comparison fixed before computing

Use dimensionless inverse temperatures 0, 2, 4 in a finite receiver, with zero meaning a deliberately randomized maximally mixed local state. Also test an all-positive triple. Compare fixed 1/2 and equal 1/4, 3/4 deposits. Check fluctuating totals, a coherent spectator sector, almost unoccupied and missing spectator support, and a two-temperature impostor. Start with a matrix exponential and thermal density operators, compare direct projected probabilities and the positive moment formula to $10^{-8}$. Include drift and false normalization. Keep the full input projection and independent adjoint calibration explicit.

For a single prospective test of constancy use 524,288 independent launches per binary rate, six rates and one-sided family risk .001. Allow .005 absolute log error per rate beyond constant factors that cancel. Use exact one-sided binomial limits. Include every trial and loss flag, demanding bias calibration at the lowest probability. Simulate 20,000 experiments with seed 75023. Other variants are exploratory. Give a separate precision rule for the unknown value if constancy holds.

## Search log

~~~text
equilibrium spectroscopy distribution deposited energy exact delta test logarithmic convexity Boltzmann rates three temperatures curvature non Arrhenius activation energy distribution
thermal detector reverse energy spectrum conditional reverse transition rates temperature Laplace transform normalize ground state probability test activation energy variance
inverse Laplace transform "distributed activation energy" log rate curvature variance Arrhenius three temperatures reaction rates
temperature measurement apparent activation energy variance curvature Arrhenius plot parallel pathways convexity energies partition function
Hankel rank one moment test thermal inverse temperature quantum energy measurement Laplace three samples ground state
energy distribution reconstruction ground state populations reverse return unitary work characteristic functions thermal reaction Gibbs detailed balance spectrometer
stability log convex Laplace transform equality exponential measure variance three point inverse temperature gap estimation discrimination
quantum thermal states three equally spaced inverse temperatures log convex partition function equality variance measurement energy gap quantum thermometry ratio Gibbs populations
"three temperatures" "activation energy" Arrhenius "curvature" variance parallel reactions method of equal temperatures
Laplace transform thermal data positive spectral density single exponential effective mass variance bound three neighboring points lattice QCD arxiv
"effective mass" "log-convexity" positive spectral function correlation energy single exponential gap euclidean time
arxiv "Hankel" "effective mass" spectroscopy moments matrix positive semidefinite three times energy plateau
arxiv moment inequalities sharp bounds mean variance probability exponential moments one sided Cantelli Bertsimas Popescu
"three temperatures" measuring transition energy "probability" Gibbs transition matrix inverse spectroscopy blank conditional thermal system detector
site:arxiv.org "effective mass" "single exponential" effective energy estimator log "correlator" Euclidean spectroscopy lattice
site:arxiv.org "Hankel" "Prony" one exponential energy method generalized eigenvalue moment Euclidean time lattice matrix
"Flat extensions" positive moment matrices theorem rank one Curto Fialkow probability distribution 1 atom
"Handbook" "log partition function" Hessian covariance Wainwright Jordan theorem variance Proposition 3.1
exponential moment methods measuring variance Gibbs spectra three points imaginary time detector energy conditional response thermal activation ratio 2026
~~~
