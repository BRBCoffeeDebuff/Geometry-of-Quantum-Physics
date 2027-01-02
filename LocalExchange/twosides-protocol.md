# 84W · Can a smooth, stable pointer have exactly the right label and clock?

2 January 2027 UTC · [Source aeb5678b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aeb5678bebea9cb5abecb329d2ccd75266ffc4aa) · [Plan](../RESEARCH_PLAN.md)

## Candidate and prior

Ask first about the simplest scalar recording mechanism. A deterministic seed changes sign at the binary race boundary and a fixed pointer amplifies it until reaching one of two persistent sign thresholds. Test whether an analytic or smooth encoder of $p,X$ can give the exact label and an admissible clock on every preparation. If this fails, try changing the physical readout surface. Look at the signed distance to a moving or fixed boundary.

* [Note 22](../TemporalPaths/record.md) solves the noisy and noiseless tilted pointer. [84V](latebit.md) imposes the sharp-outcome refinement constraint and already rules out a particular powered clock. [74Q](turnclock.md) gives an admissible clock based on common exposure. The distinction under test is regularity at an unstable decision boundary and the price in timing or in the threshold.
* [Bakhtin & Pajor-Gyulai, J. Applied Probability](https://doi.org/10.1017/jpr.2020.16), [Thm. 1.1, Eq. (1.7)](https://arxiv.org/pdf/1810.05341#page=3), give side-dependent exit factors at very long times in a small-noise limit. For electrical latches see the [resolution literature](longdecisions-protocol.md). Here the randomness is in an initial density, the drift is noiseless, and the question is a joint sharp label and time for a family of input gains. The asymptotic sign calculation itself is elementary.
* [Oliynyk Eq. (4.10)](https://arxiv.org/pdf/quant-ph/0504019#page=10), [Kadri §§II, IV](https://arxiv.org/pdf/2612.10051) and [project comparisons](../COMPARISON.md) already supply the regions and selector. See also the [preprint on analog collapse](https://arxiv.org/pdf/2611.26889#page=1) for the general simulation motivation. No priority claimed for the regions, clock transformation, or bistable comparison. Searched exit asymptotics, analog decisions, level sets, stochastic choice, simplex and detector models, including selected recent preprints. Limited access to full citation chains.

## Checks

Keep the two final labels tied to the sign of $p-X$, $X$ uniform. Use a cubic saturating drift and direct time stepping against a change of coordinates. Compare a regular simple zero, higher order, and a seed flat to all orders. Also try an analytic detector with calibrated unequal thresholds. Report time, required seed resolution near the tie and what else becomes visible. Use $p=.5,.7$ and hold out $.1,.97$. Compare $2^{17}$ independent draws per configuration to the ideal timing predictions with six marginal standard errors as a flag. Compare direct integrations on ordinary seeds at $10^{-6}$ absolute time tolerance. Preserve unresolved trials and include zero seed.

## Search log

~~~text
saddle separatrix bistable decision reaction times conditional choice distribution late decisions symmetric accuracy slow choices random initial conditions dependence response winner boundaries
winner-take-all decision times conditional probability correct at slow response time near saddle distribution choice initial states long time sign balance
metastability resolving latch arbiter distribution conditioned on unresolved probability bits 0 1 symmetrical fate biased value threshold delay
noise-free metastability hyperbolic saddle escape prefactors small initial deviation time to reach thresholds ratio deterministic normal form saddle transitions
vanishing tubes boundaries step function weighted coarea formula gaussian classification near decision surface margin distribution nearest tie labels tube formula
measurement outcomes timing latency Born probability consistency no signaling finite-time measurement hyperbolic dynamics microscopic phase transition symmetry separatrices
conditional survival times winner arbiters quantum measurement selection winner decision threshold Born rule collapse models random initial conditions arrival time signal
arxiv "Choice" "Response time" "Speed, Accuracy" Fudenberg Strack Strzalecki decreasing accuracy long decision times theorem
site:arxiv.org "exit" unstable equilibrium small noise law sign exit path exit time Bakhtin saddle random perturbation
"resolution time" metastability biased arbiters decision probability asymmetry p0 p1 exponential delay bits CMOS
"decision time" "saddle" logarithm escape reaction time unstable equilibrium deterministic decision saddle initial distribution
"decision-making" dynamical systems initial condition logarithmic time proximity to separatrix scaling winner
site:arxiv.org "coarea" "level sets" density conditional surface integration Federer coarea continuous measure real valued smooth probability
site:arxiv.org "race" choice response time losing time winner decision late choices equiprobability
Born rule "simplex" hidden measurement Aerts elastic membrane projection exit probability ray from interior vector outward first face uniform hitting a simplex Oliynyk
measurement collapse outward flow radial simplex quantum probabilities detaching membrane random point deterministic dynamics geometric Born rule Aerts first hit exponential
simplex quantum Born rule first hit outward expansion simplex hidden variable probability dynamics exponential survival time Kadri uniform simplex
"simplex" "Born rule" uniform exit time survival dynamics deterministic hidden variables measurement simplex facet opposite exponential decay label geometric model
"Born rule" conditional residual state simplex uniform boundary Poincare map volume preserving parallel measurements Aerts first hit
"simplex" Dirichlet splitting homothetic radial projection facet volume uniform boundary density independent direction first hitting time
"measurement" "Born rule" bistable detector deterministic hidden variables initial tilt logarithmic time symmetry breaking latent exponential no signalling threshold pointer unstable
"Born rule" time distribution nonlinear measurement model incompatible no signalling loser hidden variables race solution simple deterministic measurement time
analytic flat function "first exit time" bistable pitchfork smooth vs analytic rate exit logarithmic delay initial distribution condition symmetric near threshold sides
exit "equidistribution" random hidden variable Aerts simplex exit measurement probability uniform normal flow first crossing conditional delay geometric realization
~~~
