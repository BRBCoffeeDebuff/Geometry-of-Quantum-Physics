# 77M · Can quarter-turns reveal the shared pair that a single sign reversal misses?

1 January 2027 UTC · [Source 7fb44623](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7fb44623dfd09b3bea0fcf75ee1dc10326417faa) · [Plan](../RESEARCH_PLAN.md)

## What would count

Keep the same gated threshold detector and four switch settings as in [77L](oddprofile.md). At one measured mixer output let $F(\phi)$ be the probability of silence when the second path is turned by $\phi$, with $F(0)$ measuring vacuum at the difference port. Define $D_k$ as the difference between the averages at the even and odd points among $2k$ equally spaced relative phases, starting at zero. $D_1$ is the sign flip. Test $D_2$ on a shared pair, with arbitrary separable states including unbounded photon occupations as the null. Ask if the bound $2|D_2|\le2\sqrt C-C$ follows from the phase-space inner product and symmetry of the two outputs. Check sharpness and whether fewer settings work. Do not assume an observed harmonic identifies a photon number.

## Screen

* [Hillery and Zubairy, Eq. (11)](https://arxiv.org/pdf/quant-ph/0507168#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.96.050503) and [applications](https://doi.org/10.1103/PhysRevA.74.032333) cover higher-order interference and number moments. [Two-state interference, Fig. 1 and Eq. (1)](https://arxiv.org/pdf/2502.14700#page=2), [PRA](https://doi.org/10.1103/4wzg-fc7b), uses variable phases and number-resolving detectors. Here one binary counter saturates and arbitrary higher terms survive.
* [Resch et al., p. 1 phase dependence and high-visibility controls](https://arxiv.org/pdf/quant-ph/0511214), [PRL](https://doi.org/10.1103/PhysRevLett.98.223601), warn against a conclusion from super-resolution alone. [Fringe narrowing preprint, abstract, 30 December 2026](https://arxiv.org/abs/2612.49108) addresses number-resolving detection. Compare the [77L screen](oddprofile-protocol.md) on higher occupations in path witnesses.
* [Coherence spectra, Eq. (1)](https://arxiv.org/pdf/1706.01616#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.120.040402). [Keeler, §4.2.4.4](https://www-keeler.ch.cam.ac.uk/lectures/phasen_a4.pdf#page=13) on phase cycling gives the exact modular selection and aliasing mechanism. Neither harmonic filtering nor its failure to distinguish aliases is new. The question here is the attainable contrast with the additional switch measurements. Searched indexed literature including higher moments and recent phase scans. No priority claim.

## Registered decisions and controls

Test one fixed four-phase witness $2D_2-1.5C\le .4$ using setting probabilities proportional to the absolute coefficients on the eight raw rates. Choose the sign by independent calibration. Use 100,000 gates, with .001 conditional one-sided sampling risk and .001 joint calibration risk, at most .004 conditional score bias. Target .95 power at a symmetric path-entangled pair, per-photon transmission .8, dark probability at most .01, .01 arbitrary contamination replacing ideal launches. Keep all missed events. Use one frozen window and recovery checks from [77K](fringeandblank.md#a-fixed-test-with-no-fitted-fringe). As this and 77K could be used as a family, give joint risk as well. Diagnose other phase choices, dark events, unequal losses and dephasing separately. Retain even a failed power target.

Seed 77013. Compare direct number propagation, discrete Fourier projection and limiting states. Include phase aliases, single photons, classical and nonclassical independent sources, vacuum mixtures, higher pairs, an ordinary coherent field with a false fringe and a setting-dependent failure. Refine local number cutoff and random mixtures separately. Target agreement within $10^{-8}$ for two independent methods and the coherent limit.

## Search log

~~~text
phase Fourier harmonics entanglement witness multiphoton NOON states visibility coincidence threshold on off detector parity higher harmonic detection without counting
site:arxiv.org multiphoton entanglement "harmonics" interference phase scan nth Fourier coefficient quantum entanglement witness higher order coherence NOON state measurement separability threshold
detecting NOON state entanglement "on-off" detector no click probability phase scanning beam splitter higher-order path entanglement cyclic rotations
Hillery Zubairy higher order entanglement witnesses phase shifts number conserving interferometry correlated states N00N state path entanglement Cauchy Schwarz
site:arxiv.org phase cycling multiple quantum coherences Fourier order entanglement witness many body systems higher harmonics overlap Q function quantum optics 2025
entanglement threshold multiport interference NOON classical super resolution visibility oscillations arbitrary separable phase shift detection loophole coherent states measurements 2026
site:arxiv.org measuring entanglement "phase randomization" phase difference click statistics separable coherence witness interferometer NOON higher order
site:arxiv.org "super-resolution" phase visibility coherent states interference fringes without entanglement photon detection counterexample Resch quantum
site:arxiv.org "Interferometric detection of continuous-variable entanglement using two states" phase space vacuum measurements overlap entanglement
phase cycling coherence selection rule nested phase cycle difference signal phase cycling Fourier projection NMR Cogwheel 2n harmonics aliasing
positive definite functions group unitary representation symmetric difference bounds norm phase shift kernel quantum phase space asymmetry random phase shifts witness
"NOON" coherent states "on/off" entanglement detection visibility witness no photon number resolution threshold higher order entanglement of light threshold projection arbitrary photon numbers beam splitter 2025
~~~
