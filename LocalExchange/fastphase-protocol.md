# 91I · Which phase history gives the earliest reliable answer?

2 January 2027 UTC · [Source be760813](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/be760813b0b9c5765bec2129a91f20a23250a40c) · [Plan](../RESEARCH_PLAN.md)

## What changes when the pulse is allowed to go dark?

[91H](earliestcolor.md) fixes both waveforms. Optimize the histories themselves for the earliest possible error-free binary label under a bound on relative phase speed. Start with constant illumination. Then allow the illuminating envelope to vary, with common instantaneous input density bounded by a calibrated peak, including a truly dark interval. The phase generator must still respect the angular speed limit in that interval. Find the first possible time of certain discrimination, conditions for equality and a test of whether the same history is best at earlier deadlines. Include a phase reset during darkness.

## Prior work

* [Sullivan, Curves of Finite Total Curvature, Theorem 5.1](https://arxiv.org/pdf/math/0606007#page=14) states Schur's comparison theorem, with its polygon form discussed on the following page. [Ghomi and Stavroulakis, recent preprint Theorem 1.1](https://arxiv.org/pdf/2607.15106#page=2) develop a quantitative comparison. These already control displacement relative to a convex comparison arc.
* [Zeng and Barnes, manuscript Eq. (3) and text below it](https://arxiv.org/pdf/1802.10241#page=2) relate maximum drive to curvature and first-order error cancellation to closure. [The earlier optical screen](redexit-protocol.md) cites the bounded-density rearrangement of Lieb and Loss, Analysis, Theorem 1.14. [91H's protocol](earliestcolor-protocol.md) covers the readout comparison. The remaining optimization allows an angular speed bound per **laboratory second** independent of the illuminating envelope. We make no priority inference from this limited search in geometry, optimal control, optics, and Fourier analysis.

## Registered comparison

Take equal priors, one photon in two possible pure modes with common temporal density of integral one. Compare a linear sweep, a turn that reverses, optimized illumination, and direct field access. A separate side channel or nonuniform detector acceptance can change an observed arrival distribution. Independent direct integration, a finite linear optimization over envelopes and randomly perturbed slopes. Vary time mesh and number of launches separately. Tolerance $10^{-8}$ for analytic finite checks. Hold out a peak requiring .73 of a relative phase cycle to deliver a whole input. Seed 91009.

Use one cycle as time unit. For a full input needing at least .5 cycles at maximum brightness and all light finished by .625 cycles, compare the two signal modes on a calibrated balanced beam splitter, one independently prepared photon of each type. Test for an excess in unconditional coincidence over the overlap limit at 20000 launches and one-sided .005 risk, with .02 adverse allowance in probability including out-of-model preparations, distinguishability, timing, extra photons, dark records, losses, recovery, missed gates and calibration of phase rate and peak. Deliberately violate the phase-speed premise in a dark gap. An excess rejects only the stated waveforms and measurement conditions.

## Search log

~~~text
Schur comparison theorem chord length bounded curvature arc 2 pi midpoint tangents inequality Schur lemma Chern arm lemma
site:arxiv.org Schur comparison theorem curves bounded curvature arc chord integral proof tangent sphere 2pi
quantum speed limit phase modulation orthogonal modes phase slew rate frequency limited orthogonality flat envelope minimum duration phase velocity time optimal discrimination binary photon overlap
phase only pulse shaping slew rate constraint orthogonal signals phase modulation minimum time frequency separation MSK optical orthogonal phase
site:arxiv.org time optimal control first order robust pulses single qubit closed curve curvature constraint minimum time identity gate Zeng Barnes pulse zero average dephasing
site:arxiv.org discrete Schur theorem arm lemma polygon chord distance equal links angles Cauchy rigidity orthogonal sequence
minimum time bounded density vanishing Fourier transform support length phase unit circle bathtub principle extremal probability measures characteristic function first zero peak constrained
minimum time Dubins car variable speed independent turn rate prescribed distance closed path bounded angular velocity fastest return origin bang coast bang
"Schur" comparison theorem curves Euclidean "Schur" theorem tangent chord arxiv Sullivan comparison FTC curvature theorem 5
site:arxiv.org photon frequency discrimination fastest orthogonalization rectangular pulse finite bandwidth pulse duration bounded amplitude phase rate quantum speed limit
~~~
