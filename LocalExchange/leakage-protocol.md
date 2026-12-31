# 61C · Can unwanted wave energy replace an unobservable per-pulse angle?

31 December 2026 UTC · [Source 2f65bd73](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2f65bd73f21c59d644c1e9a3210f0da426b49d9c) · [Plan](../RESEARCH_PLAN.md)

## Candidate comparison

Use [61B](motion.md) without any cap on temporal polarization speed. Allow a nonconvex receiver that is pointwise monotone in the selected power profile. Add a calibrated upper limit on the increase in its firing probability per unit of added energy, valid over the relevant profiles even in the presence of background. Seek a bound on the three-rate score in terms of the mean energy outside one calibrated temporal mode. Check whether a strict geometric margin gives **linear** sensitivity to that energy and whether the response assumption can be removed.

## Prior results and limits

- [Ansari et al., Eqs. 26–32](https://arxiv.org/pdf/1803.04316#page=8), [Optica 5, 534](https://doi.org/10.1364/OPTICA.5.000534), define temporal mode gates and selectivity. See [Reddy et al.](https://doi.org/10.1103/PhysRevA.91.012323) and [Ansari et al., Eqs. 1–2](https://arxiv.org/pdf/1607.03001#page=2), [PRL 120, 213601](https://doi.org/10.1103/PhysRevLett.120.213601) for mode sorting and tomography. Selectivity of a gate alone is not a bound on the unwanted energy of an arbitrary input.
- [Bohmann et al., Eqs. 3–8](https://arxiv.org/pdf/1611.04779#page=2), [PRA 95, 033806](https://doi.org/10.1103/PhysRevA.95.033806) describe direct calibration of click-counting detectors. [Zhang and Lütkenhaus, Eq. 6 and §III](https://arxiv.org/pdf/1609.03911#page=4) address efficiency mismatch, with [other detector references in 60V](two-counters-protocol.md). An upper incremental gain applying to arbitrary temporal profiles is a stronger apparatus premise.
- The [previous geometric comparison](angles-filter-protocol.md) and [three-slot failure](profiles.md) motivate a different target from tomography. Combine a strict ordering on one polarization with a two-dimensional matrix bound on violations outside it. Use standard Schur complements and mode projections. Limited indexed and later-citation searches, no priority claim.

## Protocol

At the nominal and tolerance-adjusted settings of [60Y](angles-filter.md), compare the proposed local operator domination to direct complex Jones calculations, including fields with a very weak component in a different polarization and a nonlinear receiver that requires multiple time intervals. Independently diagonalize the comparison matrices. Require no excess over $10^{-9}$ for the valid bound. Keep an example with arbitrarily small unwanted energy and increasing gain. Test linear scaling under a fixed gain and an example that fails at zero geometric margin. Compare the resulting calibration burden with the existing all-pump rule.

## Search log

~~~text
site:arxiv.org single temporal mode projection quantum pulse gate selectivity extinction cross talk leakage mode mismatch entanglement verification temporal modes polarization detector
site:arxiv.org detector modes filtering polarization entanglement verification imperfect mode matching finite filtering extinction ratio leakage energy robust bound untrusted modes threshold squashing
site:arxiv.org polarization varying temporal modes classical degree polarization reduced polarization matrix purity nonseparability Schmidt coherent beam Stokes unpolarized intensity bounds
site:arxiv.org polarization optics time dependent Stokes integrated degree of polarization varying pulses coherency matrix intensity weighted average temporal variation bounds
site:arxiv.org multimode single mode fiber filtering entanglement witness time shifted detection mismatch polarization detector threshold loophole single photon entanglement calibration
site:arxiv.org detector linearity Lipschitz response click probability optical energy threshold concavity multi photon response impulse optical pulse calibration quantum detector tomography
site:arxiv.org purity bound entanglement witness source calibration imperfection preparation energy constrained leakage trace distance square root state distinguishability dimension prepare measure optics 2026
optics polarization entanglement verification "temporal mode" finite selectivity leakage time multiple modes purity calibration "single-mode" 2025 2026 quantum pulse gate response error estimate unwanted photon wavepackets
"Direct calibration of click-counting detectors" nonlinear temporal pulses finite differences response detector efficiency calibration 2025
site:arxiv.org quantum measurement energy leakage robust self testing subspace perturbation linear small leakage Cauchy square root Schur complement optical measurements
~~~
