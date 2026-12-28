# 27S · Can a two-path reference supply the statistical angle bound?

28 December 2026 UTC · [Starting point 99dd61e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/99dd61e19595b85399cfd518b7a1a8dd15e63c2e) · [What the premise does](gain-proof.md)

## Claim and closest results

Given two conditional meter laws and a balanced binary reference with one measured interference contrast, check when a single joint table can explain both choices of reference axis with a common meter marginal and a disk of allowed conditional reference biases. Compare this requirement with the affinity bound in 27P–R. Determine whether checking each binary grouping separately suffices, including for an entire family of normal shifts. No quantum effects on the meter are supplied.

* [Korotkov, PRB (2008), Eqs. (10)–(11) and the paragraph following](https://doi.org/10.1103/PhysRevB.78.174512), [preprint](https://arxiv.org/pdf/0806.3614#page=4), is especially close. For a nondemolition binary detector, conditional positivity and Bayes give the coherence factor bounded by the sum of two square-root products. This is the same binary obstruction. [Fuchs and Caves, Open Systems & Information Dynamics (1995), Eq. (6)](https://arxiv.org/pdf/quant-ph/9604001#page=3) optimize the statistical angle over quantum measurements. [Chen and Zhu, preprint, Theorem 1](https://arxiv.org/pdf/2511.22487#page=4) study optimal measurements for fidelity. For two inputs under standard quantum theory the affinity criterion can also be read as an isometry or purification construction. Rephrasing it as a reference test is no new law.
* [Englert and Bergou (2000)](https://doi.org/10.1016/S0030-4018(99)00718-X) discuss quantitative erasure. See [conditional erasure, PRA (2002)](https://doi.org/10.1103/PhysRevA.66.062107), [postselection (2016)](https://doi.org/10.1038/srep19944), [transmon test (2021)](https://doi.org/10.1103/PhysRevA.104.032223), [delayed-choice circuits (2023)](https://doi.org/10.1007/s11128-023-04214-8), and [Siddiqui (2026), preprint](https://arxiv.org/abs/2611.02679). Compare [26T](../Fields/steering-proof.md) and [27Q](intersect-protocol.md) on conditional preparation. Postselection can change which sample supplied each bias. Record every outcome.
* [Chamberland and Veeravalli, IEEE TSP (2003), §III A, Lemma 2 Eq. (25), Theorem 2](https://doi.org/10.1109/TSP.2002.806982) give the centered Gaussian sign coefficient and a distributed detection result with a total communication budget. [Tarighati and Jaldén, IEEE TSP (2016)](https://doi.org/10.1109/TSP.2016.2551691) extend the rate comparisons. [Kipnis and Duchi, preprint, Lemmas 7–8, Eqs. (17)–(18)](https://arxiv.org/pdf/1708.00952#page=5) give the sharp one-bit local Fisher constant $2/\pi$ and the probit weight monotonicity. [Pólya (1949), (1.5), DLMF 7.8.8](https://dlmf.nist.gov/7.8.E8) supplies the global error-function bound. [Communication-constrained testing, preprint, Theorem 3.2 and Corollary 3.4](https://arxiv.org/pdf/2206.02765#page=9) studies preservation of Hellinger distance through finite threshold channels. Treat binary Gaussian optimization and these bounds as prior mathematics.
* [Lax (2026), Theorems 2–3](https://arxiv.org/pdf/2604.27339#page=9) assumes the angle bound for an ideal finite projective meter. The issue here is the operational price of that bound for a continuous meter. The conditional disk is itself a strong constraint. An equivalent reformulation alone cannot provide an origin for the premise.

Searches covered conditional erasure, postselection, qubit dephasing and detector efficiency, fidelity, communication constraints, Gaussian threshold quantization and probability reconstruction. Followed the Gaussian comparison back to the 2003 source and forward to rate balancing and low-bit inference. Some articles including the postselection paper were accessible only as abstracts or search text. No exhaustive priority or citation coverage. Test the particular all-pairs versus common-table comparison as a synthesis.

## Fixed design

1. Work first with complete reference signs and complete meter records (including any meter misses). Assume the two conditional laws on the path axis equal the directly prepared laws, with equal path frequencies. Require the same marginal under recombination. For each group of records require the two conditional signed biases to be in a unit disk. Test necessity and sufficiency given **only the unconditional** aligned interference bias on recombination. Audit which laws are merely possible for each pair separately, which measured joint tables fail and which probability assumptions have moved to the reference.
2. Compare input overlaps $e^{-(y-z)^2/8}$ to candidate real laws $\mathcal N(y,\sigma^2)$ for every pair. Check every common binary randomized processing separately against one complete reading. Seek a sharp noise cutoff for each. For a controlled broken model set $\sigma=0.8$, centers $\pm0.56$ and bins separated at $\pm0.5$ in input units. Test whether three cells suffice to expose a contradiction. Use held-out $\sigma=0.75,0.9,1,1.1$ and half-separations $0.1,1,2$. Compare analytic thresholds with numerical optimization, arbitrary events on a small grid and linear programming of conditional signed masses. Target $10^{-9}$ on well-resolved probabilities. Preserve failed cases.
3. Preselect one linear upper bound on the affinity by tangent coefficients $(0.4,1,2.5)$ multiplying the left pulse probabilities from left to right, reciprocal coefficients on the right pulse, all divided by two. Give the missed meter bin coefficient 1 for both. Compare with measured recombination sign. Use an independent meter erasure of 0.02 for the primary synthetic comparison. Also check 0, 0.10 and 0.25. Preserve a separate missed-reference control, report all counts and the worst-case treatment. Calibrate a total adverse bias of 0.004 on the contrast difference per model. Use independent samples, seed 271900, 200,000 launches per reference choice plus a half-sample check. One fixed upper-tail test, 1% size and 95% power. The narrow-noise model should preserve the meter marginal on both choices, so simple marginal signalling cannot supply the answer. Check a normal quantum meter with the same inputs and a no-signalling table without a disk. No fundamental experimental anomaly is presumed.

## Search log

~~~text
m3283  conditional path distinguishability visibility quantum eraser duality postselection subensembles Bhattacharyya coefficient post selected Englert Bergou
m3284  "visibility" "Bhattacharyya" which path information detection quantum interferometer path probability distributions conditional fidelity inequality quantum eraser
m3285  "visibility" "Bhattacharyya coefficient" which-way information complementary measurement quantum states fidelity Mach Zehnder
m3286  "visibility" "predictability" "postselection" Englert averaging subensembles complementarity delayed choice joint probabilities path visibility quantum detector
m3287  complementarity which way measurements "average visibility" postselected quantum erasure fringe predictability Englert Bergou 2000 bounds
m3288  quantum erasure conditioned subensemble path information tradeoff optimal measurement probabilities conditional path amplitudes eraser complementarity all detectors measurement
m3289  "quantum eraser" "duality" "Bhattacharyya" interferometric complementarity "fidelity" joint probability
m3290  Fuchs Caves fidelity interferometric interpretation overlaps squared root probability visibility fringe optimal measurement 2026
m3291  "Born rule" duality relation path visibility predictability wave particle geometric inequality reconstruction no signalling two path distinguishability measurement measurement fidelity contraction
m3292  "Born rule" interference visibility path distinguishability conditional two slit derive complementarity wave particle duality fringe 2026
m3293  "nonexpansion" "Born rule" statistical distance operational derivation two path interference amplitude bound Lax
m3294  "Born rule" "nonexpansiveness" metric statistical overlap Hellinger A. Lax origin operational probabilities fidelity contraction projective geometry 2026
m3295  no signalling conditional quantum steering assemblages interferometer visibility which way information unrestricted theories fringe detector Bell steering quantum correlations martingale
m3296  derive quantum statistics from two-level reference conditional qubit states Born rule full steering measurements positive effects prepare superpositions no signalling
m3297  theorem conditional qubit assemblage positivity coherent control quantum probability derivation outcome rule qubit reference remote interference relative state density matrix purification probability Born assumption
m3298  "visibility" "affinity" distinguishability optimal interference path detector measures affinity fidelity trace norm 2026
m3299  "Quantitative quantum erasure" Englert Bergou visibility average postselection 2026 followup conditional erasure probability tag
m3300  "Quantum erasure" Englert Bergou inequalities coherence visibility "postselection" fair sampling duality Leach Bolduc subensemble equation
m3301  "which way" "fidelity" Englert distinguishability optimal generalized measurements fidelity visibility inequality coefficient detector states Banaszek path information
m3302  "visibility" "measurement" distinguishability overlap "Bhattacharyya" coherence detector distributions quantitative wave particle duality quantum erasure inequality
m3303  "classical fidelity" "visibility" measurement distribution interference complementarity path distinguishability square root pointer probabilities Englert textbook
m3304  "visibility" "predictability" "post-selection" "duality" quantum eraser fair sampling subensemble 2014 2026
m3305  "Born rule" control qubit ancilla probability measurement qubit reference derive POVM Born rule no signalling pure superposition pair mixed ensemble all dimensions 2026
m3306  "fidelity" "Born rule" "visibility" two-slit interferometer derivation Born rule from interferometric consistency reconstruction probability superposition
m3307  one trusted qubit all quantum measurements derive Born rule from no signaling independent steering postselection POVM preparation qubit conditional assemblies bipartite remote state
m3308  "Born rule" derivation ensemble equivalence ancillary qubit no signalling parallelogram law contextual expectation Fuchs Masanes Galley 2026 coherent control ancilla qubit
m3309  "Born rule" "parallelogram law" ancilla no signalling Hughston steering derivation Busch qubit projections arbitrary POVM quadratic form consistency
m3310  derive Hilbert norm squared probability rule "complementarity" "visibility" two level systems information principles Wootters quantum theory uncertainty circle generalized probabilistic models
m3311  preparation uncertainty dichotomic observables circle disk mutually unbiased qubit Bohr two measurements generalized probabilistic theories uncertainty circle boxworld
m3312  "quantum erasure" quantitative conditional visibility "distinguishability" individual outcomes Englert duality "visibility" 2026
m3313  "Born rule" "metric non-expansion" Gaussian probabilities finite projective measurements Lax reconstruction assumptions statistical distance reference
m3314  "fidelity" "classical" Fuchs van de Graaf minimum POVM interference Bhattacharyya coefficient for quantum measurements Fuchs Caves 1995 accessible information
m3315  joint distributions fixed binary marginals overlap positive semidefinite "fidelity" Matusita affinity two distributions compatibility purification qubit assemblage equivalent
m3316  "non-signaling" "visibility" "which-path" generalized probabilistic theories interferometry no-signalling duality wave particle complementarity quantum eraser
m3317  "uncertainty" which way visibility "postselection" derived tradeoff uncertainty relations min max entropy Coles Kaniewski Wehner conditional predictability classical measurement
m3318  "visibility" coherence postmeasurement "classical fidelity" path distributions fidelity quantum erasure joint measurement Wootters Zurek screen overlap Fuchs
m3319  quantitative dephasing "Bhattacharyya" detector readout quantum efficiency loss information dephasing QPC Clerk Girvin Stone Korotkov weak measurement fidelity
m3320  weak measurement "Bhattacharyya" qubit "dephasing" detector distributions inequality classical fidelity coherence Korotkov readout measurement efficiency
m3321  superconducting qubit readout coherence upper bound sqrt probabilities overlap distributions arbitrary outcome measurement backaction quantum efficiency Bhattacharyya
m3322  "binary" coarse graining Hellinger distance loss Fisher information gaussian location sign 2/pi best threshold likelihood ratio all binary event
m3323  optimal binary quantizer minimum Bhattacharyya coefficient Gaussian location threshold symmetry proof equal variance detection Benitz Bucklew Tarighati Jalden
m3324  "Bhattacharyya" "Gaussian" quantizer one bit optimum zero threshold binary quantization proof one bit detection Tarighati
m3325  "Bhattacharyya distance" "optimal" thresholds one-bit Gaussian mean-shift log-concavity distributed detection threshold quantizer coefficient
m3326  Fisher information "2/π" gaussian one bit quantizers distributed mean estimation Kipnis Duchi multiple thresholds information efficiency
m3327  "Bhattacharyya distance" minimum binary quantizer Gaussian distributed detection thresholds 2-bit Tarighati Jaldén likelihood ratio log concavity 2026 follow up
m3328  "visibility" "binary" "coarse graining" which path duality conditional measurements optimal resolution measurement probabilities Hellinger affinity
m3329  "fidelity" Fuchs Caves coarse-graining best binary POVM classical distributions two outcomes Bhattacharyya bound statistical distance binary weaker
m3330  coarse graining "Hellinger" optimal binary quantization likelihood ratio Fisher information distributed detection log-concave gaussian bhattacharyya followup full proof
m3331  "which-path" "visibility" information detector "dephasing" qubit classical Bhattacharyya coefficient Fuchs Caves Korotkov conditioned density matrix positivity
m3332  "dephasing" "measurement" fidelity classical qubit "overlap" efficiency arbitrary conditional distributions Korotkov 2005 fidelities formulas quantum nondemolition
m3333  "Gaussians" "threshold" Bhattacharyya coefficient "one-bit" sensor likelihood ratio detection real distributed sensor symmetric 2026
m3334  minimum number of outcomes classical fidelity measurements statistical distance distinguishability coarse graining adversarial Hellinger P Q binary channels root visibility
m3335  "subensembles" predictability visibility "postselection" fair sampling quantum eraser Bolduc 2014 arxiv
m3336  "Bhattacharyya" gaussian binary optimal threshold gaussian distributions symmetric sign "Tarighati" proof
m3337  Gaussian quantization 1-bit "Bhattacharyya" Gaussian zero threshold analytic optimal one-bit Gaussian monotonicity shifted normal cdf log concavity ratio proof hypothesis testing
m3338  "one-bit" "Bhattacharyya" optimal zero quantizer gaussian proof detection Tarighati Jaldén log-concavity threshold optimum
m3339  Gaussian errors erf inequality sharp exponential constants polar coordinates "4/π" Pólya proof Jensen
m3340  Pólya bound standard normal cdf product Gaussian error function approximation upper sharp inequality 4 pi proof polar coordinates bounds
m3341  quantization fisher information binary gaussian shift 2/pi Duchi log-concavity score bound threshold optimal arxiv estimation mean
m3342  "Bhattacharyya" Fisher information loss one bit Gaussian threshold saturation "2/pi" hypothesis testing Hellinger distance data processing constant quantizer
m3343  "Bhattacharyya" Gaussian quantizer information loss largest ratio "2/π" global relative efficiency divergence Hellinger binary channels signs thresholds
m3344  "visibility" "Bhattacharyya coefficient" "which-path" purifying optimal dephasing coefficient momentum transfers environment qubit conditional measurement 2026 all bins coarse graining
m3345  "Quantitative quantum erasure" Englert Bergou Optics Communications 2000 conditional quantum eraser visibility predictability doi
m3346  "optimal threshold" "one-bit" Gaussian shift Bhattacharyya binary symmetric log-concave Chernoff distribution Tarighati subsequent discussion 2026
m3347  "Bhattacharyya" "Tarighati" concavity binomial sensor one bit binary thm gaussian 2018 2019 2021 2025
m3348  "π" "sign" clipped Gaussian detection Chernoff information relative efficiency optimum quantizer one bit mean shift detection distributed
m3349  Gaussian threshold Hellinger distances distributions quantization sufficiency measurements binary "Bhattacharyya" root fidelity physical bounds visibility 2026
m3350  "Pólya" error function inequality square root pi standard normal CDF Polya upper bound sharp erf Chiani doi erf exponential inequality
m3351  "Polya's inequality" normal distribution erf bound "error function" exponential 1949 gaussian bound proof probability polar integration
m3352  "Pólya" "approximation" normal cumulative distribution 2/pi gaussian error bounds inequalities 1945 1949 Polya upper bound sqrt
m3353  "error function" "Pólya" exponential bounds Q function upper erf sqrt Jensen lower bound normal distribution inequality 2026
m3354  one bit quantization Gaussian mean "Bhattacharyya coefficient" decentralized detection Chamberland Veeravalli binary quantizer gaussian threshold Chernoff proof
m3355  "Quantum efficiency of binary-outcome detectors" subsequent continuous qubit readout measurement information dephasing extension multiple outcomes arxiv 2026
m3356  "probability" "Born rule" "ancilla" "qubit" deriving measurement rule interference visibility Cavendish no-signalling positivity controlled projection postulate
m3357  "Born rule" derive from complementarity quantum measurement postulates conditional states two-path "qubit" measurement non-expansion angle
~~~
