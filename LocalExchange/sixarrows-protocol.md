# 80M · Which finite lists of preparations determine the mean squared chord?

1 January 2027 UTC · [Source 8f397bd9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8f397bd9bae27b07b2be8bb449180be5b0dbc1c3) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior art

[80L](returncost.md) disproved the use of six **matched** settings for arbitrary hidden transitions. Now allow a different final measurement at each input. The target remains the mean squared chord for a **uniform incoming arrow**, evaluated on the same channel. Pure inputs use the cosine law, internal changes depend only on the incoming arrow, and the only readout used is the final hemisphere sign. The aim is to characterize finite preparation menus sufficient for **every** such transition. Other devices with access to the preparation or extra observed records are outside this claim.

* [Bowdrey et al., Eq. (11)](https://arxiv.org/pdf/quant-ph/0201106#page=4), reviewed in the [80L screen](returncost-protocol.md), already use six states for linear maps. [Flammia and Liu, PRL (2011)](https://doi.org/10.1103/PhysRevLett.106.230501), [p. 4, Eq. (11) and supplement Eqs. (41)–(42)](https://arxiv.org/pdf/1104.4695#page=4), estimate channel fidelity using random Pauli eigenstates. [Barel et al., June 2026 preprint, abstract](https://arxiv.org/abs/2606.16336) concerns sampling for direct state fidelity. Our target is a hidden correlation even when a kernel need not realize any linear quantum map.
* [Joint Quantum-State and Measurement Tomography with Incomplete Measurements, PRA 98 (2018)](https://doi.org/10.1103/PhysRevA.98.042318), [p. 8, Fig. 4 discussion](https://arxiv.org/pdf/1803.08245#page=8), connects identifiability and the span of measurements. [Dereich and Kassing, Neural Networks 148 (2022)](https://doi.org/10.1016/j.neunet.2022.01.006), [Lemma 3.1 and proof](https://arxiv.org/pdf/2108.05643#page=4), give the related uniqueness of slope changes for sums of positive parts. [Bajnok, arXiv manuscript, p. 4](https://arxiv.org/pdf/2404.15544#page=4) recalls the regular cross polytope as a tight spherical 3-design. Our question needs identifiable linear functions of the hidden input under positive-part weights, which may be different from exact polynomial quadrature.
* Consulted qubit simulation, sign reconstruction, classical shadows, tomography, spherical designs and ridge functions. The measured mean for a linear channel is conventional. Neither the hemisphere identity nor the slope argument is new. The precise menu criterion below was not located in this limited search. No priority claim.

## Before computation

Test the candidate that finitely many pure inputs suffice precisely when their antipodal pairs span three dimensions. Allow all last axes in proving necessity, including arbitrary postprocessing of the probabilities. For six equally weighted coordinate poles draw the final direction independently from the cosine law about the chosen input, only after the device acts. Compare with the same six inputs analyzed in their own directions. Standard ignored north measurement gives expected last sign $2/9$ for the randomized test, compared to $1/3$ when matched. A passive channel should give $2/3$ on the randomized sign.

Use seed 80013, at least 220,000 trials per kernel. Compare randomized signs with a separate uniform incoming sample to .008 in sign expectation, including the hidden cone example, a nonlinear update and a rotated reference frame. Try to break identifiability with a regular tetrahedron, a missing pole and a finite set of final analyzers. Test constructed null functions by independent quadrature and refinement. Use a calibrated .008 probability error budget for an example testing a 45° hidden mean cap, with 40,000 launches and rejection at 14,920 or more negatives. Report risks separately. A universal cost determination without spanning pairs or two identical full tables giving different costs despite spanning pairs refutes the criterion.

## Search log

~~~text
Kochen Specker ontological hidden qubit "average fidelity" signed measurement estimate Pauli axes randomized last axis hidden transition effective correlation matrix classical qubit
site:arxiv.org average gate fidelity direct fidelity estimation importance sampling Pauli eigenstates six qubit Bowdrey Flammia randomized observables gates single qubit
site:arxiv.org "Montina" ontological models single qubit process tomography Bloch sphere channel reconstruction classical qubit kernel correlation classical simulation
site:arxiv.org zonotope sphere approximation quadrature sign b dot x vector reconstruction randomized tomography Bloch sphere finite directions discrepancy hidden variable hemisphere
site:arxiv.org hemisphere discrepancy "one-bit" uniform tessellation random hyperplanes Plan Vershynin vector reconstruction sign embedding sphere finite number uniform error
site:arxiv.org qubit steering finite set measurement directions steering inequality continuum weighted sign spherical design optimal threshold Werner state steering finite settings Jones Wiseman
site:arxiv.org reconstruct Bloch vector random projective measurements sign expectation continuous variable classical shadows pure inputs random channel
site:arxiv.org 2026 universal gate fidelity qubit Pauli channel estimation 2-design direct fidelity estimation classical shadows measurement randomized data process tomography trace
site:arxiv.org "Kochen Specker" sign transfer expectation Bloch process tomography Pauli physical disturbance angular measure ontological model directional hidden correlations
site:arxiv.org qubit covariant ontological model classical simulation epistemic hidden state vectors cosine measure first harmonic qubit channels Pauli transfer matrix sign function
site:arxiv.org single qubit six axis Pauli eigenstates input Haar random measurement estimate average gate fidelity direct fidelity estimation sampling Monte Carlo
site:arxiv.org "ontological" "gate fidelity" hidden variable average quantum channels Bloch sphere classical qubit Kochen Specker hidden Markov transition disturbance 2025 2026
"cosine" "Kochen-Specker model" chosen measurement direction distribution hemisphere qubit fidelity random vector ontological sign preparation simulation
site:arxiv.org "Kochen-Specker" simulation qubit identity measurement preparation dual response random hidden vector reverse classical communication Kochen Specker qubit
site:arxiv.org ReLU represents linear functions number of neurons antipodal pairs minimal hidden width linear map relu CReLU signed weights rank 2d injectivity
site:arxiv.org minimum neurons represent linear function relu shallow network antipodal pairs rank k 2k linear independence gradients break hyperplane
site:arxiv.org spherical tight frames weighted antipodal spherical 3 design minimal octahedron Delsarte Goethals Seidel symmetric directions uniqueness
site:arxiv.org Lambertian sampling cosine distribution hemisphere uniform disk random hyperplane dot product collision probability random sign vector unbiased estimator
site:arxiv.org qubit fidelity randomized axis biased measurement average gate process fidelity estimator random final Bloch vector conditioned on initial pure state
site:arxiv.org generalized Kochen Specker ontological models transformations fidelity overlap quantum state disturbance qubit sequential measurements Montina 2025 2026
ReLU random hemisphere integral product positive arc cosine kernel Cho Saul degree 1 formula spherical area analytic
"On minimal representations of shallow ReLU networks" journal DOI theorem conditions
"Constructions of Spherical 3-Designs" 2404.15544 journal DOI
site:arxiv.org observable span non informational completeness quantum tomography estimate linear functional if and only if span of operators expectation nonidentifiable postprocessing
~~~
