# 73O · Can a single launch test an outside route record even with a drifting reference?

1 January 2027 UTC · [Source ff8dc909](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ff8dc90983e4cf2c63721a513f7fd25dc704135a) · [Plan](../RESEARCH_PLAN.md)

## Small claim and originality

Replace the independent launch pair in [73N](routecopy.md) by a separate path R that bypasses the device. Send at most one excitation in total. On different trials compare one selected port against R with one calibrated coupler, or read the route while an outside observer commits to a guess. Look for a linear bound on the **unconditional** probability that a signal route occurs and is guessed correctly. Allow unknown internal modes, an arbitrary entangled reference and changes between rounds. Check which kind of compromised reference invalidates the test. Look for analytic equality cases and whether choices of couplers can recover the 73N ceiling.

* [Xiong and Wu, Eqs. (14–17)](https://arxiv.org/pdf/1801.06031#page=4), [J. Phys. A](https://doi.org/10.1088/1751-8121/aac979) relate geometric coherence and path discrimination. [Lü, §4 and Eqs. (38–39)](https://doi.org/10.1088/1367-2630/ae0824), New J. Phys. (2025), extends the identity to arbitrary Gram matrices. The apparatus here gives a few interference probabilities, with the bypass excluded from the reward. See also [Melo et al.](https://doi.org/10.1088/1367-2630/aeac7b) for symmetric markers, uniform routes and entropic measures, and [Acalapati, Theorem 1](https://arxiv.org/pdf/2607.18732#page=6), preprint, for a predictability bound from coherence.
* [Zhang et al., Eqs. (5–6) and worked example p. 3](https://arxiv.org/pdf/1707.02966#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.120.170501), give the general method of optimizing a coherence bound from partial observations. Compare [69B](routeguess.md), where a resolvent bounds whole-word guesses on a different network. Retain that technique as prior work. Here the links join each signal path to a single bypass. Test whether completing squares yields an explicit choice of link strengths for unequal paths.
* [Jacques et al.](https://arxiv.org/pdf/quant-ph/0610241#page=1), [Science](https://doi.org/10.1126/science.1136303), implement delayed interferometer choices. For nonstationary statistics use the elementary product of bounded one-step factors. Compare [Waudby-Smith and Ramdas, Proposition 2](https://arxiv.org/pdf/2010.09686#page=13), [JRSS B](https://doi.org/10.1093/jrsssb/qkad009). Here we test a one-sided conditional mean inequality.
* Screened single- and multi-path complementarity, partial coherence, visibility and state discrimination, following both precursors and later work. Some journal results checked via indexed excerpts only including Lü. No novelty claim.

## Register before testing

One excitation split equally in probability between R and a device with 70/30 signal intensities. The selected coupler tests the normalized difference of port i and $k_i$ times R, $k_i^2=.70,.30$. Other paths stay untouched. Use price $\lambda=.85$ on the bypass, and find the smallest nonnegative individual weights on dark-port events sufficient for a universal linear ceiling. Check the zero-leakage limit. Do not assume detector efficiencies or input stability to be exact in the statistical design.

Compare the ordinary trace rule with a direct physical coupler, a matrix inequality for each guess, a scalar constrained optimum and explicit equality preparations. Test random complex modes, reference phases, losses to an unscored sector, the fresh and reused signs of 73N, and arbitrary tags. Hold out three ports .60/.30/.10 and the 73N asymmetric overlaps .95/.70/.40. Test whether a matched set of couplers attains the 73N bound in the interior. Change one weight downwards. Let the device know the choice prematurely as a broken control. Tolerance $10^{-8}$, seed 73015.

Use a fresh private choice after preparation on every round. Choose direct readout with probability .25. Divide .75 among the two couplers in proportion to the derived weights. Score correct active guesses positively and bypass or dark counts negatively using inverse setting probabilities. Keep all trials. Require a conditional systematic allowance of .005 in expected score, to be justified independently in a real experiment. Reject the joint preparation and readout conditions at .001 if the product of one plus .018 times (score minus allowance) reaches 1,000. Run 5,000 diagnostic and 200,000 primary trials per design, with at least one changing source. Check frequencies to five standard errors plus .0001. Compute sufficient power against a device that marks both routes perfectly only on direct trials and produces a perfectly aligned wave on interference trials. The latter is a timing failure, not a new physical law. Treat all other variants as diagnostics. Compare with ordinary coherent classical waves and a specified quantum reader.

## Search log

~~~text
"which-path" "reference" arm three-path distinguishability interference local pairs external memory guessing probability visibility
multipath interferometer "path information" "guessing probability" general weights interferometric distinguishability minimum error discrimination tight duality
wave particle duality distinguishability tight relation arbitrary prior unequal path probability guessing game many paths visibility arXiv 2026
site:arxiv.org path guess quantum randomness coherence "guessing probability" single observable coherence witness pure mixed state arbitrary priors
site:arxiv.org predictability "reference" path interferometer random number generator measurement delayed choice external distinguishability coherence multi modes
site:arxiv.org random number generation from quantum coherence single measurement witness min entropy measurement trusted coherence witnesses semidefinite program
site:arxiv.org source independent quantum randomness coherence witness multiple settings generation min entropy qudit noisy attacks security
star graph optical path coherence measurements "guessing probability" "min-entropy" min error distinguishability source independent
"path guessing" "coherence" "guessing probability" multiple path known prior markers visibility trace bound Bagan measure unknown paths
site:arxiv.org multiple path duality guess path ancilla bound success probability visibility asymmetric interferometers guessing reference beam
"geometric coherence" "path distinguishability" measurement overlap phase reference bound arxiv arbitrary priors fidelity guess
"Coherence of assistance" upper bound geometric coherence detectable witness partial information SDP measurement lower bound geometric coherence
site:arxiv.org "geometric coherence" "witness" Legendre transformation estimate from experimental data lower bounds
site:arxiv.org "which-path" "reference beam" path distinguishability three-state visibility measurements imperfect environment mixed states wave particle duality inequalities visibility
path population coherence optimal discrimination marker minimum error multipath arbitrary priors "geometric coherence" general weight density matrix quantum coherence
site:arxiv.org "coherence" "incomplete" density matrix nearest neighbor bounds geometric coherence minimum coherent witness entanglement partial data interferometry
site:arxiv.org minimization path knowledge "star" graph minimum error multipath fringe interference one external reference visibility degree of mutual coherence
photonic interference three modes visibility measurements partial tomography projection coherence experimental lower bound interference which path arbitrary prior
site:arxiv.org "coherence" lower bound "partial" measurements coherence of a state geometric coherence experimental observables measurements diagonal information
"Geometric coherence and path distinguishability" path knowledge Eq 2025 Bagan inequalities detector states site:arxiv.org
"geometric coherence and path distinguishability" 2025 2026 minimum error inequality correction Xiong Wu equation
"Estimating" geometric coherence quantitative coherence measurements incomplete data Legendre witness bounds lower geometric coherence few observables
"Estimating the geometric measure" lower bounds coherence measurements optimal witness states wave geometry entropy few data fidelity graph diagonal
"Quantifying coherence" incomplete measurement results lower bound arbitrary observable Legendre arxiv
"which-path" "null" "interference" experiment dark port path distinguishability unbalanced interferometer visibility Arm interference record probabilities
"dark port" path knowledge multi path interferometer saturation path full visibility projection dark ports weak path records quantitative duality witness
"reference path" "multipath" visibility coherence inequality interference contrast all neighboring density matrix bounds multiple paths optical
"Englert" "zero" visibility "dark port" three-path interferometer unambiguous path detector predictability probabilities
"Estimating Coherence Measures from Limited Experimental Data Available" arxiv geometric coherence observable theorem PRL 2018 article pdf
"geometric coherence and path distinguishability" Lu Theorem Eq (2025) guessing probability multipath detector relation Eq. geometric
site:arxiv.org coherence measurement "limited experimental" available lower bound geometric measures coherence observable estimation
site:arxiv.org quantum optical single photons early choice delayed choice reference three path interferometry visibility which path information weak marker experimental tests
"test martingales" conditional mean bounded negative alternative supermartingale Hoeffding betting predictable sequence scientific testing Ville inequality probability
site:arxiv.org "betting" bounded random variables conditional mean drift martingale testing cumulative null mean betting bounds Waudby-Smith Ramdas
site:arxiv.org nulling interferometry unbalanced dark port reference field path distinguishability leakage which way information inequality
~~~
