# 32Y · Before allowing a graded receiver

28 December 2026 UTC · Source [dff1789](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dff1789b5b4cc65e435e7bea819909e82e8b6d59). Remove the sharp frequency floor in [32X](ratepurity-proof.md). In each frequency mix with one empty, unobserved mode. Read the number in all collected modes without resolving which one. Ask for a bound on purity and independent pair coincidences with finite response uncertainty.

## Prior work

* Degiovanni et al., [PRB 80, 241307, Eqs. (12)–(13)](https://arxiv.org/pdf/0907.2996), treat frequency-dependent linear coupling to a circuit and tracing emitted photons. [32V](filter-protocol.md) gives the cycle marking law for arbitrary efficiencies, including identical-mode multiplicity. [32W](purity-protocol.md) gives the sharp threshold joint amplitudes.
* [Optimised generation of heralded Fock states, discussion of idler filtering and heralding detector efficiency, pp. 16–18](https://arxiv.org/pdf/0909.4147) and Meyer-Scott et al., [Eqs. (22)–(23)](https://arxiv.org/pdf/1702.05501), treat how unobserved modes or imperfect detectors can alter a heralded state in other sources. See also [32X](ratepurity-protocol.md) for the overlap and spectral witness background. Screens included photo-detection, independent losses, vacuum coupling, calibrated witnesses and spectral filters. The splitter and partial trace are established quantum mechanics. Focus on whether the explicit diagonal bounds can survive finite errors. This indexed and PDF-based screen does not establish priority.

## Test

Use collection probabilities $d_j$ zero through 60, rising by 1/8 per harmonic through 68, then one forever. Compare the nominal profile with every response $\eta$ satisfying the weighted error $\sum_{j\ge1}|\eta_j-d_j|/j\le.001$. Also inspect .003 and .010 as deliberate stress tests. Explicitly test feasibility of specifying this tolerance with finite calibration. Seek a count and interference bound without imposing a maximum input energy. Keep detection after the splitter separate from the frequency response before number selection.

Compare the amplitude calculation with direct partition and binomial expansion at a smaller floor, including two quanta entering the same lossy harmonic. Check fixed grades, wave packets, a translated spectrum and phase loss. Hold out a nonmonotone perturbation. Require absolute error below $10^{-9}$. Certify the primary bound by rational inequalities with a proved infinite tail. Test one primary case, probability at least .820 of a single and 90% output efficiency. If a positive coincidence bound survives, apply the independent-copy rule of 32X, with .004 margins, .001 additional absolute bias for each recorded rate and 524,288 independent samples in each stage. Seed 3225000. Report weak or vacuous bounds as such.

## Search ledger

~~~text
n7011  partial mode dependent frequency filter electron quantum optics photon modes pure single conditional loss traced spectrum Hankel entanglement exact purity exponential attenuation high pass electron orbital phase
n7012  single photon spectral filtering herald number resolution nonunit detector inefficiency overlap bounds independent photon loss output frequency purity threshold Gram evidence
n7013  passive boson loss modes tracing over photons frequency dependent reduced density matrix exactly one surviving photon condition Fock spectral correlation bound
n7014  electronic edge electron photonic radiation dissipative filtering superposition coherent states single plasmon energy resolution pure frequency conversion quantum optics 2026
n7015  robust entanglement witness calibration detector efficiency Schmidt number fidelity spectral filters photon preparation bound systematic error uncertainty
~~~
