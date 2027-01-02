# 79Q · Can two pole readings expose tilted pulses even with a message from the source?

1 January 2027 UTC · [Source 89a64793](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/89a647936761ddae3defb078d7cfef1f6eb9e79a) · [Plan](../RESEARCH_PLAN.md)

## Literature and scope

Let a classical preparation flag choose an arbitrary nondecreasing response for each fully polarized pulse. The flag is set before the analyzer is drawn. The response must still use just the monitored share and must remain the same for the two mixer sizes on a given instruction. Can two pole readings restore an alignment bound to [79P](spareinput.md), even if the tilt and response are arbitrarily correlated?

* [Tavakoli et al., Eq. 15 and Fig. 1, pp. 3–4](https://arxiv.org/pdf/1801.08520#page=3), [PRA 2018](https://doi.org/10.1103/PhysRevA.98.062307), bound preparation fidelity from a qubit random access score and discuss the convexification from shared randomness. See also the later qubit work of [Drótos et al.](https://arxiv.org/abs/2406.08661), [NJP 2024](https://doi.org/10.1088/1367-2630/ad4e5c). Here the decision is a classical nonlinear response with a geometrical input restriction, not an unknown qubit effect. The assumptions do not imply device independence.
* [De Zela, Eq. 1, p. 6](https://arxiv.org/pdf/0807.2413#page=6), [J. Phys. A 2008](https://doi.org/10.1088/1751-8113/41/50/505301), sets out the Malus constraint within a Leggett subensemble. We impose no such conditional angular curve. No pair of distant analyzers is used.
* [79G](validfits.md) already used pole calibration of fitted affine laws. [79I](justtheshares.md) gives sharp elementary motion bounds with a flag. [79M](thirdgap.md) gives an independent-threshold argument. [79P](spareinput.md) supplies the two ensemble weightings and an explicit failure under a flag. Reuse the elementary uniform-level representation of a monotone function, keeping atoms at the poles. Search by inequalities, polarization tests, self-testing, hidden measurement and threshold models found no direct match for this combination in the indexed texts examined. No comprehensive citation index or priority claim.

## Registered comparison

Use $B,H,L$ from 79P, $K=6(B-H)$, and let $C$ be the difference between north and south two-mode plus probabilities. Try to bound $1-A$ by a linear combination of $K-L$, $1-2K/3$ and $1-C$. Seek equality cases and a counterexample without monotonicity. Conventional ideal projection gives $K=L=C=1$, as does an aligned linear meter. A correlated tilt can match every ordinary analyzer probability, so the additional condition must involve the spare input. Compare a calibrated affine response of contrast at least .98. No assumption of a photon mechanism inside the classical device.

Fix the supporting point $x=.7$, $\alpha=x^3/(2-x-x^3)$, $\beta=2(1-x)/(x^2+x+2)$. Test the upper bound
$$
 R=(1+\alpha)2(K-L)/3+\beta(1-2K/3)+(2-\beta)(1-C).
$$
For 125,000 independent launches in each of four configurations reject the monotone model with $A\le.8$ if the plug-in score is below .15. Require systematic bias at most .006 in the combined score. Verify size and miss probability below .01 for the stated alternative or declare failure. Only this one test is planned. Compare with retaining all the old rates under a broken response. Seek a direct simulation from directions and threshold cuts, a numerical convex optimization over mixtures including an equality example, an exact polynomial certificate and at least one failed coefficient or removed assumption. Seed 79017. Use at least 360,000 launches per simulated case and setting. Allow .005 in raw means, .017 in slopes and .025 in the combined score, $10^{-8}$ for the discrete optimization when the supporting types are present.

## Search log

~~~text
site:arxiv.org hidden polarization independent analyzer monotone threshold detector visibility bounds Malus law realistic tests Leggett noisy angular projection
site:arxiv.org self testing hidden variable qubit preparation randomness upper bound Bloch sphere aligned angle test guessing states individual response memory detector tomography
site:arxiv.org qubit random access code self-test preparation measurement shared classical randomness sharp bounds fidelity aligned dimension witness
site:arxiv.org stochastic threshold representation monotone increasing function layer cake response expectation covariance uniform variables monotonicity inequality sharp
site:arxiv.org indeterminism hidden variables qubits arbitrary additional parameter measurement response shared randomness preparing mixed Bloch vector extended no-go Born qubit outcome determinism
site:arxiv.org Haar pure states hidden polarization no go theorem contingent detectors response ψ epistemic qubit maximally mixed states Malus inefficient measurements third outcome
site:arxiv.org detector probing noncontextuality prepare measure random response conditional thresholds spin polarization projection tests angular endpoints monotone Malus law
site:arxiv.org hidden variable theories polarization triangle Malus law Leggett single photon bound arbitrary detector functions hidden Bloch vector contextual measurements
site:arxiv.org qubit self test prepare and measure random access code measurement lower bound source purity classical randomness adversarial side information self testing robust 2026
site:arxiv.org optical probabilities thresholds same hidden randomness monotone receiver classical field ontology Kochen Specker model natural extension to POVMs detection efficiency loophole
~~~
