# 88K · Can a single differential phase replace the whole binary sweep?

2 January 2027 UTC · [Source ff2f024c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ff2f024cdd421523963b9bbd8cedb040ec1be5ce) · [Plan](../RESEARCH_PLAN.md)

## Small claim

For two shares $(x,1-x)$ and gains $(p,1-p)$, use a separate two-arm probe of the signed difference $p-x$. Let the two arms accrue a relative phase proportional to that difference, then recombine once. No center, inverse or computed frequency ratio. Compare the sign of measured powers, the average photon label on uniform independent $x$, and the ordinary binary analyzer with probability $p$. Try to optimize the worst discrepancy over all fixed one-pass phase scales. Check whether *any* bounded response of the difference alone can remove that discrepancy with a continuous readout. Specify exactly where this is a new apparatus and where a hidden classical preparation remains.

## Prior

* [McMichael, Dushenko and Blakley, §II and Eq. (2)](https://arxiv.org/pdf/2105.02327#page=3), [Rev. Sci. Instrum.](https://doi.org/10.1063/5.0055630), give the familiar oscillatory Ramsey readout with visibility and decoherence. [Interferometric binary phase estimations](https://doi.org/10.22331/q-2025-04-18-1713), Quantum 9, 1713, extracts binary phase information in a different measurement task. No novelty claim for a two-wave frequency comparison.
* [Aerts and Sassoli de Bianchi, pp. 14–15, Figs. 1–2](https://arxiv.org/pdf/1401.2647#page=14), arXiv version, give the uniform break on a segment. The single-setting selection law including Kadri is [prior](../COMPARISON.md). [74Q](turnclock.md) already replaces a frequency encoder by an intensity comparison. [79G](validfits.md) checks the endpoints for affine fits: here an unknown translation of the same response is averaged over a segment. No assumption of affine conditional probabilities.
* A programmable classical shift and an autonomous intensity coupling are separate assumptions. See [Dove, Chudzicki and Shapiro, abstract and §I](https://arxiv.org/pdf/1410.0663), [PRA](https://doi.org/10.1103/PhysRevA.90.062314), for phase noise in continuous-time optical cross-phase modulation. Public searches included later optical work, threshold and comparator language. No claim that an ideal cross-Kerr device supplies the shift.

## Checks

Primary 70/30. Hold out 25/75, .01, .5, .99 and both extreme gain limits. Test a short phase, the proposed minimax scale, $\pi$, and a longer wrapped phase. Compare actual complex two-arm evolution and a separate analytic integral. Verify conservation, the worst-case location and an independent scalar search to $10^{-8}$, numerical integrals to $10^{-8}$. Include an explicitly nonmonotone bounded readout to test any general statement. No counting noise in the quadrature. Compare a new programmed photon experiment with a standard analyzer at fixed gain and complete recorded outcomes.

## Search log

~~~text
binary phase comparator Ramsey interferometry sign unknown frequency bounded interval sine window phase estimation minimum frequency one photon reference analyzer
site:arxiv.org direct optical frequency comparator differential phase two arm freely evolving modes Ramsey Mach Zehnder sign detuning one photon multipass
site:arxiv.org adaptive Ramsey frequency estimation local oscillator detuning ambiguity bounded prior phase Bayesian estimation 2026 clock
site:arxiv.org cross Kerr all optical intensity comparator two fields single photon phase shift balanced nonlinear Mach Zehnder comparison powers
site:arxiv.org interferometric intensity comparison two waves cross phase modulation sign coherent probe non demolition optical comparator
site:arxiv.org Mach Zehnder comparison photon number difference optical Kerr medium two arms QND difference phase shift
"all optical comparator" cross phase modulation optical intensity comparator integrated interferometer Kerr input reference threshold operation
site:arxiv.org uniform hidden variable Born rule binary comparison measurement response uniform random number threshold Bell Kochen Specker qubit
site:arxiv.org geometric Born probabilities universal hidden measurement simplex dichotomic quantum threshold Sassoli Aerts elastic qubit
site:arxiv.org phase measurement single photon probability crossover detector frequency chirp minimal path Born rule hidden phase variable photon timing
site:arxiv.org intensity difference to phase transducer optical interferometric threshold two mode Ramsey free differential evolution reference density action
site:arxiv.org limitations cross Kerr gate single photon nonlinear phase shift multimode Shapiro causal noise 2026 weak probe QND
site:arxiv.org sign approximation hidden measurement qubit "Born" uniform variable threshold apparatus difference comparison transition width linear probability
site:arxiv.org quantum optical phase measurement binary probability average random offset visibility sine response threshold comparison Ramsey phase estimation
site:arxiv.org "The Unreasonable Success of Quantum Probability I" 2014 Sassoli universal measurements uniform hidden variables threshold DOI
site:arxiv.org finite energy geometric quantum measurement hidden variables "Born rule" threshold auxiliary random field measurement residual comparing gains
site:arxiv.org Ramsey signal average over random detuning uniform sinc lineshape Ramsey contrast interferometry homogeneous
site:arxiv.org "interferometric binary phase estimations" 2026 query complexity subsequent work
site:arxiv.org cross Kerr single photons "Phase-noise limitations" subsequent work 2026 quantum phase gate cavity
~~~

## Supplemental screen before the checks

Extend the one-pass check to every input and binary measurement on a two-eigenvalue phase shift with fixed controls. The endpoint test corresponds to distinguishing two mixtures as in [88C's score-operator comparison](zzcopies.md). The extra search included unknown phase and channel discrimination. [Sacchi's Pauli-channel comparison](https://arxiv.org/abs/quant-ph/0506072) concerns a Pauli mixture. Our simple harmonic bound can be checked without diagonalizing any channel. Exclude any additional disclosure of the gain or share to the receiver.

~~~text
minimum error phase discrimination uniform phase interval semicircle qubit binary measurement Helstrom sine cosine phase estimation single use
site:arxiv.org discriminating two phase shifts uniform random offset phase diffusion noisy interferometer qubit optimal Helstrom random phase
site:arxiv.org discrimination random unitary qubit dephasing channels prior phase estimation minimum error one query ancilla Pauli
site:arxiv.org "optimal" quantum discrimination phase shift channels binary classification unknown reference interval phase families common noisy qubit
~~~
