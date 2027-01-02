# 84F · Can the quarter turn survive unknown reciprocal line phases and losses?

2 January 2027 UTC · [Source 052d8115](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/052d8115d991d25895646ea2b056da7d7fe00aea) · [Plan](../RESEARCH_PLAN.md)

## Candidate comparison

The cable failure in [84E](foldedsigns.md) allowed independent input phases and a fixed receiver gain. Use the same reciprocal connection in both directions at each frequency, between a calibrated instrument plane and a modulated reflection. Require a stable real multiplier between phase-cycled trials. Try ratios of interchanged power-wave transfer coefficients for the magnitude exponent, and a product of five complex coefficients involving conjugate response at the fundamental for phase. Check unknown amplitudes, phases and clock origin. Do not assume reciprocity of the frequency converting device itself.

* [Andrews et al., Fig. 3 and scattering comparison](https://arxiv.org/pdf/1310.5276#page=4), [Nature Physics](https://doi.org/10.1038/nphys2911), measure frequency conversion in both directions with external losses. [Vector-mixer calibration](https://helpfiles.keysight.com/csg/m9485a/applications/freqoffset/vector.htm) and [mixer calibration note](https://www.keysight.com/us/en/assets/7018-01171/application-notes-archived/5988-9642.pdf#page=9) are prior engineering practice. Conventions for photon flux and power must be kept separate.
* [Interferometric invariants Eqs. 14–16](https://arxiv.org/pdf/2108.11399#page=6), [PRD](https://doi.org/10.1103/PhysRevD.105.043019), combine complex products to cancel antenna gains. The abstract method of phase cancellation is established. The signs here come from the same reciprocal instrument line appearing at two frequencies as well as a negative-frequency contribution. See [84E screen](foldedsigns-protocol.md) and prior three-wave mixing work [signal-idler cancellation](https://arxiv.org/abs/1301.1696). Searched later work in closure phase, calibration and parametric conversion, partial full-text coverage. No priority claim.

## Fixed tests

Use modes 1, 2, 3 with unknown complex reciprocal factors between .60 and .97 in modulus. Real periodic gate .5 with cosines at the clock and its second harmonic, amplitudes .24 and .20. Split each real-linear response by probing both quadratures. Compare transfers from 1 to 3 and back. Try the phase of the product of responses from −1 to 1, 1 to 3 conjugated, 2 to 3, 2 to 1 and 2 to 2 conjugated. Check raw, retarded and advanced coordinates, missing drive, extra harmonics, shifted gate clock, a common delay, a nonreciprocal line and the lack of a cross-frequency phase reference. Test discretized real signals independently of the product. Require $10^{-10}$ deterministic agreement in the resolved regime.

Use 2,000 independent cycles of six phase settings for the main test with bounded complex read noise of radius .025 per phasor and .001 systematic complex response error after demodulation. Plan a simultaneous 1% confidence test, with abstention near zero. Examine whether reversing the path adds physical knowledge or just a different assumption.

## Search log

~~~text
site:arxiv.org frequency converter calibration-free reciprocal detection bidirectional frequency conversion efficiency geometric mean output loss unknown cable displacement scattering power photon flux
frequency translating devices mixer characterization reciprocal phase calibration forward reverse vector network analyzer single sideband reciprocal trust independent conversion measurement
site:arxiv.org phase conjugate conversion interferometry pump phase closure loop frequency conversion forward reverse synthetic frequency dimensions calibration
site:arxiv.org vector network analysis calibration reciprocity cable gains bilinear invariants closure trace interferometry arbitrary stations baseline reversal scalar
site:arxiv.org phase conjugating amplifier frequency translating reciprocity Manley Rowe transformation phase scattering matrix time varying Floquet sign negative channels reciprocity
site:arxiv.org frequency conversion ratio calibration power unknown efficiencies sideband symmetry lower upper measurements scattering matrix reflected phase microwave optical
site:arxiv.org sum difference frequency parametric microscopy receiver systematic phase vector mixer phase measurement sign conjugation calibration negative frequency
site:arxiv.org "closure invariants" "closure phases" gains Abelian gauge radio interferometry corrupted visibilities
site:arxiv.org coherent cancellation three wave mixing phase conjugation sum frequency generation phase nonreciprocity graph gauge loops pump phase parametric drives
"vector mixer" "reciprocal" phase calibration frequency converting devices network analyzer Keysight reciprocal mixer phase measurements loss deembedding
site:arxiv.org reconstructing scattering matrices phase sensitive frequency converters parametric amplifier network calibration reciprocity unknown lines phase response
"phase closure" "mixers" phase calibration sideband phase reverse vector measurement frequency converter
~~~
