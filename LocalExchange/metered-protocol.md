# 67U · Can a bound on the energy of each pulse replace thousands of modes?

31 December 2026 UTC · [Source f2d3b092](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f2d3b092ada423521422a06db4563ea2d3549210) · [Plan](../RESEARCH_PLAN.md)

## Scope and literature

Keep [67T's](phasepeaks.md) phase experiment with independent quarter-turns, fresh after commitment. Compare a limit on just total block energy to an additional per-launch limit. The recorded energy upper bounds can arrive after the block. Give a score of zero to every failed audit, keep every trial. Do not condition the optical law on a passed block. Can a sharper sum bound cut the number of receivers? Check the implication for every fixed reserve and for imperfect mode mixing.

* [Janson, Theorem 5.1(i), Eq. (5.3)](https://arxiv.org/pdf/1709.08157#page=7), preprint version, has the exponential rate and a stronger prefactor for sums of independent exponential variables. The actual optical fractions are neither exponential nor required to be independent of past choices. [Howard et al., Definition 1, Theorem 1 and §2](https://arxiv.org/pdf/1808.03204), [Probability Surveys](https://doi.org/10.1214/18-PS321), cover conditional exponential methods. Use these as prior. Check a predictable truncation against a retrospective physical audit.
* [67J](paidchoice-protocol.md) covers mean versus individual energy constraints, [67L](alltheheat.md) output accounting, [67S](repeatheat-protocol.md) repeated arrivals and [67T](phasepeaks-protocol.md) random phase moments. [Pryde et al., published abstract](https://arxiv.org/abs/quant-ph/0312048), [PRL](https://doi.org/10.1103/PhysRevLett.92.190402), concern nondeterministic polarization measurement. This does not establish the required complete energy audit. The PDF search did not give a usable passage for this paper. Searched accessible papers and indexed sources across probability, optics and energy measurement. No priority claim.

## Frozen design

Use 32 receivers with a real equal-modulus Walsh mixer. Full independent quarter-turns. Check ten consecutive launches per block. Require an upper bound of 1.02 per launch and 10.2 per block from the same gates. Each lamp has an isolated reserve at most one. Score a success if all audits pass and at least one lamp has a lower heat total above 1.91. No stopping or deletion. Compare the wave bound to 50% absorption, local credit at least .96 per photon, one photon per launch and full recovery. With .001 each vacuum and pairs allow the whole block to fail if it contains either. Reject at 12 or more in 96 blocks. Conditional risks required below .001 false and .05 miss. Try .25 absorption, 1% excess transition power and block-only accounting as holds or negatives. Record calibration and finite-resource costs. Try to fake a violation with feedback to pulse energy and test an incorrect use of passed trials.

Use seed 67021. Compare analytic exponential bounds with independent one-variable optimization to $10^{-8}$ and exact small mask integration. Simulate full complex optical propagation and separate absorption samples, five-standard-error agreement. Include held-out reserve 2 and 3, calculate sufficient mode counts at fixed per-launch allowance. A poor bound requires reporting its limits even if experiments appear persuasive.

## Search log

~~~text
site:arxiv.org predictable nonnegative weights moment generating function self normalized martingale weighted exponential random variables adaptive sum tail subgamma conditional variance
site:arxiv.org weighted sum independent exponential variables sharp tail Chernoff bound Janson gamma maximum coefficient ratio
site:arxiv.org concentration adaptive predictably weighted subexponential martingale supermartingale predictable process Chernoff boundary Howard gamma cumulant
site:arxiv.org optical total signal energy photon number quantum non demolition phase preservation timing total power pulsed photon occupation randomized interferometer energy assumption self testing
site:arxiv.org wave model calorimeter passive intensity hidden detection power threshold single photon maximum per signal limited energy pulse bound optical steering
site:arxiv.org random Hadamard transform coherence sub gaussian projections power concentrated multiple columns random sign uncertainty conditional tail bound adaptive
~~~
