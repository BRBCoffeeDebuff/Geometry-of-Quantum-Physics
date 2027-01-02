# 92N · Can continuous action match every route record?

2 January 2027 UTC · [Source bf724905](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bf72490513ac1b2efa7e4dfa55c11cb2cee1f2b6) · [Plan](../RESEARCH_PLAN.md)

## Does a route record establish indivisibility?

Keep [92M's route experiment](manyroutes.md), including every gate pattern. Consider three explicit descriptions of the incident light and how it is read.

1. Quantum optical state with positive coherent-state mixture on the input, arbitrary quantum reference and optimal route decoder. Require the independently calibrated .10 monitor with ordinary photodetection.
2. A nonnegative continuous action, divided by ordinary wave intensities, driving calibrated independent threshold counters. Compare an exponential probability of silence to a meter that draws a uniform threshold and marks whenever its received action exceeds it. Fix the thresholds' scale before changing the source distribution. Include independent dark events. Do not use the setting to tune that distribution.
3. The [original quantum source](plussort-protocol.md) yields a generating function $G$ and the single-gate signal probability $1-G(1-t)$ at net transmission $t$. All nonempty signal goes to just one reader in [the route apparatus](manyroutes.md). Check $t$ throughout the unit interval and keep other gate patterns. Try a simultaneous split between two active ports as a held-out test.

## Prior work

[McNeil and Nešlehová, Annals of Statistics 37, Proposition 3.1](https://arxiv.org/pdf/0908.3750#page=10) give the Williamson transform and inversion, including mixtures of capped lines at dimension two. This representation is established mathematics. The question is its optical cost in source fluctuations with uniform local thresholds and finite aperture. The [pulse-position result](manyroutes-protocol.md) and [92D's coherent-state calculation](phasesign.md) supply the alternative bounds. [Grangier, Roger and Aspect, Eqs. (3b)–(7)](https://courses.grainger.illinois.edu/phys513/sp2019/reading/week1/GrangierSinglePhoton1986.pdf#page=3) give the classic anticorrelation comparison. Their intensity response is distinct from a saturating cap. [66X](tapefficiency.md) explicitly permits coordinated detectors.

Searches included earlier and later optical work, single-gate nonclassicality, classical threshold detection and scale mixtures. Use accessible originals. No priority claim for anticorrelation, pulse-position modulation or mixture inversion.

## Decision rules

Primary comparison on fresh simulated data uses 10,000 independent launches per arm at the nominal 64-route settings. Reject the positive coherent-mixture description when the conservative route probability exceeds its upper bound at the adverse monitor rate. Use one-sided exact .0025 tails, .001 adverse biases, failures as errors or hits. For illustrations compare two destinations without phase randomization. Do not mistake a single-arm counterexample for a theory of detectors.

Predeclare a separate check at two equal outputs of a splitter with .98 efficiency per gate, dark rate $10^{-5}$ and the same input source. Count all four outcomes. For independently reset local thresholds on the same scalar intensity, test whether the coincidence rate falls below the product of the marginal probabilities. Use 2000 trials and three one-sided binomial tails at .005/3 each, plus .002 adverse biases. These two questions each have a .005 risk budget, .01 for their union. No postselection. Check analytic transforms by quadrature and direct sampling with seed 92014, deterministic tolerance $10^{-8}$ and simulation discrepancies within six sampling standard errors plus $10^{-5}$. Include a finite-brightness control. A new detector response is a new physical premise.

## Search log

~~~text
optical nonclassicality no click probability two attenuations single photon detector variable attenuator Jensen bound click classical mixtures no click rate ratios single photons clicks Filip Lachman
classical field coherent states pulse position modulation minimum error optimal mean photon number constraint arbitrary transmitter number diagonal pure probe Helstrom limit receiver reference optical communication PPM
nonclassicality "no-click" probability two unbalanced splitters classical light detector attenuation convex classical bound Filip Lachman Fiurasek
classical pulses visibility time bins fixed energy communication phase displacement pulse position modulation quantum receiver Helstrom pure loss classical optical benchmark equal overlap concavity PPM comparison
Williamson 2 transform representation decreasing convex functions mix (1-t x)+ scale mixtures uniform density concave cap derivative uniqueness
semiclassical photodetection random threshold uniform distribution divisible wave single photon attenuation transmission efficiency detector thresholds Malus law classical field coincidence beam splitter
classical model photon detection threshold energy random single photon optical attenuation curve detector hidden variable independent threshold coincidence beam splitter
Williamson d-transform d monotone copulas inversion convex survival function d=2 Archimedean McNeil Neslehova
optical threshold model quantum measurement single photon wave anticorrelation postselection classical pulse detector threshold
McNeil Neslehova Multivariate Archimedean copulas Williamson transforms proposition 3.1 d monotone inversion d=2
classical light single photon anticorrelation beamsplitter threshold detector wave model coincidence Grangier stochastic calibration 2026 semiclassical photon light
~~~
