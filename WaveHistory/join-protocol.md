# 27A · Join two parts of a wave history

28 December 2026 UTC · [Source 04077fd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/04077fdd752ba0db630c88ad7384d21a7bbb4f72) · [Earlier shortest-path tests](../TemporalPaths/minimum.md) · [Plan](../RESEARCH_PLAN.md)

## Question and evidence boundary

Can one determine from the light leaving separate and joined sections whether a single positive quadratic minimization over a **whole wave history** is possible? Prescribe the input. Leave the output free. Require each section to retain the same cost whatever its neighbor, with no terminal penalty or additional interface rule. Permit an arbitrary prescribed complex linear drift, positive velocity weight and nonnegative state penalty. The fields here are unnormalized wave amplitudes. The measured outputs are complex transmission matrices or, for one mode, fractions of incident power. A general metric on rays, an extra time coordinate, signed stationary action and a sum over histories are separate hypotheses.

## Closest work before the test

* **The composition formula already exists.** [Särkkä and García-Fernández, IEEE TAC 70, 3755–3770 (2025)](https://doi.org/10.1109/TAC.2024.3518309), [Lemma 7, Eqs. 38–39](https://arxiv.org/pdf/2212.11744#page=7), combine continuous-time linear quadratic tracking costs. Their first line of Eq. 39 gives exactly the free-terminal map with an intermediate factor $(I+C_1J_2)^{-1}$ in the centered case. [Discrete precursor, Lemma 10, Eq. 36](https://arxiv.org/pdf/2104.03186#page=5), [published DOI](https://doi.org/10.1109/TAC.2022.3147017), links this to Gaussian filtering. We use these identities as prior work. The question left here is their inverse for interchangeable sections and a test using only intensities.
* [Jean and Maslovskaya, arXiv version, Theorem 2.5(iv), Eq. 2.6](https://arxiv.org/pdf/2406.14270#page=6) use prescribed endpoints and full optimal trajectories in a nonautonomous inverse problem. Our data omit all interior states and the output field is freely optimized. [Dupuy, Ehrlacher and Guillot, Eq. 2.12](https://arxiv.org/pdf/2405.18094#page=4), [SIAM article](https://doi.org/10.1137/25M1796552), already express Schrödinger evolution by minimizing a squared residual. [Follow-up preprint, Eqs. 5–6](https://arxiv.org/pdf/2509.13005#page=3). Rewriting specified dynamics as a positive cost does not derive those dynamics.
* [Veitia and van Enk, Quantum Information and Computation 20 (2020)](https://doi.org/10.26421/QIC20.15-16-3), [Eq. 13](https://arxiv.org/pdf/1810.05945#page=4), compare determinants of probability matrices under gate permutations. [Lorenzo, Plastina and Paternostro, PRA 88, 020102(R) (2013), Eq. 7](https://arxiv.org/pdf/1302.6673#page=2) use volume of states to witness memory. Our maps act on wave amplitudes and a joined minimization can alter the output of its first section. The ordinary directional coupler is a control with known phases, as in [*Robust Characterization of Integrated Photonics Directional Couplers*, arXiv version, Eqs. 1–2](https://arxiv.org/pdf/2412.11670#page=2).
* Searched backward and later work on optimal control, inverse problems, volume tests, optical propagation, matrix products, rank tests and least-squares dynamics. Positive matrix factorization, vanishing minors and Gaussian elimination are standard. Some journal versions or later citations available only in excerpts. No equivalent full optical consistency test located. No claim of priority.

## Frozen checks

1. Characterize which families of independently measured endpoint maps can come from the cost, for modules used on a designated left or right side. Prove necessity and attempt constructive sufficiency in continuous time. Test the scalar case with unknown phases independently. Include zero state cost, singular maps, basis changes, a lost mode and a change of the interface assumption. Identify which law, if any, is predicted by imposing conservation.
2. Compare one measured complex amplitude with conventional two-mode lossless directional couplers. Launch in mode 1, power in mode 1 as fraction of input. Mode 2 starts empty and runs continuously unless explicitly reset. Each of the two left and two right controls uses the independently set angle with tangent 0.4 or 0.8, both couplers phase matched. Use the four single settings and four joined settings. Ordinary propagation multiplies the two-mode matrices. All eight rates are predictions. Check whether each scalar pair separately passes but all four together fail. Hold out intervening phase flips and blocking mode 2. Preserve the energy ledger. A violation for the reduced state cannot reject a model that includes both modes.
3. Numerically minimize discretized costs independently of the composition formula, refine 8, 16, 32, 64 steps per section and compare with Hamiltonian transfer matrices, including noncommuting complex examples. Use $10^{-10}$ for analytic transfer identities, require decreasing mesh discrepancies and final maximum error below 0.001 for the chosen moderate examples. Fix seed 270001 for random controls. Keep failed controls.
4. One primary decision using eight simultaneous intervals with 99% coverage, 400,000 independent bounded readings per setting, bias at most 0.001 absolute per rate, seed 270002. Use Hoeffding with both tails and no postselection. Use ideal Bernoulli counts for reproducibility. Reject the free-end scalar model only if interval arithmetic rules out compatibility. Compute a prospective precision requirement. No measured data. The identical classical wave prediction is sufficient to explain the effect.

## Searches

Exact web and scholarly queries on 28 December 2026 UTC.

~~~text
m2317  "finite horizon" "determinant" Riccati concavity log determinant optimal control linear quadratic state transition terminal map zero terminal cost volume
m2318  linear quadratic regulator finite horizon sensitivity terminal closed-loop state transition matrix derivative Riccati horizon monotonicity Chandrasekhar equations
m2319  "determinant" "Riccati" concavity log jacobian Jacobi fields linear quadratic optimal control curvature geodesic distortion coefficients
m2320  "determinant" "Riccati" state transition LQR log concavity linear quadratic submultiplicative propagation endpoint control map
m2321  Jacobi matrix determinant log concavity convex potential second variation classical mechanics inverted oscillator Wick rotated heat kernel Gelfand Yaglom
m2322  linear quadratic optimal control value fundamental solution semigroup symplectic Hamiltonian block determinant composition free terminal penalty
m2323  Gaussian path integral determinant Neumann Dirichlet Gelfand Yaglom gluing Dirichlet to Neumann identity finite interval optical Riccati positivity
m2324  positive least action free final point wave functions complex propagation Feynman clock optical minimum action principles least squares Schrödinger dynamics
m2325  quantum mechanics from minimizing positive action least squares first order evolution residual Hamiltonian Schrödinger variational principle Dirac Frenkel
m2326  energy dissipation principle zero cost drift gradient flow evolutionary variational Brezis Ekeland Nayroles free endpoints principle inverse Lagrangian
m2327  Schrödinger evolution least action variational residual least squares free endpoint geometrical formulation quantum mechanics least squares
m2328  "finite horizon" "state transition matrix" Chandrasekhar Riccati derivative horizon sensitivity matrix identity proof LQR Kalman Bucy
m2329  determinant of transmission operator passive wave intervals determinant monotonicity classical quantum channels non-Markovian volume witness accessible states
m2330  "submultiplicativity" "determinant" LQR transfer matrix Riccati log-concave
m2331  time-space optical wave propagation minimizes positive quadratic action temporal path cost principle free terminal arbitrary endpoint measurement
m2332  finite horizon LQR terminal cost free endpoint terminal state shifted by penalty matrix I Gramian Woodbury optimal endpoint inverse
m2333  "finite horizon" "state transition" LQR terminal weight penalty "Gramian" terminal state influence closed loop finite horizon tracking control optimal final state
m2334  linear quadratic optimal control parallel conditional cost functions Schur complement composing "I +" Särkkä Garcia Fernandez
m2335  "conditional value functions" temporal parallelization continuous time optimal control LQT combination formula
m2336  "quadratic" "propagators" Schur determinant gluing heat kernel minimizing action transfer matrix endpoints conditional mean Gaussian Markov bridge
m2337  Gaussian kernels contraction mean covariance composition determinant Schur complement Kalman smoothing backward likelihood product means linear gaussian propagation optical channel
m2338  "submultiplicative" "volume" transmission matrix optical transfer norm composition determinant passive wave coherent revivals volume accessible states
m2339  "probability" non-Markovian integrated optics loss coherence revivals directional coupler waveguide memory experiment cos coupling amplitude damping
m2340  "quantum" loss recurrence spatial optical waveguide "directional coupler" non Markovianity controlled qubit loss waveguide Rabi oscillations
m2341  least squares formulation time dependent Schroedinger equation 2026 minimizing positive action inverse variational principle first order evolution
m2342  coherent waveguide coupler integrated optics transmission power coupling length phase sin squared evanescent directional coupler photon single
m2343  Särkkä Garcia Fernandez temporal parallelization optimal control arxiv finite horizon Riccati "conditional" combination lemma
m2344  "Temporal Parallelisation of the HJB Equation" doi "continuous-time linear quadratic control"
m2345  "Temporal Parallelisation of Dynamic Programming" linear quadratic control DOI
m2346  "space-time variational formulation" many body quantum equation Dupuy Ehrlacher 2026 arxiv
m2347  inverse linear quadratic optimal control free endpoint terminal maps identify cost from optimal trajectories constraint positivity finite horizon nonunique
m2348  inverse LQR problems identification cost from optimal feedback finite time optimal input state trajectories Zhang prior non-uniqueness
m2349  "conditional value functions" "linear quadratic" inverse control kernel factorization composition realizability sarkka Gaussian transitions
m2350  "transfer matrices" composition positive quadratic variational inverse boundary problem Dirichlet-to-Neumann diagonalizable positive spectrum endpoint realizability
m2351  "rank one" product compatibility transfer function memory kernel waveguide cascade transmission through hidden modes determinant witnesses inverse optimal control
m2352  "rank" optical network memory dimension witness transmission probability sequential prepare-and-measure hidden dimension matrix of probabilities
m2353  tests for non-Markovianity "determinant" volume "prepare" measurement sequences dimension witness qubit gates transfer linear optics
m2354  "conditional value" temporal parallelization "positive" optical inverse linear-quadratic control matched maps inverse problem composition
m2355  "product of two" positive definite semidefinite matrices diagonalizable positive real eigenvalues factorization theorem Ballantine
m2356  rank-one tests bilinear product vanishing tetrad constraints matrix marginal models latent variable prior optical transmission hidden mode
m2357  coupled mode directional coupler transmission power ratio cos squared single photon waveguide formula integrated optics transfer matrix
m2358  "Testing the context-independence of quantum gates" DOI Veitia 2019
m2359  "Inverse optimal control problem in the non autonomous linear-quadratic case" DOI Maslovskaya Jean
m2360  "Robust Characterization of Integrated Photonics Directional Couplers" DOI
m2361  "Temporal parallelization" "inverse" conditional dynamic programming cumulative recent 2026 LQT optimal control associative scans endpoint transmission
m2362  "directional couplers" "minimum" linear quadratic variational wave propagation rank-one optical transfer ratios transmission cascade determinant
m2363  linear quadratic optimal control general action reconstruction from terminal input output maps cost determinant Schur complement positive action optical quantum
m2364  optical waveguide networks unobserved mode rank 1 test tetrad composition matrix transition probabilities multiport systems rank witness exits
~~~
