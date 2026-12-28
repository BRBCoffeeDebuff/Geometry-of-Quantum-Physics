# 27F · Can chronological order choose the event probabilities?

28 December 2026 UTC · [Source 2e910c8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2e910c895e2fa529409eddf6c147acfb92ab4405) · [Earlier three-port argument](../TemporalPaths/weights.md#first-earn-the-probabilities)

## Scope and originality check

Withdraw the law for individual arrivals used in 27C–E. Take the calibrated squared norm of a constant-carrier wave as a classical strength. Suppose one exhaustive record is made, and the probability of a record by a cut is a single function of strength so far as a fraction of a known total. What do causality, repeating the same response inside each half and a single different grouping establish? Test both exact laws and finite resolution.

* [Han and Choi, Scientific Reports 6, 22986 (2016)](https://doi.org/10.1038/srep22986), [manuscript Eqs. 1 and 10](https://arxiv.org/pdf/1307.2026), compare reversed orders in a bipartite experiment and recover additivity using conditional state assignments. A fixed local chronology has no such order equivalence. [Gill, manuscript following Eq. 5](https://arxiv.org/pdf/quant-ph/0307188#page=6), discusses Deutsch's use of powers of two and the move to general weights. We do not begin with equal chances at a symmetric split. See also the [Note 20 search](../TemporalPaths/weights-protocol.md) for earlier derivations and hidden-variable selectors. Leave Kadri's result as prior work.
* The half equations themselves are **exactly known**. [Kawamura, preprint §1, Eq. 1](https://arxiv.org/pdf/1012.5535#page=2) gives the biased binary distribution, the continuous solution and its singularity, tracing back in particular to de Rham, Rend. Sem. Mat. Torino 16 (1957) 101–113, ref. 3. [Published related study](https://doi.org/10.3792/pjaa.87.162) concerns its derivative. The [Allaart and Kawamura survey](https://arxiv.org/abs/1110.1691) covers further connections with Takagi's function. Count neither this alternative nor its uniqueness as a new mathematical discovery.
* Searched for subsequent uses of the causal and dyadic arguments, conditional splitter probabilities, biased binary measures, stability, simultaneous refinement, multiplicative CDFs and the specific fractions. No exact experimental comparison located requiring both half relations and just the three-quarters check below. A partial literature and citation search with preprints, abstracts and limited full text cannot settle priority. Even a new combination of tests would need a reason for the premises.

## Protocol before extension and simulation

1. Use ordered, disjoint time bins at a local absorber, complete lossless source of known total strength, one recorded bin per launch. Standard quantum benchmark is a single excitation in those modes measured ideally in the time-bin basis. The ordinary wave gives the bin strengths. Specify the extra detector response explicitly for classical alternatives. Preserve blank intervals and all trials. Distinguish arbitrary causal devices from devices that only use accumulated strength.
2. Write $F(x)$ for the cumulative event chance. Compare both normalized half distributions with $F$, allowing unknown $p=F(1/2)$. Test one more relation $F(9/16)=F(3/4)^2$. Try dropping each premise and treat degenerate probabilities, plateaus, atoms and a finite mesh. Bound approximate implications without assuming a density. Try to falsify sufficiency.
3. Simulate 16 equal-strength windows. Generate ordered bits with early chance 0.5 or 0.4 and separately a smooth $F(x)=x^2$ by independent thresholds. Use a distinct deterministic calculation and random, unequal windows at held-out eight-bit cuts with early chance 0.61. Seed 270600. Require exact formulas and numerical identities to within $10^{-12}$. Refine mesh separately from sampling. Include one biased detector that passes both half tests and one smooth response that passes the extra relation. Report cell probabilities and cumulative counts.
4. Three independent sets of 100,000 synthetic records with IID launches. Use simultaneous 99% Dvoretzky–Kiefer–Wolfowitz intervals across three distributions, adding 0.001 absolute systematic probability error at each cut. Reject a required equality if its empirical residual exceeds a propagated worst-case bound. Estimate sample size and power for detecting the extra-check failure at 0.4. Passing finitely many cuts cannot establish an exact law. No claim of a physical detector, spontaneous event or action unit.

## Queries

General web and scholarly index. Some search results are snippets. Equation numbers refer to linked versions.

~~~text
m2524  derive Born rule from causality temporal order measurements delayed choice measurements sequential branching no backwards signalling noncontextuality
m2525  Born rule no causal order invariance measurement time ordering causality Han Choi Hsu equal probability derivation noncontextuality
m2526  Born rule using non relativity of temporal order quantum probability law space-like separated measurements causality sequential binary experiments
m2527  derive Born rule from conditional probability survival no click time bins detection biased beam splitter splitting invariance branching quantum race
m2528  "Born rule" "time" detection times hazard Poisson survival intensity cumulative threshold quantum trajectory derivation norm squared no jump detection
m2529  "Born rule" "beam splitter" equal probability causal consistency noncontextual splitting repeated detectors derivation single photon
m2530  Gleason theorem Born rule sequential operations conditional probability tree branching consistency functional equation detector no-click time bin
m2531  "Born rule" "causality" three outcomes one device sequential measurement probability observer temporal order independence binary decision tree
m2532  time of arrival quantum mechanics first detection probability no clicks hazard cumulative probability integrated intensity power alpha photon emission efficiency law
m2533  "time-bin" "Born rule" detector arrival order causality test sequential no signaling from the future quantum optical splitting
m2534  stick breaking order independence multiplicative survival sequential choice consistency relative probabilities Luce choice axiom power functional equation
m2535  "Born rule" hazard splitting law probability tree no click nonselective measurement sequential unitary branch refinement derivation
m2536  "Born rule" "branching indifference" equal split noncontextual invariance coarse graining measurement neutrality Wallace Saunders proof
m2537  "Born rule" cumulative distribution threshold uniform cumulative intensity arrival time quantum measurement detection random threshold Born probabilities
m2538  Born rule path detectors causality order history independence law conditional conservation binary splitter bounded errors derivation experimental optical
m2539  "Born rule" "f(x/2)" functional equation binary dyadic derivation half symmetric complement
m2540  "Born rule" "dyadic" probabilities functional equation equal splitting only two binary double branches invariance conditioning
m2541  quantum Born rule from 50/50 beam splitter alone proof binary doubling outcomes self similarity probability f(1-x) noncontextual
m2542  "Born rule" "beam splitter" splitting branches binary equal probability symmetry two outcome Mandel quantum causal measurement unaltered branches
m2543  "Born rule" "functional equation" symmetry "f(1"  probability P(x/2) transformation proof
m2544  derivation of Born rule from self-similarity probability fair coin dyadic splitting amplitude no continuity entanglement measurement probabilities Schur
m2545  Hyers Ulam stability functional equations dyadic de Rham distribution function asymmetric coin biased Bernoulli binary interval functional equations uniqueness
m2546  biased coin dyadic singular distribution Lebesgue singular function de Rham bounded stability functional equation f(x/2) binary
m2547  iterated function system nonuniform dyadic fair coin quantile stability coding probabilities refinement f ax+b piecewise Lipschitz
m2548  Born rule by symmetry equiprobability binary doubling counterfactual branching weighting no continuity self-similar probability measure
m2549  born rule conditional probability sequential subspace projection non-contextuality weak multiplicativity transition probabilities f(xy) quantum
m2550  "Born rule" dyadic fractions recursive branching equal splitting "no continuity" probability rule
m2551  "equal splitting" "Born rule" probability intervals quantum dichotomic consistency unitary functional equation dyadic expansion
m2552  successive beam splitters transmission probabilities born derivation f(xy) order invariance probabilistic causality optical amplitude multiplication
m2553  "Born rule" "9/16" "3/4" branches  probabilities repeated beam splitter derivation biased coin dyadic conditional
m2554  "Born rule" "de Rham" "probability" dyadic biased singular self similar rule transformations
m2555  "Lebesgue singular function" multiplicative f(xy) functional equation 3/4 binary digits self similar probability distribution uniform
m2556  "singular function" biased binary expansion conditional distribution uniform selfsimilar multiplicative characterization Kairies de Rham
m2557  characterization uniform distribution independent binary digits biased Bernoulli self similarity conditional law smaller interval dyadic multiplicative measure
m2558  Bernoulli measure binary distribution "multiplicative" distribution 3/4 9/16 CDF conditional multiplicativity uniform functional characterization
m2559  "Born rule" scale invariance measurement coarse graining functional equation probability "conditional" P(x y) multiplicativity
m2560  Born rule derivation conditional probabilities sequential projection measurement multiplicative noncontextual product branch probability amplitude homogeneous consistency nonlinear
m2561  projection probability conditional update axiom probability of projections f(xy)=f(x)f(y) quantum born derivation probability function Deutsch sequential measurement
m2562  Gleason stability two dimensions dyadic measurement refinement binary response law robust approximate frame function error bounds Gleason
m2563  probability tree independence path neutral splitters chronological click detectors survival hazard optical time threshold cumulative intensity Born uniform latent threshold first crossing
m2564  "detection" "cumulative" "threshold" derivation Born probability time quantum wave packet photon arrival random integrated intensity uniform first passage
m2565  Lebesgue singular function Takagi derivative with respect to parameter maximum distance uniform distribution dyadic bias functional equation stability
m2566  bound Kolmogorov distance between biased Bernoulli binary expansion uniform singular function maximum derivative Takagi parameter
m2567  "Born rule" derivation from multiplicative property plus normalization sequential measurements no signalling binary order probability arbitrary weights functional equation
m2568  "At which points exactly" Kawamura singular function citing biased coins de Rham derivatives probability 2025 DOI
m2569  "no causal order" "Born rule" Han Choi 2016 citations discussion limited assumptions 2024 2025 2026
m2570  "Lebesgue's singular function" "de Rham" 1957 functional equations citation parameter derivatives differentiability DOI 2024 Kawamura
m2571  "derivation of the Born rule" invariance refinement coarse-graining "beam splitter" 2025 2026
m2572  "Born rule" conditional rescaling "9/16" unbiased binary expansion repeated half event temporal detection
m2573  "no causal order" "Born rule" Han Choi reply comments entangled projection amplitudes
~~~
