# 80L · Can one return probability measure the average change of the hidden arrow?

1 January 2027 UTC · [Source 043c094c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/043c094ce14c79275f5d2cbe6992ce0e2c94579c) · [Plan](../RESEARCH_PLAN.md)

## Prior work and scope

Draw a uniform pure qubit direction $s$, intervene without access to its label, then ask whether the original direction passes. Does this familiar survival test determine a hidden mean squared chord, or an angular cost, for the single-arrow model? We do not assume the complete projection table for the intervening operation.

* [Nielsen, Phys. Lett. A 303 (2002)](https://doi.org/10.1016/S0375-9601%2802%2901272-0), [Eq. (1)](https://arxiv.org/pdf/quant-ph/0205035#page=1), defines the average fidelity in question. Following that reference back to [Bowdrey et al., Phys. Lett. A 294 (2002)](https://doi.org/10.1016/S0375-9601%2802%2900069-5), [Eq. (11)](https://arxiv.org/pdf/quant-ph/0201106#page=4), a **linear qubit map** needs just six axial inputs for this mean. That reduction need not apply to arbitrary hidden transitions. The value $2/3$ is familiar from qubit estimation and follows directly for a projective measurement with outcome forgotten.
* [Montina, Phys. Rev. Lett. 109 (2012)](https://doi.org/10.1103/PhysRevLett.109.110501), [Eqs. (10)–(12)](https://arxiv.org/pdf/1206.2961#page=4), uses exactly this joint distribution of preparation and hidden arrow for an information calculation. The [same author's time-correlated model](https://doi.org/10.1103/PhysRevLett.108.160501) uses additional correlated noise and a different notion of invasiveness. See [32F](../Receivers/hemisphere-proof.md) and [80K](mandatory.md) for the hemisphere response and the all-input test.
* [Goemans and Williamson, JACM 42 (1995)](https://doi.org/10.1145/227683.227684), [Lemmas 3.2, 3.4 and 3.5](https://math.mit.edu/~goemans/PAPERS/maxcut-jacm.pdf#page=8), give the random hyperplane law and the sharp angular inequality used here, including the optimizing angle. The constant is prior work.
* Searched later work on qubit benchmarks, invasiveness, stochastic simulation, ontological state changes and the angular inequality. The sampled sources did not identify this particular latent cost from this return experiment. This is an application of known ingredients. No priority claim or exhaustive citation search.

## Decisions before testing

Assume the cosine input density and a final hemisphere sign. The concealed intervention can be any stochastic kernel on the arrow with no direct input label or other correlated memory. Test whether the observed average gives $E\|x-x'\|^2=4(1-F)$ where $F$ is survival. Seek sharp bounds on mean and largest angle from that score alone. Compare with the standard identity, ignored first projection on the north axis and a rotation. Check different kernels with the same score and challenge both uniformity of the preparation menu and isolation of the label. Do not require a specified first outcome for the general bound.

Use seed 80012, at least 200,000 independent samples per main comparison. Compare signs directly with sampled displacements to .006 in probability units. Independently check the projective quantum prediction by spinor amplitudes and the angular optimum by linear programming on progressively finer angle grids to .0001 radian. Hold out a nonaxial rotation. Count a mismatch for any admissible kernel as a failure of the identity. For one possible hardware contrast, test a mean movement cap of 45° on 15,000 launches with total probability bias at most .008. Reject at 4,640 or more negative returns. Count inconclusive launches explicitly. No inference of actual hidden motion without the stated model.

## Search log

~~~text
"Kochen-Specker model" "average fidelity" return probability ontological disturbance qubit squared distance hidden states geometric
"Kochen-Specker model" measurement disturbance "fidelity" hidden state motion cost qubit cosine measure Markov dynamics return randomized preparation
site:arxiv.org hidden qubit sphere "ontological" average fidelity pure states survival disturbance Kochen-Specker transformation Markov kernel measurement
site:arxiv.org qubit model "Kochen-Specker" "disturbance" ontic overlap state information erasure conditional Markov memory single qubit measurements causality Montina
site:arxiv.org Christiansen hidden variables single qubit simulation sequential measurements survival probability ontological disturbance classical transformation
site:arxiv.org self dual qubit epistemic model hemisphere preparation response cos distribution average over pure states Kochen Specker random state
site:arxiv.org randomized quantum channel gate fidelity qubit 6 states Bowdrey Nielsen 2 design Bloch sphere average fidelity six states survival dephasing
site:arxiv.org qubit fidelity single copy state estimation 2/3 benchmark measure and prepare Massar Popescu accessible fidelity projection Fuchs Sasaki
site:arxiv.org disturbance survival quantum qubit benchmark nonselective projective measurement gate fidelity dephasing return probability projectors Haar average
site:arxiv.org hidden qubit simulation ontological model Montina classical channel simulation random pure input Markov reverse channel
site:arxiv.org qubit "ontic" hidden changes sign response disturbance lower bound displacement prepare measure single qubit fidelity Bloch vector
site:arxiv.org optimal constant angle 1-cos lower bound Goemans Williamson random Hyperplane approximation ratio arccos
Goemans Williamson improved approximation algorithms arccos ratio lemma 3.5 alpha cos pdf 1995
"Fidelity of single qubit maps" Bowdrey Jones formula six pure states average follow up fidelity non trace preserving average qubit maps 2025
"Kochen-Specker" classical qubit measurement "average fidelity" ontological model hidden variables 2026 Markov simulation approximately classical benchmark pure quantum communication revealed
site:arxiv.org 2026 "ontological models" classical simulation qubit communication epistemic ontic distance disturbance sequential measurements Montina 2025 state estimation
site:arxiv.org geometric disturbance of classical simulation of qubit "invasiveness" Montina 2025 non Markovian response hidden sphere correlation motion
site:arxiv.org 2025 "average fidelity" "six states" benchmark dephasing measurement disturbance average gate qubit fidelity Bowdrey
site:arxiv.org average qubit state fidelity "2/3" Massar Popescu pure state estimation measure prepare qubit projective single copy classical finite set
~~~
