# 88Q · How much apparent winner tracking can a calibration error buy?

2 January 2027 UTC · [Source 33001d5f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/33001d5fc7a7d6fb612ca7c2589113bcee351352) · [Plan](../RESEARCH_PLAN.md)

## Target and method

Keep [the single source qubit](honestcounts.md), independent uniform classical share $x$ and one forced binary answer. Replace exact calibration by a cap on **mean** error on the two pure basis inputs, equally weighted. Compute the largest possible agreement with the prescribed label $1\{x<p\}$ on a specified interior state. Compare a known coherent phase to an independently randomized, unrevealed phase. The receiver may be designed for this test but cannot distinguish calibration and test by a separate label. Use only ordinary qubit effects conditional on the share. Seek a sharp bound for unbalanced gains, including 70/30, or keep the domain of any proven special case.

## Prior work and overlap

* [Bischof, Kampermann and Bruß, Phys. Rev. A 95, 062305 (2017)](https://doi.org/10.1103/PhysRevA.95.062305), [Theorem 1](https://arxiv.org/pdf/1703.03330#page=5), treats optimal guessing through an enlarged semidefinite program. [Passaro et al., §IV](https://arxiv.org/pdf/1504.08302#page=5), [New J. Phys. 17, 113010](https://doi.org/10.1088/1367-2630/17/11/113010), connects steering and prepare-and-measure guessing. Here the guess is prescribed by a uniform share and a fixed comparison, which fixes its prior weights. We only require two calibration states.
* [Experimental measurement-device-independent random number generation, Phys. Rev. A 94, 060301(R)](https://doi.org/10.1103/PhysRevA.94.060301), [Eq. (2)](https://arxiv.org/pdf/1612.02114#page=8), and [Curran et al., Theorem 1, Eq. (7)](https://arxiv.org/pdf/2506.22294#page=2) give overlapping bounds. In the latter preprint fixing a qubit effect with eigenvalues $e,1-e$ gives $1/2+\sqrt{e(1-e)}$ for their optimal guessing probability. Treat a balanced formula of this form as anticipated. Their optimization fixes the measurement and can choose the input. Here the input and the rule for guesses are fixed while the measurement can vary within its calibration budget. See also [2026 follow-up on quantum side information](https://arxiv.org/abs/2606.12079), preprint record. We make no claim about quantum side information.
* Screened calibration, measurement extremality, noisy qubit effects, guessing, source and measurement trust and subsequent work. Only selected public texts available. No priority claim.

## Tests before calculation

Use a separate linear optimization over sampled pure projectors and deterministic outputs, requiring agreement within $2\times10^{-6}$ in the small-error cases. Hold out gains .7 and .97, include zero error, complete loss of discrimination, switching output names, and a case breaking the assumed secrecy of the phase or test label. Report confidence limits with all endpoints and the test included. Retain feasible effects and check their eigenvalues and actual probabilities independently. Specify exactly what observing a violation would challenge.

## Search log

~~~text
site:arxiv.org robust extremality projective measurement approximate sharpness binary POVM random side information guessing probability calibration projection near projective detector quantum detectors uncertainty
site:arxiv.org semi device independent quantum random numbers untrusted measurement source known states classical side information guessing probability two eigenstates plus superposition analytic bound binary detector
site:arxiv.org measurement-device-independent random number generation qubit source three states known computational basis endpoint error random output side information sharp guessing POVM
site:arxiv.org prepare measure certified randomness guessing adversary binary quantum detector with classical side information two test states calibration Z X intrinsic randomness
site:arxiv.org approximate extremal POVM decomposition noisy projective measurement predictable adversary marginal phase coherent detector sharpness random side information 2026
site:arxiv.org uncertainty classical randomness decomposition projective measurement guessing probability trusted source known qubit binary device measurement disturbance intrinsic randomness POVMs
site:arxiv.org binary measurement source independent QRNG measurement device independent analytic guessing probability coherence sqrt "qubit" trusted input user basis Z superposition test classical side information
site:arxiv.org "intrinsic randomness" noisy projective measurement qubit arbitrary POVM analytical guessing probability "classical" formula square root
site:arxiv.org "measurement-device-independent" random number generation "analytic" qubit state optimization test sources two eigenstates x basis z noise error rate
site:arxiv.org "guessing probability" "binary" detector quantum randomness analytical "trusted" inputs quantum side information qubit POVM
site:arxiv.org probability guessing measurement quantum noise binary POVM qubit classical adversary pure states exact bound Yu 2026 noisy measurement intrinsic randomness
site:arxiv.org 2026 "measurement-device-independent random" imperfect states "analytic" arbitrary states detector randomness generation
"Maximal intrinsic randomness of noisy quantum measurements" physical review DOI 2026 noise qubit
"a semi-definite programming formulation of the device-dependent guessing probability" quantum 2026 binary published journal
"source" "predictability" quantum detector basis guessing probability side information test inputs equal visibility prepare and measure random number generation binary visibility qubit analytic
~~~
