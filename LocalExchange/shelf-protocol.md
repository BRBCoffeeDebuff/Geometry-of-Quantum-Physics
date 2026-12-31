# 63F · Can a finite probe obey the peak cap through the entire return?

31 December 2026 UTC · [Source 9cd7e616](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9cd7e616b8e030fda9020af073896fb6c07f42fd) · [Plan](../RESEARCH_PLAN.md)

## Hypothesis and screen

Use a third **marked** state to hold the component that has to visit the single unmarked state in [63E](peak.md). Make rotations among marked levels with zero amplitude down. Use the same exactly inverting exchange for both signs of detuning before and after each free phase step. Include all phases including the scalar removed by a rotating frame. Count the time and integrated probability in each pulse, the energy of the probe and the fate of an old mark. Check conservation at the beginning and end on the entire device. A failed naive exponential interpolation is preserved in 63E.

* [Boscain and Mason, §III and proof of Prop. 3, pp. 3 and 6](https://arxiv.org/pdf/quant-ph/0502151#page=3), and [Simultaneous time-optimal control, §2 pp. 4–5 and Eq. 20](https://arxiv.org/pdf/1009.1077#page=5), [PRA 82](https://doi.org/10.1103/PhysRevA.82.013415), supply the two constant drives of opposite sign and the simultaneous inversions. Credit these results. We require a relative phase against two unaffected marked modes, which an inversion probability by itself does not specify.
* [Local control without leakage](https://arxiv.org/pdf/quant-ph/0404081#page=1) and [Dressed states for adiabatic transfer](https://arxiv.org/pdf/1512.03026#page=1), [PRL 116](https://doi.org/10.1103/PhysRevLett.116.230503), address intermediate leakage and extra control paths. [63D](arc-protocol.md) covers common-control task formulation, [63B](borrow-protocol.md) the distinction between kinds of energy conservation. Check the composition of exact swaps with the overlap paths and whether arbitrarily close finite-duration approximations preserve the mark cap identically. Selected publications and preprint versions only. Priority unestablished.

## Fixed tests

Primary design uses cap 0.25, eight steering updates after the initial arc. Frequencies $0.25,1.25$, midpoint auxiliary energy $0.75$. Bound the off-diagonal coupling in frequency units by 16 and the separate within-mark operations by 32. Include all gate durations. Recompile independently. Compare coherent propagation in four amplitudes against analytic arrival, probability cap and integral with exact segment integration. Use a second time solver and a separate peak sample refinement. Tolerance $10^{-8}$. Include two other caps, increased step and strength settings, an omitted exchange phase correction, a centered-gap error and a weak amplitude error. Verify the inversion on 32 additional parameters at seed 630601. Failure of the final distinction, cap violation or uncompensated final bare energy invalidates the proposed construction.

For the two ideal inputs compare the final yes rate, final down rate and random-time absence with the finite-duration predictions at 20,000 launches per rate. Allow 0.002 systematic bias and simultaneous sampling risk 0.001. Explicitly budget a separate dense-time audit capable of demonstrating a peak below a slightly looser 0.27 threshold, assuming the independent strength calibration.

## Search log

~~~text
site:arxiv.org simultaneous excitation inversion two opposite detunings symmetric two pulses exact transfer bang bang phase jumps spin saturation inversion bounded control
site:arxiv.org complete population transfer symmetric detuning sign flip half pulses opposite detuning composite pulse resonant transfer two spins
site:arxiv.org complete transfer two pulses spin detuning flip sign Rabi constant coupling magic pulse composite pulses complete population inversion
site:arxiv.org quantum state transfer via intermediate state maximum occupation leakage constraint auxiliary state quantum computation spare level embedded dark states
site:arxiv.org simultaneously controllability two detuned spins opposite offsets minimum time robust pulses phase tracking flip state inversion echo
site:arxiv.org coherent perfect inversion off-resonant two-level system constant pulse sequence detuning switching maximum Rabi exact transition half
site:arxiv.org quantum control arbitrary unitary constrained subspace leakage holonomic state population transfer swap shelving auxiliary levels
site:arxiv.org 2026 optimal time inversion two-level ensemble symmetric detunings two spins exact bang bang phases opposite
site:arxiv.org "bang-bang" "arccos" simultaneous spin inversion bang time opposite offsets Boscain Mason two switch selective inversion
site:arxiv.org composite pulses two bangs exact phase simultaneous inversion opposite detunings robust NOT gate phase coherent flip propagator
site:arxiv.org "Las Vegas" unitary phase oracle "swap" simulation bounded Hamiltonian continuous time control ancillary modes finite gates 2026
~~~
