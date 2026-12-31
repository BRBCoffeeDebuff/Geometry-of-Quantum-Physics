# 39H · Random pairs of unequal detectors

29 December 2026 UTC · [Source 396a53e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/396a53e2ec8060ba953e220654962dafaec816f4) · [Earlier source test](reference.md)

## Small claim

Send the two outputs of a fixed balanced splitter to two distinct receivers chosen uniformly after preparation from $m$ possible stations. Do pairwise records of a coherent mixture with arbitrary separate, stable local responses have to fit one joint distribution of $m$ binary variables? Can a photon violate the resulting two-term inclusion-exclusion bound? No number monitor or reference rate enters the score. Route the two halves, never split the pulse into $m$ faint pieces.

## Prior work checked first

* [Grangier, Roger and Aspect, Europhys. Lett. 1 (1986)](https://doi.org/10.1209/0295-5075/1/4/004), [Eq. (7), Fig. 2, pp. 175–177](https://courses.physics.illinois.edu/phys513/sp2016/reading/week1/GrangierSinglePhoton1986.pdf#page=3), already demonstrated photon anticorrelation. Their best reported parameter was $0.18\pm0.06$ versus a classical lower limit of one. That comparison uses conventional detection of the split intensity. See also the [prior screen on joint records](joint-protocol.md).
* [Sperling et al., PRL 118 (2017)](https://doi.org/10.1103/PhysRevLett.118.163602), [Eq. (1) and preceding paragraph](https://arxiv.org/pdf/1701.07640#page=2), use balanced multiplexing and identical detectors, with asymmetry treated as a systematic error. [Bohmann et al., PR Research 1 (2019)](https://doi.org/10.1103/PhysRevResearch.1.033178), [Eq. (4) and Appendix, pp. 5–6](https://arxiv.org/pdf/1905.12645#page=5), allow unequal arms when the no-click probabilities are monotone in the same direction. Both are stronger two-arm options when their respective premises hold. [Fiurášek, preprint](https://arxiv.org/pdf/2610.03040#page=2), Eqs. (2)–(4), studies estimation from a multiplexed response with efficiency assumptions.
* [Kunjwal, PRA 91 (2015)](https://doi.org/10.1103/PhysRevA.91.022108), [Theorem 1, p. 3](https://arxiv.org/pdf/1410.7760#page=3), already proves equivalence between a common joint distribution and a factorizable context-independent model for compatible subsets. [Degree-two Bonferroni inequality, e.g. Lázaro et al., IEEE Transactions on Information Theory (2021), Eq. (3)](https://arxiv.org/pdf/1809.01515#page=3) is exactly the probability inequality to try. Both are prior mathematics. Check whether physical switching justifies that extension for coherent light, and how tight it is when response curves need not match or be monotone. Do not claim a Bell or general contextuality test from this arrangement.
* Searched optical, statistical and foundations terminology in indexed work, followed references and later articles where accessible. Query n10065 failed in the index, repeated with related terms in n10069 and n10075–76. No priority claim for the switching arrangement.

## Freeze before deriving

* Use one input and vacuum, independent phase scrambles in the two output modes, equal delivery to each station whichever port and partner are used, local fresh meters without shared event vetoes. Permit arbitrary coherent mixtures for the input and unrelated binary responses. For the photon prediction use the matched receiver of [39F](poisson-proof.md) at each station. The one-photon response is already known. Record both bits for every launch, including neither and both. Gate by launch ID.
* Primary $m=6$. Score each trial by half the total number of clicks less $(m-1)/2$ times the double-click bit. Compare to the limit from Bonferroni and to a matched two-detector covariance test using half the total less twice the double bit. Use midpoint, adverse score bias 0.01 per hypothesis, sum of one-sided risks 0.01. Only the six-station rule is primary. Report efficiency, dark, extra-photon and timing sensitivity separately. No new apparatus data.
* Verify by explicit deterministic patterns and an independent joint-extension feasibility calculation for $m=2,\ldots,8$, holding out 5 and 8. Compare exact splitter propagation and number allocation on inputs through two, tolerance $10^{-10}$. Try a nonmonotone detector, port mismatch, partner-dependent suppression, missing events, and an actual $m$-way splitter. If the same statistics arise with ordinary intensities, keep the counterexample. Assess if the unbounded coherent model approximates any extendible pair table. Separate a statement about a common list of potential responses from a physical claim about actual records.

## Search ledger

~~~text
n10056  optical nonclassicality uncalibrated mismatched arbitrary detectors split beam switch different pairs detectors same source anticorrelation contextuality joint probability extension exclusivity graph
n10057  detector agnostic optical nonclassicality bound Hanbury Brown Twiss unequal detectors arbitrary responses monotonicity anticorrelation quantum optics
n10058  nonclassicality coherent mixture inequalities pairwise single photon multiplexing unknown different detectors classical bound arbitrary response asymmetric weak measurement Bohmann Sperling
n10059  Bell Wigner inequalities Boole noncontextuality single photon beam splitter random routing two detectors pairs single photon classical wave input classical bound correlation polytope
n10060  "nonclassical light" "detectors" detector-independent anticorrelations click detectors mismatched non-monotonic splitters classical source inequalities 2026
n10061  "nonclassical" "classical" light witnesses unknown detector arbitrary response anticorrelations detector agnostic single photon beamsplitter classical optical coherence violates linear inequality unbalanced detectors 2026
n10062  Boole correlation polytope sum singleton probabilities minus all pair joint probabilities less than 1 Bonferroni inequality cut polytope clique inequality correlation measurements
n10063  "photon" splitter routing contextuality "pairwise" anticorrelations single-photon exclusivity pair switching classical fields randomized pair optical nonclassicality
n10064  "single photon" anticorrelation experiment Grangier Roger Aspect 1986 Eq 1 alpha detectors beamsplitter detector-independent verification Bohmann assumptions monotonicity
n10065  Bonferroni inequalities second order probability lower bound union sum pairwise intersections exact equation Bonferroni 1936 Fréchet probability inequalities optimal Dawson Sankoff
n10066  "pairwise" quantum optics nonclassicality unknown non-monotonic detector response single photon joint extension Bonferroni inequalities click anticorrelation fields beam splitter unknown devices multiple setups
n10067  classical wave nonclassical single photon unknown detectors light split no-click correlations anticoincidence identical detector monotonicity independent of calibration 2026 unequal response violating
n10068  exclusivity graphs inequalities Boole probabilistic models noncontextual measurements joint distributions pairwise anticorrelation generalized Specker scenario graph complete all pairs outcomes classical bound
n10069  Bonferroni inequality lower bound union probability 2 second order sum pairwise intersections paper Yang Alajaji Takahara survey eq. Dawson Sankoff
n10070  Kunjwal general Specker scenario pairwise compatible all pairs anti correlation inequality graph n-cycle classical joint probability bound noncontextuality binary outcomes
n10071  the clique inequality Boolean quadric polytope Padberg set sum xi - sum xij <= 1 valid inequality reference
n10072  quantum optical photons anticoincidences tests single-photon beam splitter incoherent wave detectors nonmonotonic response joint distribution classical graph click measurements
n10073  "Fine's theorem, noncontextuality" arxiv 3 joint distributions Specker equation Kunjwal
n10074  site:arxiv.org "Borromean" "Specker" n boxes pairwise compatible joint distribution inequalities exclusivity all pairs
n10075  site:edu Bonferroni inequalities second order union intersections theorem 2 probability second inclusion exclusion for union lecture 2
n10076  site:arxiv.org Bonferroni inequality second order partial sum probability union lower bound sum of pairs inclusion exclusion notation
n10077  site:arxiv.org optical nonclassicality "detector" multiplexing arbitrary response click detector monotone and balanced phase response interference Bohmann 2026
~~~
