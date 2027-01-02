# 66S · Can a third port expose the mismatch at just one total brightness?

31 December 2026 UTC · [Source 9e12444e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9e12444eeaaa2c22f1db8d01f684a2be7241789a) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior

Keep 66Q's independent, fixed, identical, phase-insensitive quantum receivers. Require the three probabilities of a sole mark to have the prescribed power ratios, including all other trials in the test. First vary the split over one open set with fixed total, then try **one** split in the presence of a separate high one-photon calibration. Seek a uniform quantitative statement even if some high-number pulses never make a mark. Test how much monotonicity would buy.

* [La Cour and Williamson, Eqs. (67) onward and Fig. 6](https://arxiv.org/pdf/2004.08749#page=17), [Quantum](https://doi.org/10.22331/q-2020-10-26-350), already consider multiple modes and conditional single detections. [56K](../OpticalStates/continuousports-protocol.md) tests a different, unconditional three-reader error. There are no paths being opened or closed for higher-order interference here. The elementary ratio cancellation is related to independence of irrelevant alternatives.
* [Bohmann et al., detector calibration](https://doi.org/10.1103/PhysRevA.95.033806) uses coherent probes to characterize click devices. For general Poisson mixtures with bounded photon yields see [Tsurumaru, Soujaeff and Takeuchi, Theorem 1 and Eq. (12)](https://arxiv.org/pdf/0710.4989#page=6), [PRA](https://doi.org/10.1103/PhysRevA.77.022319), and [Wang and Chau, Eq. (4)](https://arxiv.org/pdf/2610.04581#page=3), preprint. Positivity of finite differences for power series with nonnegative coefficients is elementary. Here one compares the closed form imposed on three local blank probabilities by equal sole-mark odds per power with what those coefficients allow. Public searches of later work, optics and discrete choice provide no assurance of originality.

## Comparison fixed before calculation

Set local means $h,2h,3h$ with $h=.25$, total 1.5. Assume vacuum always blank and one-photon mark probability at least .99. Higher coefficients arbitrary in the unit interval. Use the third forward difference of $e^xB(x)$ at zero to seek a **uniform** gap. Check the balanced split, the 66R construction at its own total one, plus an ideal independent counter and one which reports exactly one photon only. Test a loss of efficiency, .5. Keep any unsuccessful bound. Treat nondecreasing mark probabilities as an additional, separately labelled hypothesis.

Record all eight patterns. Score $P_j/j-P_1$ for $j=2,3$, where $P_j$ is unconditional probability of a sole mark at port $j$. Compare with zero using 20 million independent launches, seed 66019. Reject if either absolute sample score exceeds .0016 allowing .0003 systematic uncertainty per score. Report whether the uniform result actually gives power. Check product predictions against direct number summation to $10^{-10}$ and give analytic or interval bounds for any universal conclusion.

## Search log

~~~text
site:arxiv.org "Emergence of the Born rule in quantum optics" multimode Eq. probability threshold single detectors 3 modes odds
site:arxiv.org multipath three path Born rule coherent states nonlinear photodetectors higher order interference Sorkin fake detector nonlinearity calibration click detectors
site:arxiv.org three path optical Born rule nonlinear detector single click conditional probability threshold postselection shared phase absence of coincidences dimension 3
site:arxiv.org Luce theorem three alternatives odds independence irrelevant alternatives proportional weights probabilities conditioned Bernoulli exactly one success
site:arxiv.org photon number tomography decoy coherent state upper lower bounds different intensities analytical constraints detector probabilities nonnegative photon number
site:arxiv.org robust self testing coherent probes bounds convex detector tomography click detector calibration POVM few coherent states photon number
site:arxiv.org "decoy" coherent source photon number detector tomography bounds arbitrary measurements vacuum detection efficiency positivity reconstruction click 2025 2026
site:arxiv.org finite difference inequalities absolutely monotone Poisson transform photon number yields coherent probabilities three intensities nonnegative third finite difference
site:arxiv.org photons three intensities decoy analytical arbitrary bounds yields divided difference Vandermonde linear constraints higher photon number
~~~
