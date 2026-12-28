# 26T · Who supplies the coin?

28 December 2026 UTC · [Source 76005eb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/76005eb4e79f1261c8adaa7fcb6ad926abc55274) · [Square result](square-proof.md)

**Claim to screen.** Use one partially entangled pair source, two choices of tag basis on the left and arbitrary rotations of a fixed receiver on the right. Require both marginal laws to be independent of the distant setting. For each identified tag, suppose the conditional response at right is the same as for a specified pure preparation. Are the tag weights and path frequencies then forced, with no fair coin, swap postulate or probability formula for the tags? How much conditional mismatch can missing tags hide?

## Prior results, 28 December 2026 UTC

* [Hughston, Jozsa and Wootters, Phys. Lett. A 183, 14–18 (1993)](https://doi.org/10.1016/0375-9601(93)90880-9) classify discrete pure-state ensembles with fixed density matrix. The two equally weighted decompositions of a qubit used here are elementary instances. I could verify the abstract and bibliographic record. The source vectors will be calculated explicitly. [Cope and Osborne, Phys. Rev. A 106, 022221 (2022), Theorem 1 and Prop. 3](https://arxiv.org/pdf/2107.07614) study extremality of no-signalling collections of subnormalized quantum states. If a density matrix law is already assumed, the two diagonals intersect only at their common midpoint. That forces equal weights immediately.
* **Closest general probability result.** [Will Cavendish, preprint 2610.22823, Theorem 1 and Postulates EQC, IP, SMQC, pp. 3–4 and 25–26](https://arxiv.org/pdf/2610.22823) relates no-signalling and generalized quantum measurements. SMQC gives the receiver marginal as a combination with the textbook squared weights for qubit measurements. We assume a stronger conditional identification for each tag, on a much smaller family of preparations, leaving the weights unknown. Neither set of assumptions should be called no-signalling alone.
* [Nenashev, preprint 1308.5384, Assumptions 4–5](https://arxiv.org/pdf/1308.5384#page=4) uses isolation and specified conditional states of perfectly correlated spins. [Nenashev, Physica Scripta T163, 014033 (2014), Eqs. 4–5](https://doi.org/10.1088/0031-8949/2014/T163/014033) applies Gleason in dimension at least three. [His later argument, preprint 1601.08205, Assumption P and Eq. 18](https://arxiv.org/pdf/1601.08205#page=4) separates a state identification premise from linearity. [The experimental envariance analysis, New J. Phys. 18, 053013 (2016), Premises I–III](https://arxiv.org/pdf/1604.01471#page=5) makes the role of probabilities and correlations in a swap argument explicit. [Preprint 2512.12636, Lemma 2 and Theorem 1](https://arxiv.org/pdf/2512.12636#page=8) considers steering with an overlap response under additional axioms. None of those derivations is assumed here.
* [Sainz et al., Phys. Rev. A 94, 032122 (2016), Eq. 7 and §III](https://arxiv.org/pdf/1606.03018#page=3) keep inconclusive tags and optimize steering inequalities under efficiency constraints. Our target is consistency with a specified **conditional preparation**, without assuming a local hidden state. [Chen, Gao and Ren, Electronic J. Statistics 10 (2016), Theorem 3.2 in the preprint](https://arxiv.org/pdf/1511.04144#page=6), [DOI](https://doi.org/10.1214/16-EJS1216), already give the total variation scale $\epsilon/(1-\epsilon)$ of indistinguishable distributions under arbitrary contamination. Use this result as a comparator. Do not claim a new general threshold for contamination.
* Screened direct derivations, their antecedents and later variants, steering, envariance, postselection, and robust statistics. Some papers inspected only as abstracts or excerpts. I found no exact match in the material checked for eliminating **unknown** weights by paired rotations at a single Schmidt ratio with a two-setting error budget. No priority conclusion.

## Before calculation

1. Fix the squared height at the 26S optimum. Use a pure two-qubit amplitude in Schmidt form. Test the two equatorial complementary tag bases. Freeze the right receiver and freely rotate its input including a half turn exchanging both pairs. Do not assume tag frequencies, outcome exchangeability, or an affine right response. State which operations and records, including path calibration, are indispensable.
2. Derive the shortest conventional prediction by joint amplitudes. Challenge the conditional premise and each no-signalling direction separately with explicit tables. Include a singular height and product marginals. Allow an inconclusive tag at a common rate, retain its full receiver statistics and ask which errors can be hidden even with no marginal signal. Keep all tag choices in the data. No interpretation of observed conditional changes as faster-than-light communication.
3. For the **binary** event use the sum over identified tags of absolute differences between joint event probabilities and the tag mass times the calibrated pure probabilities. Seek the smallest worst-setting cost at fixed miss fraction, allowing arbitrary missing-branch responses. Check a linear program built from nonnegative joint cells and marginal constraints independently against any formula. Reject the formula on discrepancy above $10^{-8}$. Probe the fifth-degree control of 26S at its displayed orientation and 128 random rotations, hold out degree four, height squared one third and a maximally entangled pair. Use seed 262000, compare explicit tensor products to target vectors and rates within $10^{-10}$. Try miss rates 0, 0.05, 0.15 and both sides of any predicted boundary.
4. Preselect the displayed square with its normal along x, right event A along z and the second tag basis. Compare the signed difference of the two joint A rates for the two tags with the value for independent marginals. Simulate 10,000 launches per setting with 5% independent erasure of tags, seed 262001. Use a 99% familywise Hoeffding band including all tag and receiver cells, an absolute 0.002 per-cell bias budget and independent calibration of the source and misses. Do not fit using the correlated counts. State the scope of any rejection. This is a matched quantum simulation, with the alternative distribution explicitly stipulated.

## Exact search log

Combined web and scholarly searches on 28 December 2026 UTC.

~~~text
m2040  deriving Born rule steering no signalling pure conditional states two qubits remote preparation Nenashev quantum probability rule
m2041  "Born rule" "no-signaling" steering "conditional" measurements remote preparation qubit derivation Nenashev no collapse
m2042  "Born rule" single nonmaximally entangled state steering no signalling Hughston Wootters equal ensemble proof
m2043  "steering" "derivation" "Born" probability entanglement no signaling conditional state projection without probabilities Gisin
m2044  Zurek envariance equal probabilities derivation Born rule no-signalling ancilla swap critiques Schlosshauer Fine
m2045  "Born rule" "steering" deriving conditional state Gleason theorem nonorthogonal states no-signaling no-collapse probabilities Alice Bob ensembles
m2046  "Born rule" "steering" "no-signaling" HJW conditional probabilities no signaling recent 2026 preprint
m2047  "steering without" "no-signaling" no Born rule general probabilistic theories countermodel bipartite state marginals
m2048  "Derivation of the Born rule" two qubits nonlocality no faster than light probabilities
m2049  "Schmidt" qubit "conditional" remote state steering no-signaling derivation Born Nenashev equal norm
m2050  "quantum steering" no signaling dynamical maps Simon Gisin Buzek HJW classification density matrices ensembles
m2051  "Hughston" "Jozsa" "Wootters" complete classification quantum ensembles theorem pure states measurements
m2052  "Born rule" causality "steering" Born rule probability overlap map envariance one source non maximally entangled biased
m2053  equal prior probability antipodal qubit ensemble noncontextuality imperfect conditional steering probability derivation Born rule
m2054  "Born rule" "remote state preparation" steering derivation Gleason HJW EPR steering alternative measurement postulates no signalling
m2055  "On the relationship between the POVM framework" Cavendish "SMQC" probabilities arbitrary weights no signaling qubit steering midpoint
m2056  "no-signaling" "Born rule" single entangled state arbitrary weights only two measurements A Nenashev qubit conditional state 2026
m2057  "steering" "Born rule" no signalling rotations qubits less assumptions unknown probabilities equal mixture state steering
m2058  Nenashev 2014 quantum-mechanical measurement apparatus black box "Born rule" published probability derivation follow up 2025 2026
m2059  "hardy" "no-signaling" two qubits steered pure states all measurements assemblage outcomes probabilities equality no steering
m2060  "pure steered" two qubits single state "assemblage" extremality two measurements no signalling robustness
m2061  "all-versus-nothing" steering two bases pure states two qubit assemblages self-testing steering robustness maximally entangled
m2062  "no-signalling" "Born rule" Nenashev 2026 derivation unknown spin probabilities unitaries envariance perfect correlations
m2063  "On the relationship between the POVM framework and the no-signaling hypothesis" "Nenashev" Cavendish derivation
m2064  "Hughston" complete classification discrete quantum ensembles DOI 1993
m2065  "Born rule" Nenashev Phys Rev 2014 qubit quantum measurement arXiv:1308.5384 "minimal"
m2066  "Born rule" no-signaling "conditional states" no-signalling uniqueness remote probability "qubit" Cavendish 2026
m2067  "Non-signalling" "pure conditional" steering assemblages saturated weights proof linear dependence qubit
m2068  detection loophole steering no fair sampling efficiency losses optimal bound arbitrary conditional probabilities assemblages
m2069  "detection loophole" "quantum steering" postselected assemblages steering efficiency loss no-signalling Bennett Skrzypczyk Cavalcanti
m2070  "no-signalling" detection loophole threshold simulated signaling postselection total variation distance different marginals efficiency
m2071  "post-selection" "signalling" detection loophole arbitrary no signalling models distance total variation sharp efficiency bound
m2072  "total variation" Huber contamination radius intersection two probability measures epsilon 1+ total variation theorem
m2073  "total variation" Huber contamination neighborhood intersection epsilon TV/(1+TV) finite probability measures theorem
m2074  "postselected" "steering" loss tolerant assemblage arbitrary efficiency no signaling set equivalence quantum
m2075  "no-signalling" marginal inconsistency distance "total variation" contextuality hidden signaling coupling minimum probability
m2076  "conditional states" no signaling two "Born" remote measurements conditional states unnormalized weights derivation steering mixed state
m2077  "Quantum probability" "Nenashev" Cavendish SMQC no-signalling 2026 preprint conditional weights steering no collapse
m2078  "A General Decision Theory" Chen Gao Ren doi Huber contamination Electronic Journal statistics 2016
m2079  "Operational Derivation of Born" causal Consistency generalized probabilistic theories 2512.12636 publication probability assumptions steering
~~~
