# 73Z · Can one finite return expose an angle change hidden inside a divider?

1 January 2027 UTC · [Source 6005c269](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6005c269a2663556d629e379799c122186f1b6e0) · [Plan](../RESEARCH_PLAN.md)

## Scope and originality

For the two-stage pure calibration of [73Y](ordertrace.md), test the norm of a missing tangent. Use an ordinary intensity derivative, a measured second moment of its imbalance, and a return probability after a known finite tilt and inverse preparation. Assume a bounded spectral interval for that control. Seek sharp bounds on the squared speed from one return, then bounds on its disagreement with the imbalance. Check whether reversing just the visible part is enough to protect the mixed slope. Compare the same hidden-sign control with a memory in a separate coherent register.

* [Barndorff-Nielsen and Gill §2, pp. 4–5](https://arxiv.org/pdf/quant-ph/9808009#page=4), [J. Phys. A](https://doi.org/10.1088/0305-4470/33/24/306), characterize equality of classical and quantum Fisher information. [Variational Quantum Metrology with Loschmidt Echo, Eq. (2)](https://arxiv.org/pdf/2211.12296#page=2), preprint version accessed, uses small changes in a return signal to extract the same metric. The variance and the use of an echo to measure it are established.
* [Mandelstam–Tamm and bounded spectrum speed limits, pp. 1–2](https://arxiv.org/pdf/2206.14803), [PRL 129](https://doi.org/10.1103/PhysRevLett.129.140403), discuss speed from variance and a dual bound using distance from the upper energy. Here invert one finite return at known width to bracket the variance. Include both attaining laws and the first possible fold in phase. The small-angle limit and the usual speed lower bound are prior material.
* General differentiation with band-limited signals is well studied. [Theis, Eq. (5) and Theorem 2.33](https://arxiv.org/pdf/2207.01587), [Quantum 7](https://quantum-journal.org/papers/q-2023-07-11-1052/), discusses a full shifted sampling rule and limitations on exponential tails. The proposed test uses one finite setting with a range of possible answers.
* Search covered characteristic functions, echo sensing, information loss, time reversal and subsequent speed limit work. Indexed results and selected papers. No priority inference.

## Freeze comparisons

For a horizontal derivative and a centered calibrated imbalance X, test the error in twice the derivative minus X times the input. Separate independent calibration of the first derivative from the echo measurement. Use half and one-and-a-half amounts with and without the latent sign of 73X, and an orthogonal memory that leaves the path state unchanged under the first control alone. Test commuting downstream transport with a changed mixed response. Test the entire return and a projection onto the original visible path. Include a fast control outside the asserted spectral interval.

Test random bounded generators, distributions attaining either endpoint, central differences, a deliberately mixed return and the limit near a revival. Check exact moments to $10^{-9}$ and derivatives after refinement to $10^{-6}$. Primary test at tilt .8 with independently fixed imbalance moment and slope .75 and .002 total rate bias. Reject a vanishing full tangent error for excessive failure probability, one-sided size .001 with Hoeffding. Use 512 and 8,192 launches (second primary), seed 73026. Simulations within five standard errors plus .0001. Use every trial. Check whether this can be an independent calibration on an uncontrolled environment.

## Search log

~~~text
general parameter shift rules bounded generator spectral interval exact stochastic differentiation bandlimited functions proper shift rules infinite Fourier Theis Nyquist rule 2026
site:arxiv.org quantum geometric tensor norm fidelity measurement Berry curvature via return probability inverse evolution phase pure state generator simple method
site:arxiv.org Fisher information saturation test pure state conditional fidelity speed variance derivative equality nonclassical measurement
site:arxiv.org inverse evolution return test out of time order echo fidelity estimates Fisher information mixed states Loschmidt echo generator variance
site:arxiv.org quantum fisher information information loss due to coarse graining hidden environment purification conditional variance measurement statistics optimality
site:arxiv.org quantum parameter shift bandlimited derivative operators optimal cost shifts support Theis Nyquist smooth oversampling bandwidth
site:arxiv.org "parameter-shift" "unbounded" cost distance heavy tails quantum gradients stochastic bandlimited oversampling Fourier extension
Fisher information equality measurement optimum tangent pure states local parameter derivative hidden label measurement record quantum systems Barndorff Gill adaptive
"Fisher information" "Loschmidt echo" quantum metrology echo based readout Hosten Pezze PRL time reversal fidelity short time expansion formula
"quantum Fisher information" "return probability" measurement inverse dynamics projector saturation fidelity echo bound Uhlmann Gaussian quantum metrology
"Measuring" "quantum geometric tensor" Berry curvature phase interferometry experiment multi parameters metric local 2026
"fidelity susceptibility" Loschmidt echo speed bounds finite time lower upper generator variance cosine sinc QFI survival probability 2026
site:arxiv.org "quantum Fisher information" "Loschmidt echo" fidelity susceptibility variance metrology quantum echoes time-reversed evolution
"information loss" coarse-graining Fisher score variance data hiding quantum measurement saturation equality geometry angle measurement Hellinger mixed state
"proper" shift rules quantum evolution "exponential" Nyquist parameter shift decay Theis 2025 approximate sample complexity
"Nyquist shift" generalization 2026 higher derivative parameter-shift costs truncation light tails quantum gradients
sharp upper bound on energy variance from survival probability time bandwidth energy gap sin reverse quantum speed limit variance sinc Fleming Budiyono
"energy variance" "upper bound" survival probability bounded spectrum reverse Mandelstam Tamm inequality fidelity quantum speed limits trigonometric variance
classical "variance" upper and lower bounds characteristic function absolute value bounded distribution sin inequality sharp support cos Feller var char bound
"survival probability" "spectral width" "variance" sinc maximum bound signal time quantum speed limit energy gap minimum fidelity
site:arxiv.org "reverse" quantum speed limit time independent pure states energy variance fidelity Mandelstam Tamm reverse certainty 2026
site:arxiv.org bounded spectrum survival probability lower upper variance two measurements sharp energy quantum speed limits Fleming
"variance bounds" characteristic function modulus limited support probability cos variance positive trigonometric moment extremal mass
"upper bound on the quantum Fisher" fidelity "spectral" pure state finite difference angles Loschmidt echo reverse metrology second moment
~~~
