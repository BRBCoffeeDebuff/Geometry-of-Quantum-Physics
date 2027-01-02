# 84E · Can one receiver tell which field is gated when the drive phase is unknown?

2 January 2027 UTC · [Source e967a4d1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e967a4d111e588789b6a8eb15c33529b093486b5) · [Plan](../RESEARCH_PLAN.md)

## Narrow claim and overlap

[84D](workwindow.md) relies on a fixed multiplication in the half-integrated field of [33H](../ActionScale/credit-proof.md). First compare equal incident power tones on either side of a fixed receiver, without crossing zero. Ask which calibration is needed. Then compare two pairs arriving at that same receiver, one with a negative-frequency contribution. Can random input signs and the complex square of the single output reveal a phase difference between gating the raw field and gating the retarded half integral, even with unknown real gains and an arbitrary common receiver phase?

* [Hendry et al., (1)–(3)](https://arxiv.org/pdf/2507.03491#page=2), July 2025 manuscript, show the phase sensitivity of overlapping positive and negative frequency terms in temporal diffraction. Publication status not verified. [Microwave amplification, non-degenerate scattering matrix p. 3](https://arxiv.org/pdf/1801.10115#page=3), [PRB](https://doi.org/10.1103/PhysRevB.98.045405), gives conjugated and phase-dependent response in a different physical system. [Manley–Rowe relations following (37)](https://arxiv.org/pdf/quant-ph/0204089#page=6), [PRA](https://doi.org/10.1103/PhysRevA.66.033808), illustrate flux versus energy normalization.
* The real-signal conjugation identity, extraction of cross terms by signs, and the quarter phase between the two frequency signs of a half integral are known. [84D screen](workwindow-protocol.md) addresses what changes when an analytic-envelope approximation fails. [83G](turngain.md) specifies the classical gate. The proposed comparison concerns the relative phase of **two sign-weighted complex second moments** observed at a single fixed frequency. Looked for direct applications, phase cycling, sideband thermometry, pump-phase cancellation, temporal diffraction and later citations. Partial texts and selected papers, no priority claim.

## Tests

Use normalized carrier 5.25 with harmonics 3 and 8 of an unknown real control. Probe tones 8.25 and 2.25, then 13.25 and 2.75. The primary comparison tags all four at once with independent equiprobable signs. Use a gate .5 plus cosines with amplitudes .22 and .24 and changing phases. Simulate a fixed complex receiver gain, additive bounded noise and 100,000 independent launches. Clip the measured complex output to radius .60. Use 1% total sampling error and additional .001 complex bias per mean, with a rule that can abstain under weak response. Compare the raw, retarded and advanced cases. Try unknown incident power gains, one extra uncalibrated phase, output phase scrambling, a missing harmonic and a held-out carrier. Require time-domain Fourier simulation and direct conversion coefficients within $10^{-10}$ in resolved tests. Compare sampled means within six standard errors. Track what survives without an absolute frequency-power calibration.

## Search log

~~~text
optical frequency conversion modulator Manley Rowe photon flux watts raw field calibrated sideband ratio upper lower sideband gain detector quantum electro optic
optical single sideband modulation energy action amplitude asymmetry lower upper frequency conversion exact photon flux power correction beyond envelope
phase sensitive signal idler sum phase conjugation calibrated phase heterodyne three wave mixing negative frequency frequency conversion pump phase cancellation self reference
site:arxiv.org negative frequency mixing phase conjugation modulation negative frequencies phase quadrature Bogoliubov oscillation parametric amplifier phase pump calibration
site:arxiv.org quantum electro optic modulators amplitude imbalance lower upper sidebands "photon" "frequency" frequency dependence coupling impedance field normalization photon number
site:arxiv.org fractional Hilbert transform phase response causal fractional derivative frequency sidebands modulator scaling amplitude phase test retarded half derivative
site:arxiv.org "Manley-Rowe" frequency conversion "photon flux" transducer conversion efficiency power
site:arxiv.org phonon microwave nondegenerate parametric amplifier phase conjugation pump phase signal idler phase scattering matrix formula
site:arxiv.org "negative frequencies" phase conjugation temporal reflection electromagnetic scattering experiment phase of wave time reversal
site:arxiv.org optical sideband asymmetry heterodyne thermometer relative gain calibration common detector optomechanical power sidebands classical noise
"Manley-Rowe" amplitude sidebands "electro-optic" quantum model phase modulation normalization photon number unitary power
"phase" "frequency" pupil coherent convolution gates test response fractional derivative half-order impedance constant phase element 45 degree calibration
phase cancellation anomalous correlator conjugate heterodyne two sidebands temporal diffraction beating pseudocovariance sum frequency optical gate phase cycling
"Effects due to generation of negative frequencies during temporal diffraction" Hendry DOI 2026
phase cycling four independent signs lock in detection orthogonal array cross terms optical spectroscopy product phase referencing nonlinear
site:arxiv.org sidebands phase sensitive heterodyne anomalous correlations pseudocovariance positive negative frequencies parametric amplifier pump phase conjugate
~~~
