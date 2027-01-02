# 89B · How many waits and how much time does an exact optical vacuum comparison need?

2 January 2027 UTC · [Source 518e52a6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/518e52a6c16c558021a59b55feb69a88d365f5df) · [Plan](../RESEARCH_PLAN.md)

## Comparison before calculation

Take [89A](delaylift.md), compare the two orders coherently, and set $\theta=\Omega t$. A sector with occupation n warns with probability $(1-\cos n\theta)/2$. Draw one delay independently for each launch from a positive probability law, with the same unweighted minus-event readout for every delay. Do not allow a programmable phase for each n. Ask for the shortest maximum delay giving exactly half the occupied weight on every state, with or without an independently established upper bound M on n. Then distinguish the fewest settings for exact calibration, the fewest for at least one half sensitivity, and the best worst-case sensitivity at bounded M. Count delay zero as a setting. Compare with a direct number phase and with measuring only the mean occupation. A digital menu can alias a signal outside the calibrated range.

## Prior results

* [Gilbert and Smyth, J. London Math. Soc. 62 (2000), 489–504](https://doi.org/10.1112/S0024610700001216) solve the zero-mean cosine sign-interval problem, including a version with nonnegative coefficients. Their Corollary 1 is restated as [Adamaszek et al., Theorem 5.6](https://arxiv.org/pdf/1410.4336#page=8), [Discrete Comput. Geom.](https://doi.org/10.1007/s00454-016-9803-5). Strict positivity on any arc shorter than the stated limit separates the zero moment vector. Credit the exact-half time obstruction to that result. Full original article access was limited to metadata and abstract. [31F](../Retention/menu-proof.md) already uses the related end-arc problem for **integer ticks** against a continuous range of errors.
* [NIST DLMF §3.5(v)](https://dlmf.nist.gov/3.5#E22) gives Gauss–Chebyshev quadrature. [Peherstorfer, preprint Theorem 3.1](https://arxiv.org/pdf/1001.2451#page=7) treats positive trigonometric quadrature. [Lasserre, Theorem 3.3](https://arxiv.org/pdf/1011.0138#page=5), [Proc. AMS](https://doi.org/10.1090/S0002-9939-2011-10865-7), bounds support from moments. Folded roots of unity, moment matrices and the nonnegative Fejér kernel are established tools.
* [Rankin, 1955](https://doi.org/10.1017/S2040618500033219), as summarized in [Bodmann and King, §2 before (2.1)–(2.2)](https://arxiv.org/pdf/1811.11513#page=6), [published](https://doi.org/10.1112/jlms.12276), gives the simplex and orthoplex bounds on spherical codes. We ask how those constraints appear in the control menu, including integer rounding.
* [Randomized dephasing, Theorem 1](https://arxiv.org/pdf/0903.1652#page=3), arXiv version, uses characteristic functions of random times. [Selective number phases, Fig. 1 and definitions on p. 2](https://arxiv.org/pdf/1503.01496#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.115.137002), allow much more control. The displacement phase itself is prior work in [89A's screen](delaylift-protocol.md).
* Searched the optical, moment, support, spherical packing, trigonometric extremum, and time-randomization literatures, including subsequent citations. Public results only. Treat equivalent mathematics as prior. No priority claim.

## Registered checks

Compare direct propagation in the two branches against exact bounds and an independent linear program on commensurate grids. Check both parities, unit occupation, small M, larger held-out M including 7 and 16, the zero-delay convention, errors up to the last sector, the first failure beyond the cap, and a deliberately correlated setting. Require propagation errors below $10^{-9}$ and linear optimization discrepancies below $10^{-7}$ on grids that contain the proposed optimal settings. Separate a guaranteed warning from an estimator of weight, and cap error from calibration error. The deadline for exact calibration need not apply to a mere lower guarantee.

## Search log

~~~text
shortest interval measure first n nonpositive cosine coefficients largest angle positive linear combination cos kt negative Fourier moments extremal arc
nonpositive Fourier cosine coefficients probability on arc first n negative trigonometric moments minimal support length trigonometric polynomial positive coefficients zeros
site:arxiv.org "cosine polynomials" positive coefficients first zero longest interval nonnegative cos frequencies 1 to n all positive coefficients
site:arxiv.org trigonometric polynomial with nonnegative coefficients cosine polynomial longest interval of positivity mean zero frequencies gap
site:arxiv.org trigonometric polynomials longest zero free interval cos harmonics 1 to n Gilbert Smyth maximum nonnegative interval
"nonnegative cosine polynomial" longest first interval frequencies 1 through n sign change positive coefficients harmonics first zero
site:arxiv.org trigonometric polynomial with vanishing constant term maximal interval nonnegative positive coefficients cosine zeros first extremal gap
site:arxiv.org trigonometric moments supported arc measure first n vanish roots shortest interval quadrature Szego Chebyshev moment bounds
site:arxiv.org maximum gap circular t-design positive weights trig moments quadrature arc circle largest gap Fourier coefficients t designs
site:arxiv.org Chebyshev Gauss Radau quadrature minimax cosine moments first n vanish interval endpoint equal weights
site:arxiv.org Toeplitz truncated trigonometric moments interval positive arc smallest radius roots of unity Vandermonde constrained moment
site:arxiv.org positive measure support arc first n vanishing Fourier coefficients best gap zero coefficients trigonometric quadrature Gauss
site:arxiv.org "power sums" minimum real part maximal Turan nonpositive weighted complex numbers cosine moments positive measures roots unity
site:arxiv.org extremal problem nonpositive Fourier coefficients measures compact support arc probability cosine n minimal greatest angle Delsarte
site:arxiv.org Fejer kernel negative coefficients sum first n cosine moments nonpositive measure minimal support cardinality spherical codes
site:arxiv.org optimal photon number vacuum projection controlled phase delay quantum nondemolition parity measurement dephasing phase randomization discrete number cutoff
site:arxiv.org vacuum projection phase estimation Chebyshev discrimination photon number selective phase kick cavity ancilla random phase pulses uniform finite
site:arxiv.org optimal delay menu time frequency commutation number measurement random photonic phase shift vacuum detection finite Fourier analyzer
site:arxiv.org time optimization Fourier filter vacuum test Hamiltonian ground state verification one ancilla random evolution real amplitudes finite spectrum randomized time
site:arxiv.org phase randomization eigenpath traversal shortest distribution Fourier transform zero discrete frequencies exact phase estimation known gap phase kickback quantum
"Gilbert" "Smyth" cosine polynomials non-negative coefficients n odd even pdf longest positive interval Smyth theorem
"non-negative coefficients" "cosine polynomials" Gilbert Smyth longest interval positive exact n pi n+2 Dimitrov
"zero-mean cosine polynomials" gilbert smyth "non-negative coefficients" pi/2 Edinburgh theorem proof odd n even n interval
"zero mean cosine polynomials" "positive coefficients" Gilbert Smyth longest intervals Dirichlet kernel Fejer elementary proof n+2
"Gilbert" "Smyth" extremal polynomials longest interval nonnegative coefficients sine discrete Fourier Chebyshev 2000 Kozma Oravecz generalization
site:arxiv.org "Smyth" "Gilbert" cosine polynomial nonnegative maximal coefficients Delsarte non positive greatest zero extension 2026
site:arxiv.org "the first sign change" positive coefficients cosine polynomial zero mean Gilbert Smyth
"zero-mean cosine polynomials" pdf "Gilbert" math smyth 489 "longest" 2000 cosine Edinburgh download
site:dlmf.nist.gov Gauss Chebyshev quadrature 3.5 roots Christoffel weights Gauss exact polynomial interval
site:arxiv.org trigonometric quadrature formula maximal gap nodes Szego positivity lengths interval moment support circle Peherstorfer
site:arxiv.org bounds orthogonal polynomials zeros trigonometric quadrature largest gap zeros unit circle support moment first coefficients
site:arxiv.org "non-positive" "cosine polynomial" Gilbert Smyth Logans Delsarte interval negative coefficients bound even
site:arxiv.org Turan power sums real parts negative first n Fejer weights roots of unity optimal maximum real part inequality Newman
site:arxiv.org cycle power cosines minimum maximum over probability measures weighted average first n cos nt Fejer number positive cosine terms n=3
site:arxiv.org "orthoplex" Rankin upper bound s=0 spherical code negative scalar products 2d kissing orthant obtuse angles equality
site:arxiv.org "nonpositive" "Fourier coefficients" measure finite number probability circle atoms constant plane trigonometric systems negative harmonic moments
Gaussian quadrature Chebyshev mass point at 1 Uvarov transformation negative mass Gauss-Radau quadrature largest root Christoffel optimal support moment extremal
"negative mass" Uvarov Chebyshev polynomials Gauss quadrature Chebyshev measure adding mass point 1 closed form
site:arxiv.org minimum support interval given truncated moments sharp bound extreme eigenvalue positive measures Lasserre Hankel matrices endpoints
site:arxiv.org Toeplitz moments lower bound length support unit circle uniform vanishing first coefficients arc positive weights quadrature roots finite
site:arxiv.org photon vacuum probability random phase rotation phase estimation weighted roots of unity optimal minimax ancillary comparison dephasing finite subspace
site:arxiv.org Rankin spherical codes 2d equality orthoplex bound nonpositive inner products proof orthogonal vectors orthoplex bound theorem
site:arxiv.org optimal finite set rotations energy cost quantum Zeno eigenstate filtering expected runtime cosine moments phase estimation weights uniform randomized evolution photon number cutoff
site:arxiv.org best trig polynomial problem Gilbert Smyth nonnegative coefficients first crossing positive theta proof citation Problem open
site:arxiv.org number projection branching photon Fock state modulo quantum phase measurement ancilla select vacuum photon number cutoff Ramsey phase rotations cavity controlled number dependent phase exact
"Fejér" real parts power sums lower bound -1/n cosine measure minimum maximum cosines roots of unity
site:arxiv.org Toeplitz positive-definite sequence Fourier moment c1=...=cn optimal rank nonpositive coefficients orthoplex bounds
site:arxiv.org "Szegő" quadrature gap zeros equal measure Chebyshev canonical representations endpoints prescribed Markov Krein moment space expectation minimization
"Rankin" "closest packing" spherical caps 1955 DOI theorem 2d right angle sphere orthoplex 2n
"orthoplex bound" "Rankin" spherical code 2n n+1 angle 90 equality sets proof theorem pi/2
site:arxiv.org Rankin's "orthoplex bound" at most 2d spherical codes antipodal equality pi/2 distance proof
site:arxiv.org Fejer kernel cosine moments non-positive all coefficients measure support gaps circle positive measure sign uncertainty Carathéodory Fejer Delsarte
"Bounding the support of a measure from its marginal moments" DOI theorem 3.3 Lasserre
site:arxiv.org photon-number resolving detector randomized Ramsey ancilla number state superpositions phase binary measurement photon numbers projection modular quantum optical
site:arxiv.org eigenpath traversal phase randomization Hamiltonian exact zero Fourier transform integer spectrum first gap Boixo Knill Somma
~~~
