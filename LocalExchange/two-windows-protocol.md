# 61L · Can two timed probes turn the limiting argument into a finite check?

31 December 2026 UTC · [Source 2ec61f1c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2ec61f1cce8bc1e02376b02fc1fe165338ef6b57) · [Plan](../RESEARCH_PLAN.md)

## Candidate

Choose waveforms supported in two disjoint time intervals. Compare the mixed response with that of a delayed copy when only the older waveform has reached the receiver. Seek a local ordering condition requiring no total sensitivity calibration and a lower bound on the excess mean time if the trace is calibrated. The target is the measured off-diagonal response between this pair, not necessarily a global bound on all modes.

## Prior results

* The [same delay inequality as 61K](purity.md) and positivity of a two-by-two compression are the starting point. See [Moslehian, Kian and Xu, Banach J. Math. Anal. 13, 726 (2019), Theorem 5.1 and Proposition 5.14](https://arxiv.org/pdf/1904.08680#page=8), [DOI](https://doi.org/10.1215/17358787-2019-0019). Scalar Cauchy–Schwarz and Schur complementation already give the two-mode comparison. The remaining question is whether this observed cross term forces slack in the one-sided mean-lag bound.
* [Xu et al., Adv. Photon. 3, 066001 (2021), Eqs. 8–10](https://arxiv.org/pdf/2111.10325#page=8), [DOI](https://doi.org/10.1117/1.AP.3.6.066001), directly measure off-diagonal detector elements using sequential operations. [Widomski et al., Optica 11, 926 (2024), Eqs. 1–3](https://arxiv.org/pdf/2308.05523#page=2), [DOI](https://doi.org/10.1364/Optica.503095), discuss detecting time-bin superpositions. Here ordinary phase cycling suffices to read the quadratic form. The readout method is established.
* [61J](coherent-protocol.md) and [61K](purity-protocol.md) list the causal shift, mode decomposition and continuous time-density precedents. The indexed search included later detector tomography, phase probes and stability questions. No claim of novelty from an unsuccessful exact match.

## Proposed tests

Set the time unit to the largest positive delay and $w=1/4$. Use unit rectangular modes in the first and tenth twelfths of this interval, with a test delay of eight twelfths. For calibration examples use early and late responses 0.20 and 0.05 and an early shifted reference 0.20. Add real cross response 0.08 without changing these values. Compare raw single-probe readings, a four-phase reconstruction, and the open and delayed readings on the normalized input proportional to late minus 0.4 times early. Hold out imaginary cross response. Compare with continuously ordered translated-window mixtures and random coherences. Check any inferred minimum lag against their exact means. Absolute tolerance $10^{-9}$ on matrix and phase identities. Report any failure of an overly broad inference. As a single illustrative rejection test take 100,000 independent scheduled unit probes per arm setting of the real control, with absolute systematic error at most 0.002 per rate. Reject ordering above delayed minus open frequency 0.016. Calibrate a linear single-excitation reading for this purpose.

## Search log

~~~text
temporal mode trace class operator finite measurement time response mean lag fidelity efficiency upper bound temporal coherence two pulses off diagonal trace norm photodetector quantum time projection
detector tomography partial POVM efficiency temporal mode coherence bounds interference two time bins maximum eigenvalue detection measurement tomography finite set phase probes
shift domination positive operators coherence bound off diagonal positive block matrix Cauchy Schwarz trace class norm Schatten integral concentration Gerschgorin
site:arxiv.org partially coherent filter photon temporal modes maximum transmission heralding purity single photon detector jitter coherence quantum pulse gate bounds 2026
site:arxiv.org trace norm positive operator off diagonal block matrices Cauchy Schwarz positive semidefinite gentle measurement lemma quantitative stability projection inequalities
minimum mean optimal staircase distribution stability inequality excess first moment distance total variation density shifts one-sided upper bound
site:arxiv.org positive 2x2 block matrices characterization positive contraction generalized Cauchy Schwarz positivity Ando theorem square root
site:arxiv.org direct characterization off-diagonal elements POVM tomography coherent measurement probing superposition off diagonal elements quantum detector
site:arxiv.org optical measurement off-diagonal detector tomography time bins single-photon superpositions time resolved detector temporal reconstruction coherence visibility experiments 2025
~~~
