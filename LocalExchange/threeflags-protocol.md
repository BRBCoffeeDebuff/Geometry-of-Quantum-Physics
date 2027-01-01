# 75S · Can just three arm readings rule out the steady drive with useful tolerance?

1 January 2027 UTC · [Source 7e4f3b81](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7e4f3b81752707bc3d4ac83d1b6aed8f62e682e4) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Use one fixed pair of visible arms, fresh launches, one readout per launch, no inverse, no observation of the partner. Seek a lower bound on the mean variance of a constant generator when the three labels are $0,1,0$ at times $0,1,9/4$ in units of the shortest interval. Try to attain the exact minimum and identify how precise the arm test needs to be. Compare to a two-mode controlled rotation, to equal intervals and to the four-time design in [75R](finiteclock.md).

* The [previous literature review](finiteclock-protocol.md) covers the general energy-constrained time series problem, many orthogonal clock states and extremal spectral measures. In particular [Manos et al., Eq. (13) and §III E](https://arxiv.org/pdf/2507.06912#page=12) cover a general energy variance test with unknown measurements. The two outer states here may overlap, unlike a clock required to distinguish three ticks.
* [Chau, Phys. Rev. A 87, 052142](https://doi.org/10.1103/PhysRevA.87.052142), [p. 3, construction and proof of a polynomial minorant of cosine](https://arxiv.org/pdf/1301.0185#page=3), exemplifies contact inequalities using moments to constrain a survival amplitude. [Vandenberghe, Boyd and Comanor, p. 4405](https://stanford.edu/~boyd/papers/pdf/prob_bnds.pdf#page=2) recall general linear duality for problems over measures. We use two prescribed zeros of one characteristic function and a second moment, seeking a small analytic inequality with noisy visible labels.
* Searched prescribed zeros, spectral weights, multiple orthogonalization, survival amplitudes, unequal times, clock cost and trigonometric minorants, including recent work. Public text and indexes only, no priority claim.

## Comparison before derivation

Choose the 5/4 interval ratio now. Keep the [75R](finiteclock.md) target spread of 1.8 in inverse units of the first interval and require an improved positive error tolerance. Seek an exact extremizer, test it by matrix evolution, check a distinct spectral minimization and try an ordinary fixed two-mode drive. Change to equal intervals, remove a time and try an over-budget control. Check all axes and probabilities to $10^{-8}$ and prove or explicitly leave open any nonnegativity problem between sampled frequencies.

Select one test at one-sided risk .001 for the three predeclared labels at $0,1,9/4$. After deriving the allowance, fix the sample count and tolerances before 20,000 simulated experiments, seed 75019. Count missing events as errors. Assess the gain over 75R on every variant including the unsuccessful ones. Do not infer microscopic physics from the engineered control.

## Design after derivation, before simulations

With spread at most 1.8 at least one wrong-arm rate must exceed .00068 in the ideal model. Bound absolute calibration bias by .00003 per rate including time and readout. Thus at least one observed rate is above .00065. Use 65,536 independent launches per time. Reject only when every time has at most 20 failures. A lower-tail Chernoff bound at mean 42.5984 gives risk below .00057. Simulate the relaxed null, ideal switched model, total failure rates .000001, .0001, .0002 and .0004 under the alternative, the fixed fast imitation, and an example with missed detections. All additional timing ratios are exploratory.

## Search log

~~~text
"orthogonalization" "multiple" zeros survival amplitude quantum speed limit Levitin Margolus two prescribed zeroes energy variance discrete measures
"two zeros" characteristic function smallest variance orthogonal times probability distribution Fourier zeros trigonometric polynomials
quantum speed limits multiple orthogonal states energy variance two zeros distinct not equally spaced survival amplitude
"speed limit" "orthogonal states" time evolution multiple roots quantum survival amplitude variance moments orthogonalization extended interval
lower bound variance given cos aX cos bX prescribed moments trigonometric interpolation optimal distribution generalized moment inequalities
"quantum speed limit" extended orthogonality prolonged distinguishability consecutive instants many states 2026
arxiv certified energy from measurement statistics two time pairs binary temporal record variance timed demolition measurements dual
"Counting distinct states" "variances" energy "unequal" spacings multiple Margolus distinct states unequal times spectral weight bounds
"quantum speed" "survival amplitude" two times higher moments dynamical distinguishability bounds 2026 Chau cos minorant
"Quantum speed limit" "Chau" polynomial lower bound cosine function arxiv energy moment multiple allowed time intervals
"Margolus" "multiple" orthogonalization times subspace moment constraints energy quantum clocks inequalities spectral width beyond second moment
~~~
