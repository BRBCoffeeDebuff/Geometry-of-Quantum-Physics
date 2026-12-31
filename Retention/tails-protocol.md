# 31C · What can the ends of a pulse conceal?

28 December 2026 UTC · [Source 72ca1c5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/72ca1c58adaa99ccb2aaa2834ff1731ec57dd721) · [Hard deadline](gate.md)

## Originality screen

Replace exact compact support by measurements just before and after the nominated input window. Can the energy in the central interval be bounded by a gated difference reading and the two outside readings? How much outside energy would make zero possible? Test longer guards on both sides. Use a single incident field and assume the same linear splitter model. Optimize over all complex wave shapes, including shapes that match in phase.

* [Agaskar and Lu, IEEE Trans. Inform. Theory (2013)](https://doi.org/10.1109/TIT.2013.2252233), [Theorem 1, p. 15](https://arxiv.org/abs/1206.6356), characterize the graph spread boundary by extremal eigenvectors. [Erb, IEEE Trans. Inform. Theory](https://doi.org/10.1109/TIT.2020.3039310), [Theorem 5.3](https://arxiv.org/abs/1909.10865), treats general localization filters via supporting lines to the numerical range. These are the closest established methods. Here the observed energy is a first difference over a finite chain. The denominator is energy on a subinterval, possibly much smaller than total energy. No distribution of arrivals is assumed.
* [Kolountzakis and Révész, Corollary 1](https://arxiv.org/abs/math/0302193), and [Kaarnioja, Theorem 3.1](https://arxiv.org/abs/2002.03337) cover the hard-support and one-sided finite matrices in [31B](gate-protocol.md). Reuse the chain decomposition and ordinary quadratic optimization. Remaining question is what one can certify with data for a temporally restricted observer, including arbitrary exterior inputs and the shortest saturating fields. Compare a direct measurement of the core whenever available.
* Searched forward through localization on graphs, pulse interference, square-well eigenvalues, sampling, uncertainty and observability, backward through the preceding studies and earlier graph uncertainty work. Some publications available only in manuscript or abstract form. No claim of priority.

## Fixed test

Time unit d is the path difference. Let C be the input energy in [0,W), B the sum in two immediately adjacent strips of L delays each, with integer L at least one. Watch the difference port from time −(L−1)d to W+Ld and call its energy Y. Compare a hard-support inference with unknown outside pulses. Seek the sharp lower bound on Y/C for $B\le\rho C$ and the best linear inequality $Y+\gamma B\ge k C$. Check whether the same bound applies to averages. For single photons compare probabilities on randomly chosen settings, with no simultaneous-sharp measurement assumption. For waves use an independently calibrated splitter tap or randomized instruments.

* Use widths .5, 1, 2, 3, 3.5, 5, 8, 16 times d, guard L = 1, 2, 4, and ratios 0, .01, .1, .25, .5, 1 and 2. Hold out W/d = 4.125, L = 3 and ratio .073. Compare direct constrained optimization with the spectral calculation and propagation through the temporal network. Check exact zeros and independent variational bounds with $10^{-8}$ identity and $10^{-6}$ optimization targets. Refine sampling and time resolution separately. Break a meter by disabling one guard, contaminating the spare input or shifting the monitored time. Preserve failures.
* For a single prechosen comparison set W = 3d, L = 1 and $\gamma=.5$. All energies are fractions of a separately calibrated unit launch. Test the hypothesis that the mean in the central interval is at least .60 with total source energy available one, a single hidden output path and no extra input to the monitored interferometer. Alternative is mean .20, no tails, pulse proportional to the full-gate minimizer of 31B. Unused energy goes elsewhere. Use 65,536 independent launches and the normalized weighted record Y + .5 B. Choose Y on probability 2/3 and B otherwise, score 1.5 times that reading. Keep all gates. Reject for mean below .045, allowing .003 adverse error on the score mean. Require size below .005 and power above .95. Assess what the test cannot certify and whether simply watching both exits is easier. No outcome fit. Include 99% simultaneous simulation coverage.


## Search ledger

~~~text
n5873  graph uncertainty principle signal spread spectral spread lowest eigenvalue Legendre curve path graph Agaskar Lu finite set concentration graph Laplacian inverse
n5874  discrete uncertainty principle signal concentration vertex subset Dirichlet energy path graph hard edge bound inequality gradient l2 finite interval tails
n5875  minimum discrete Dirichlet energy mass outside interval finite graph Laplacian smallest eigenvalue penalty potential well discrete Schroedinger graph
n5876  uncertainty principle graph fraction energy given subset maximum concentration low variation smoothness spectral graph theory Perraudin Ricaud tight constraints quadratic forms
n5877  truncated time window nonlinear extremal spectral concentration finite difference sums pulse tail interference unbalanced interferometers finite window zeros
n5878  sharp discrete Poincare inequality path endpoints l2 discrete Robin conditions prescribed norm interpolation inequality discrete gradient concentration probability
n5879  Legendre joint numerical range two quadratic forms min graph Laplacian energy spread constrained Hermitian eigenvector arbitrary dimension
n5880  "Shapes of Uncertainty" Erb graph Laplacian uncertainty principle localization arbitrary space frequency functions graph eigenvalue DOI
n5881  "A spectral graph uncertainty principle" Agaskar Lu arxiv eigenvalue bound theorem DOI
n5882  graph signal uncertainty principle node subset signal variation Schrodinger discrete graph concentration eigenvalue bound quantitative unique continuation thick sets discrete Laplacian
n5883  phase lock delay line interferometer finite rise time pulse amplitude error precursor tail dark port interference successive pulses unbalanced interferometer adjacent time slots
n5884  graph geodesic controllability coupled waves finite interval sharp energy observation cost Gabor time-frequency concentration mixed gate operators support tails uncertainty 2026
n5885  quantitative unique continuation discrete Laplace eigenvalue graph energy outside subset lower bound 2025 2026 uncertainty principle finite graphs
n5886  "Shapes of Uncertainty in Spectral Graph Theory" Laplacian concentration signal subsequent work uncertainty monotonicity graph localization tight 2026
n5887  "graph uncertainty" recovery energy outside set projection Laplacian semi definite tradeoff discrete spectral theory concentration 2025
n5888  finite path graph Laplacian end penalty discrete square well spectral concentration first differences graph ground state Rayleigh bound sharp subset
n5889  discrete time finite difference optimal guard intervals energy leakage interferometric signals finite temporal observation autocorrelation concentration sharp delayed field destructive cancellation
n5890  finite horizon optical fields Mach Zehnder destructive dark minimum intensity temporal overlap first and last pulses guard interval annihilation truncated linear shift error energy
n5891  energy bounds observed time window delayed interference dual weighted sum spectral uncertainty mixed states witness spatial concentration probability graph operators randomized energy measurement
n5892  field energy observability bound sensor placement simultaneous integrated two port guard time monitors incoherent averaging loss optical power interference sharp stability inequality monitoring pulse edges
~~~
