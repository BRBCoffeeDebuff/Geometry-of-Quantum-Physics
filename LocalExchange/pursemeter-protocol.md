# 81O · Can an unknown qubit tell a meter how to divide one payment?

1 January 2027 UTC · [Source 09a0f8eb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/09a0f8ebf646bf6a16967f07b0aeee80b0b320d3) · [Plan](../RESEARCH_PLAN.md)

## Claim and scope before calculation

[80Z](balanceaxis.md) can route a full unit with externally programmed fractional credits. Replace the command by one qubit, identical ancillary preparation, fixed measurement and a bounded recorded fraction on every trial. The second fraction is the complement. Conventional comparator is any qubit POVM, including projective measurement plus randomization. An ordinary continuous wave or an apparatus supplied with the preparation can instead issue the intensity ratio directly. Do **two pole mean errors** limit the probability of an intermediate reading on one equatorial probe? Target the exact optimum, including equality cases. Do not infer quantization of a variable pulse from shares that have been normalized by hand.

## Closest work

* D’Ariano, Giovannetti and Perinotti, [Eqs. 7, 17, 28–29](https://arxiv.org/pdf/quant-ph/0510187), [JMP](https://doi.org/10.1063/1.2168122). For an unbiased estimate on one system the minimum variance equals the quantum variance. For a projection and range $[0,1]$ this already implies a binary law. Hayashi, Horibe and Hashimoto, [p. 1](https://arxiv.org/pdf/quant-ph/0512037), [PRA](https://doi.org/10.1103/PhysRevA.73.062322), allow bias and minimize error averaged over pure states. Here the biased meter is constrained at two inputs and scored for an interval on a third.
* Busch, Lahti and Werner, [Eqs. 4–5 and references there](https://arxiv.org/pdf/1312.4393#page=6), [RMP](https://doi.org/10.1103/RevModPhys.86.1261), positive difference of second moment and squared first moment. This is the main inequality. See also the distinct sum forecast in [60J](forecast.md). Herzog, [p. 1](https://arxiv.org/pdf/1504.03917), [PRA](https://doi.org/10.1103/PhysRevA.91.042338), fixes inconclusive probability in a discrimination ensemble. Here the intermediate outcomes still affect calibration and the probe is a coherent superposition.
* A protective measurement [supplement, p. 14](https://arxiv.org/pdf/1706.08918#page=14), [Nature Physics](https://doi.org/10.1038/nphys4223), uses the state-specific polarizer. Exclude this extra source of information. Searches included later work and neighboring estimation criteria. Indexed results and accessible manuscripts only. No priority claim for a tight specialization.

## Held tests

Use the closed band $[a,1-a]$, primary $a=1/4$, mean pole error .05. Hold out .01, .2, the zero and flat limits, thinner and thicker bands including $a=1/2$. Compare explicit effects against a discretized linear optimization over independent directions at increasing resolution, absolute gap below .0002 at the finest resolution. Require positivity and normalization to $10^{-11}$ and a separate simulation at two sample sizes within .006 at the larger size, seed 81015. Try complex bases, unequal errors, two copies, unbounded readout and an informed controller. Report every launch. Use a single one-sided .01 test. Other contrasts illustrate assumptions.

## Search log

~~~text
site:arxiv.org POVM first moment projection bounded positive operator valued measure supported [0,1] unique sharp spectral measure first moment interval effect intrinsic noise
site:arxiv.org positive operator measure first moment projection bounded measurement "sharp" noise operator first and second moment unsharp semispectral measures
site:arxiv.org probability expectation state dependent no signalling nonlinear measurement no go qubit preparation action "expectation value" single copy protective measurement Gisin
site:arxiv.org eigenstate calibration approximate eigenvalue known output distributions affine quantum meter energy conservation sharp projection effects leakage detector single measurement noise
site:arxiv.org certainty perfect predictability preparation noncontextual sharp measurements outcome determinism Spekkens eigenstates mixture operational equivalence predictability robust quantum
site:arxiv.org quantum observables jointly measurable with sharp observable extremal POVM coarse graining post-processing first moment projection
site:arxiv.org energy split single photon indivisibility mean energy detectors anticorrelation measured power distribution beam splitter calibrated eigenstates hidden variables classical wave
site:arxiv.org detector probability representation expectation qubit single shot readout continuous wave pulse energy incoming measured intensities distinguish preparations classical field mixtures radiation interference operational equivalence
site:arxiv.org argument no partial detection photon energy wave local measurements quantization energy variability classical detector no signaling steering maximally mixed
site:arxiv.org theorem bounded continuous variable conditional expectation probability 0 1 first moment projection POVM spectrum subspace approximate concentration variance calibration
site:arxiv.org qubit measurement bounded meter outcomes approximate projection calibration wrong mean moment Kadison inequality positive operator contraction 2nd moment minimum variance superposition
site:arxiv.org "intrinsic noise" "first moment" observable POVM bounded uncertainty projection moment Inequality Naimark
site:arxiv.org semispectral measures spectrality moments noise operator first moment projection spectrum [0,1] bounded selfadjoint sharpness
site:arxiv.org "calibration error" "noise operator" qubit rms error state-independent dichotomic observable second moment unsharp binary pointer
site:arxiv.org "expectation value" unknown quantum state single measurement variance lower bound unbiased measurement optimal observable D'Ariano Giovannetti Perinotti
site:arxiv.org "minimum variance" unbiased estimator quantum observable expectation single copy measurement outcome variance projective
site:arxiv.org unbiased measurement minimum variance unknown qubit state arbitrary POVM calibrated second moment 2025 2026 process optimal
site:arxiv.org calibration error distinguishability path predictability interference conditional weak measurement pointer correlation qubit second moment preparation noncontextuality spin
site:arxiv.org continuous meter operational equivalence preparation noncontextuality measurement predictability robust calibration qubit mixing contextuality indeterminism quantum instruments
site:arxiv.org state expectation variance single spin estimator minimax quantum measurement arbitrary loss worst calibration error mean-square shrinkage biased estimation 2026
"Optimal estimation of quantum observables" arxiv D'Ariano Giovannetti Perinotti optimal estimator single copy
"Optimal estimation of quantum observables" unbiased variance lower bound observable collective measurement D'Ariano citations beyond
POVM intrinsic noise Busch sharpness first moment effects qubit range zero noise projection arxiv Busch variance inequality
"POVM" variance "first moment" sharpness bounded qubit "unsharpness" spectrality two moments projection operator measure
site:arxiv.org sharp distribution tail bounds qubit measurement outcomes unknown input estimator first moment contrast unsharp pointer fringe visibility distinguishability calibration equality
site:arxiv.org qubit minimax "threshold" estimation probability interval bounded observable single quantum state error probability variance tradeoff estimator simultaneous shrinkage
site:arxiv.org two path complementarity sharp inequalities optimal path distinguishability pointer distribution predictability conditional unambiguous wave particle interference Englert joint visibility
site:arxiv.org bounding inconclusive probability measurement qubit detector discrimination arbitrary inconclusive result state dependent fixed failure rate FRIO coherence
site:arxiv.org "Optimal estimation of quantum observables" "D'Ariano" biased estimation expectation value quantum observable first moment single copy 2025 2026
site:arxiv.org "Colloquium: Quantum root-mean-square error" "noise" moment POVM measurement quantum "variance" Busch 2025
site:arxiv.org "intrinsic noise" qubit POVM sharpness first moment minimum dispersion conditional distribution projection 2026
site:arxiv.org Hayashi Horibe Hashimoto reexamination optimal estimation quantum observable pure state expectation value estimator bias
site:arxiv.org D'Ariano Giovannetti Perinotti optimal observables estimation collective measurements quantum states variance expectation 2025 2026 MSE
~~~
