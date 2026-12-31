# 29C · A coherent check and the error after a clock measurement

28 December 2026 UTC · [Source 143d360](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/143d3608ebebc22d899611b3c8b48f04f96a4017) · [First comparison and coherent screen](clock-protocol.md) · [Failed factor of two](clock.md)

**Small claim.** The 29B probe makes only one branch rotate. Do not randomize the input phase. Use a uniform angle over a full turn, compensate by the integer label and read a single alarm bit. Determine the exact range of error rates a conventional level measurement followed by this same meter could have, given only the coherent alarm probability and the number of distinct input levels. No restriction on the measurement beyond positivity, completeness, independence of the challenge and isolation of the probe. Check labels outside the input support separately. Do not identify two incompatible measurements with a pre-existing joint history.

## Prior work specific to this extension

* [Ozawa](https://doi.org/10.1016/j.aop.2005.08.007), Ann. Phys., [Theorem 7.3](https://arxiv.org/abs/quant-ph/0501081), characterizes perfect state-dependent correlation of a sharp observable and a POVM on the cyclic space. [The later Theorem 3(v)](https://arxiv.org/abs/1806.03780) identifies a phase-averaged squared noise with that of the dephased state. See [29B](clock-protocol.md) for the feedback, ordered overlap and corresponding measurement protocols. Treat the exact zero and the two ordering conventions as prior work.
* [Liu and Cheng](https://arxiv.org/abs/2504.09238), preprint, Theorems 1–2, study the boundary of one Kirkwood–Dirac entry with fixed marginal probabilities. [Zhang and Turek](https://arxiv.org/abs/2601.17788), preprint, Eqs. (1)–(4) and following analysis, compare weak and projective correlations with induced dephasing. We compare the sum over matching labels with a **sequential** probability, varying the states and effects together. Nonreal or negative ordered weights cannot be read as error counts.
* [Maciejewski et al.](https://doi.org/10.22331/q-2020-04-24-257), Quantum 2020, Eqs. (2)–(4), and [Di Giovanni et al.](https://doi.org/10.1103/dpft-lxtx), published article, [open version Eqs. (1)–(4)](https://arxiv.org/abs/2502.08589), study detector characterization, operational distances and assignment fidelity. [Malik et al.](https://arxiv.org/abs/2512.13949), preprint, Eq. (2), include a coherence response beyond the assignment matrix. [Zhang](https://arxiv.org/abs/2606.30462), preprint, Theorem 1, bounds populations for a calibrated qubit family. The proposed score is measured by an additional qubit with phase correction. We seek a range over uncalibrated system measurements, given a trusted probe.
* Searched by sequential versus ordered probability, projection noise, phase tagging, path distinguishability, consistency, fidelity and readout calibration, including work since the early perfect-correlation results. No exhaustive priority or citation check. Manuscript numbering used. In particular, a simple Cauchy–Schwarz bound should be treated as standard. The point to establish is joint attainability in the specified apparatus.

## Before testing the bounds

* Try the identities suggested by the controlled gate and the two ordered weights. Bound the operator overlap using positivity. Seek all equality cases needed for sharpness. Test d = 1, 2 and 3 explicitly, arbitrary d, degenerate sectors, nonprojective meters, an absent label and no finite dimension bound. If the full range is intractable, report necessary inequalities and exact counterexamples.
* Primary coherent input is the equal superposition over three consecutive levels. The reflection control of 29B is a held-out check. Simulate the full controlled gate, the unobserved ideal level measurement on a separate preparation and recovery from the meter's effects. Test unknown complex effects and mixed states. Repeat over d = 2 to 7 and compare independent positive-operator optimization at fixed primary input. Refine angle sampling. Numerical tolerance $10^{-9}$ for direct evolution and $10^{-6}$ for solver endpoints. Preserve any numerical ambiguity.
* Challenge the use of just a half turn, of measurement settings synchronized with the probe, and of one unknown global time offset. Classical benchmark uses the measured populations and independent conditional meter probabilities. The full quantum comparator uses the same controls. Give one setting, size .01, target power .95, extra alarm-rate bias .005, and compare the cost with ordinary dephasing for a 1% versus 10% assignment test. A dimension-dependent gap too small at this bias is a negative result.

## Additional search ledger

~~~text
m4349  POVM projective measurement discrepancy sequential agreement probability Kirkwood Dirac quasiprobability sharp bounds real diagonal sum correlation Hilbert space weak probabilities
m4350  "same" "Kirkwood" measurement outcomes probability equal "sequential" quasiprobability measurement outcomes feedback assignment error time averaged quantum measurement
m4351  approximate quantum measurements POVM trace distance calibration error coherent error POVM operator norm diagonal measurement randomized benchmarking assignment infidelity projective d
m4352  ideal vs noisy POVM readout errors coherent off diagonal elements fidelity eigenstate versus superposition worst case quantum detector tomography bounds projective measurement
m4353  performance metrics projective measurement fidelity average overlap pointwise classical error quantum measurements coherent POVM ideal basis probability control QND 2025 2026
m4354  "measurement fidelity" measurement errors "POVM" diagonal state-dependent error bounds comparison projective coherent quantum measurements assignment error worst case
m4355  "readout error" "coherent" "POVM" fidelity off diagonal bound joint measurement consistency circuit compensation quantum state measurement calibration 2026
m4356  "error probability" measurement discrepancy "Ozawa" quantum bound sharp divergence POVM calibration probability tight bounds successive measurements cyclic subspace noise epsilon indicator function
m4357  Kirkwood Dirac two point measurement distribution overlap inequalities marginal quantum probabilities classical sequential error sharp bound trace quasiprobabilities equal outcomes
m4358  "Margentau-Hill" "agreements" approximate joint error probability sharp upper lower bounds Kirkwood-Dirac projector sequential quantum measurement coherence optimization
m4359  "measurement error" quantum noise complementarity projector valued POVM rank one Cauchy Schwartz calibration distance Werner Busch maximum lower bound approximate measurement
m4360  verification distinguishing POVM relative error correct probability wrong labels Hadamard test fidelity overlap diamond norm projective measurement entanglement Schmidt measurement closeness Cauchy
m4361  "Quantum perfect correlations" "approximate" Ozawa probability quantum observables equality projectors zero rms approximation noncommuting comparison 2026
m4362  discrimination coherent error rate POVM closest ideal measurement stochastic measurement errors approximate twirling Haar average confusion by coherences readout calibration
m4363  symmetrizing POVM estimation optimal tradeoff same label computational basis fidelity versus superposition phase measurement path information minimum error complementarity distinguishability d paths tight
m4364  path distinguishability coherence visibility tight symmetric multibeam interference relation optimal measurement guessing probability versus fringe detector discrimination Cauchy equality
m4365  multi-path interferometry probability of guessing which path versus match projector correct outcome guess phase identity tight trade-off complementary observables d arms detector states
m4366  "phase randomized" "projective measurements" Ozawa average error coherent readout interference accuracy reported labels weak interactions Hofmann reprojection dephased
m4367  "measurement error" "q-rms" noisy POVM qudit average projection noise disagreement weak value estimate distance disturbance Busch error profiles Ozawa operator formalism 2026
m4368  "measurement" "Hadamard test" verification fidelity measure d-outcome phase ancilla reference qubit readout calibration compare outcome Choi average channel verification phasing
~~~
