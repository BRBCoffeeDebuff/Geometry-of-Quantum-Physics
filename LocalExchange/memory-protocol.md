# 61H · How fast can a causal receiver protect optical order against an unknown delay?

31 December 2026 UTC · [Source 9739f012](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9739f012801b2fa8c44598dcae4083b18f18a3fe) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Keep [61G](delayed.md) and remove its incremental gain bound. Before the arbitrary monotone decision, require a common causal nonnegative convolution of the incident **power**. Find the exact condition on that measured impulse response to prevent any apparent enhancement for every nonnegative input and any relative filter delay in $[0,D]$. Minimize the mean lag of the impulse response subject to this protection. Check the reverse sign and whether a single time scale is enough.

## Screen

* [Benvenuti and Farina, Positive dynamical systems, p. 6 of author manuscript](https://iris.uniroma1.it/retrieve/d521851c-1476-4aef-bff2-29b68e1725e3/Benvenuti_postprint_Positive-Dynamical_2023.pdf.pdf#page=6), [Int. J. Control Autom. Syst.](https://doi.org/10.1007/s12555-021-0563-5) recall that external positivity of a linear time-invariant system is equivalent to a nonnegative impulse response. Apply this standard test to the difference of the open and delayed responses. [Spieler, Heidelberg detector notes, IV, p. 90](https://www-physics.lbl.gov/~spieler/Heidelberg_Notes/pdf/IV_Signal_Processing.pdf#page=90) discuss single-time-constant integration and triggering. A finite rise time or a fitted decay time alone need not guarantee pointwise ordering of two responses.
* [Geng and Viswanath, Theorem 4, Eqs. 43–44](https://arxiv.org/pdf/1212.1186#page=9), [ISIT 2014 paper](https://doi.org/10.1109/ISIT.2014.6875258) obtain an optimal staircase density for mean absolute displacement on the full line under two-sided multiplicative translation constraints. Setting their $\exp(-\epsilon)=w$, $\Delta=D$ suggests the candidate mean $D\sqrt w/(1-w)$ and breakpoint $D\sqrt w/(1+\sqrt w)$. Treat both the shape and constants as prior art. Their symmetric result alone does not show optimality for a causal kernel constrained in only one direction. Test this larger class without assuming a decreasing density.
* See the [optical timing screen](delayed-protocol.md) for distinction from postselected coincidence tests. Follow-up searches on causal convolution, detector electronics, nonnegative delay distributions and the earlier optimization are limited to indexed literature. A direct derivation is preferable to any priority inference.

## Predeclared comparison

Take $w=0.98$ and also test 0.1, 0.5 and 0.9. Compare a single exponential with the optimum. Approximate the continuous first moment by a separate discrete optimization, enforcing only forward comparisons on a grid. Avoid truncating the required response tail at a hard boundary. Check refinement in time and in the number of tested delays. Compare direct convolution of arbitrary pulses with the inequality on impulse responses, tolerance $10^{-9}$. Retain an equal-mean counterexample, a wrong-sign case and a broken tail. Identify what protects the 61E all-pump criterion and what would require another calibration. Mean response lag, timing of a registered click and action paid to a detector remain different quantities.

## Search log

~~~text
positive linear systems impulse response nonnegative if and only if externally positive theorem Farina Rinaldi convolution delayed dominance
RC impulse response causal exponential leaky integrator detector pulses compare timing shift delay monoexponential decay constant superposition convolution threshold photodetector pulse physics
polarizer no enhancement Clauser Horne detector timing response function delay exponential filtering causality threshold classical wave gate photon polarizer time difference 2026
positive impulse response differential inequality decay rate lower envelope delayed convolution exponential time constant monotonicity positive state-space systems Metzler off diagonal
control externally positive two positive systems dominance impulse response pointwise ordering time lag comparison positive linear systems shifting
causal detector response photon timing mismatch filter before threshold exponential response shaping discriminator physics timing optical gates 2025 2026 arxiv
one sided exponential staircase distribution minimum expected delay mean cost positive shifted distributions one-sided likelihood ratio geometric staircase optimal absolute error Geng Viswanath
one sided delay distribution optimal mean staircase minimum latency unidirectional additive noise one sided ratio bound shift distribution expected delay geometrical impulse response to delay
minimum mean nonnegative density k(t+d) greater k(t) staircase one sided delay optimal geometric staircase shift distribution half line first absolute moment delay
site:arxiv.org stochastic distribution staircase optimal expected absolute loss "Geng" gamma staircase epsilon expected absolute value
optimal response function positive convolution shift multiplicative bound all delays staircase geometric distribution exponential density expectation minimum latency impulse response attenuation
'The optimal mechanism in differential privacy' Geng Viswanath staircase optimal error IEEE transactions doi
'Positive dynamical systems new applications old problems' Benvenuti Farina doi positive 2023
one-sided delay optimal first moment staircase exponential impulse response constraints one-sided delays uniform shift ratios positive kernel optimal latency causal exponential 'staircase' timing 2026
~~~
