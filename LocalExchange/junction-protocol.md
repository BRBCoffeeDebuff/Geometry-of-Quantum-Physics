# 62P · Can the same static junction give the output weights and a common energy payment?

31 December 2026 UTC · [Source 9bce9e9b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9bce9e9b8d0aaf1d6e89aab714464d9805f9c412) · [Plan](../RESEARCH_PLAN.md)

## Screen before calculation

At a junction take the full input space, a set of linear output maps $K_i$ with $\sum K_i^\dagger K_i=I$, one ready memory per output and one initially localized wave. Attach identical semi-infinite leads with equal energy lifts at the first bond. Test the whole instrument, including no record, joint records and output states with a spectator reference, at finite time. Does it work across binary, trine and conditional singlet measurements without separate races? Remove equality of the costs as a control. Identify exactly which ingredients are already quantum inputs.

* [Giacosa, multichannel decay, Eqs. 9, 10, 15–16 and discussion after 16](https://arxiv.org/pdf/2108.07838#page=4) analyzes partial probabilities that generally have time-dependent ratios. [62F](spectrum-protocol.md) and [28B](../Recoil/bright-protocol.md) give the degenerate channel reduction with references to Morris–Shore. [62K](marker-protocol.md) gives the propagation with local gates.
* Quantum measurement by walking is prior. [Kurzyński and Wójcik, section on arbitrary rank-one elements](https://arxiv.org/pdf/1208.1800#page=2), and the [qudit construction, Fig. 1 and §IV A](https://arxiv.org/pdf/1905.11819#page=3), realize measurements through designed discrete walks. The isometry below is the familiar dilation of an instrument. The case here uses continuous time, paid bits, a ready input at one junction, identical band edges and the no-return threshold of [62L](step.md). Texts checked through open versions, with no claim of originality for combining these tools.

## Prospective test

In hopping units compare costs $0,0.5,1,1.5$ and a single changed trine arm. Use a binary 70/30 input, the three trine states with an aligned, an orthogonal and a complex input, a singlet with one local analyzer, and a general complex instrument retaining two output components and an external qubit. Use independent full spin propagation in small systems and a long truncated star graph at dimensionless time 20. Compare the full joint states to a single scalar chain propagation to $10^{-9}$. Check a finite reflecting wall, zero gain and a control with distinct costs. Record all joint failures. Check late miss at cost 1.5 against the one-site bound-state calculation.

Use 10,000 fresh launches each in binary, aligned trine, conditional singlet and unequal trine controls at the held-out time. Score unconditional binary events, including separate no mark and multiple marks, with at most 16 registered rates and absolute bias at most 0.005. Reject the corresponding finite model at absolute discrepancy above 0.030. The ideal setup describes an engineered single excitation and readout. No conversion from classical intensity to counts may be assumed.

## Search log

~~~text
site:arxiv.org multichannel decay probability branching ratios survival initial state continuum proportional form factors Lee model probability Giacosa branching fractions
site:arxiv.org continuous time quantum walk star graph branching transmission splitting Y junction tight binding dots symmetric legs bright dark collective mode population
site:arxiv.org decay branching fraction "parallel" multiple continua spontaneous emission proportional form factors symmetry time independent probabilities atom emitter
site:arxiv.org quantum detection "spin" one excitation two channels waveguide controlled spin flip lattice energy record scattering which detector absorbs photon detector click
site:arxiv.org 2026 multichannel decay energy dependent branching ratios non exponential partial decay probability Lee Hamiltonian symmetric model
site:arxiv.org autonomous measurement Naimark dilation isometry controlled quantum walk generalized measurement POVM time independent Hamiltonian continuous time quantum walk measurement instrument
site:arxiv.org quantum walk POVM qudit arbitrary rank one generalized measurement implementation position quantum walks Kurzyński
site:arxiv.org Feynman Hamiltonian autonomous quantum measurement quantum walk realization POVM generalized instruments measurement single excitation isometry spin records
site:arxiv.org "measurement" scattering channels Friedrichs model POVM detector quantum walk arrival time Naimark instrument 2026
~~~
