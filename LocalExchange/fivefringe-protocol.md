# 66L · Can four overlap checks predict a phase response from the outgoing energy?

31 December 2026 UTC · [Source 29725509](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/297255094cfef3f9ef5d3ca530a1bc03a19da731) · [Plan](../RESEARCH_PLAN.md)

## Screen

Keep the [66K design](fewturns-protocol.md), including the possibility of very narrow bands at unmeasured frequencies. Seek an unconditional lower bound on one measured contrast from the first four input overlaps, activation and capped energy alone. This tests the [full-sequence idea](turncost.md) on finite calibration data.

* [De Klerk and Laurent, Eq. (4) and Theorem 1](https://arxiv.org/pdf/1811.05439#page=4), survey preprint, give the moment duality framework. We need only weak duality. [Candès and Fernandez-Granda, Prop. 2.1](https://arxiv.org/pdf/1203.5871#page=15), preprint version, use trigonometric dual witnesses for recovery of separated points. Here there is no source reconstruction and no minimum separation.
* [Van Enk, Eq. (7)](https://arxiv.org/pdf/1705.09033#page=2), [PRA](https://doi.org/10.1103/PhysRevA.96.033834), models single-photon spectral filtering. The [66I](redexit-protocol.md) and [66K](fewturns-protocol.md) screens cover the scattering and interpolation comparisons. Follow-up searches include stability under noisy Fourier measurements. No priority claim.

## Design

Bound each of the four complex input moments in magnitude by .002, require $|p-.60|\le .002$ and the [66K](fewturns-protocol.md) capped residual at most .13 per trigger on the original mode. No free timing reference at the detector. Form the normalized coherent sum and difference with its one-step translate, referring the phase to .20 cycles above the threshold. Include their possibly different normalization factors. Test the five bands of width .02 with deterministic selection of the lowest three. Use uniform acceptance .60 across all five as the deliberately excessive cost control. Use the latter to test power.

Construct a finite certificate by optimization, then check the rounded polynomial independently over the entire circle with explicit error control. Check a separate primal grid and vary its spacing. Only use the following decision if the certified floor is at least .35. With 12,000 independent trials per phase and total adverse difference error .02 beyond the calibration envelope reject the joint premises below signed difference .25. Seed 66012. Score a valid mark as one and everything else zero. Keep weak bounds, failed designs and controls separate from this single decision.

## Search log

~~~text
site:arxiv.org trig polynomial duality super-resolution positive measures stability moment inequalities support certificates Candes Fernandez-Granda
site:arxiv.org generalized moment problem dual bounds Fourier moments piecewise continuous objective linear programming interval estimates
site:arxiv.org finite delay calibration single photon frequency stochastic response visibility bound time-bin phase projection detector spectral efficiency coherence information filtering
site:arxiv.org optical detector reconstruction spectral response time-bin dimension witnesses frequency filters visibility quantum interpolation probability
site:arxiv.org Chebyshev Markov Stieltjes inequality unit circle quadrature fixed Fourier moment stability approximate measurement dual polynomials 2026
"generalized problem of moments" "trigonometric" lower bounds Fourier samples explicit dual pointwise certificates finite data error spectroscopy
site:arxiv.org robust estimation partial Fourier samples spectral measures bounds generalized moment inequalities super resolution stability 2025 2026
site:arxiv.org distinguishability photon time bin stationary filter phase coherence constraint efficiency transfer visibility single photon tomography energy tradeoff
~~~
