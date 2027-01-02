# 77L · Does the same two-number boundary hold for every separable quantum input?

1 January 2027 UTC · [Source 74e863ee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/74e863eef9a368ba6cacbad6b3eb2bd6ec7cf9a0) · [Plan](../RESEARCH_PLAN.md)

## Question and nearest precedents

Keep exactly the [77K](fringeandblank.md) observables, threshold detector, phase flip, loss matching and test decision. Replace the positive coherent mixture hypothesis by arbitrary **separable** quantum states across the two paths. Each local state may be very far from a classical field and have unbounded occupation. Test the same conjectured sharp $|D|\le 2\sqrt C-C$. Check if phase-space overlaps on sign reversal yield a positive kernel. A counterexample with a product of superpositions would be decisive.

* [Hillery and Zubairy, Eq. (8)](https://arxiv.org/pdf/quant-ph/0507168#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.96.050503), compare cross coherence to a number product. [Earlier interference and counting work](https://doi.org/10.1103/PhysRevA.68.062310) also uses number information. These are important weak-signal benchmarks. A nonlinear threshold probability at finite efficiency differs from a moment.
* [Chou et al., Eqs. (3)–(4)](https://arxiv.org/pdf/quant-ph/0510055#page=3), [Nature](https://doi.org/10.1038/nature04353), and [Smith, Steenkamp and Tame, Eqs. (6)–(7)](https://arxiv.org/pdf/2412.09190#page=6), [Applied Optics](https://doi.org/10.1364/AO.542615). The projected concurrence method uses a subspace with at most one photon per arm. Here the target is a bound on raw saturating probabilities with no identification of that subspace. Compare [local displacements, Eq. (3)](https://arxiv.org/pdf/1502.02996#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.114.170504) and [scalable local witnesses, p. 3](https://arxiv.org/pdf/2104.08216#page=3), [Quantum](https://doi.org/10.22331/q-2022-03-22-671). Our interferometer is a trusted joint analyzer.
* The [repository two-copy identity, Eq. (2)](../OpticalStates/ruler-proof.md#optional-cancellation-of-an-unknown-center) integrates the square of a Husimi profile to find the probability of vacuum at the difference output. [Generalized Wehrl bound, Thm. 3 and Remarks 4](https://arxiv.org/pdf/2307.14089#page=3), [JEMS](https://doi.org/10.4171/JEMS/1674), estimates closeness to a coherent state. [PRA, Eq. (38) and discussion pp. 6–7](https://arxiv.org/pdf/2211.17165#page=6), [DOI](https://doi.org/10.1103/PhysRevA.108.042410), gives phase-space criteria via partial transposition. [2026 preprint on beam splitter entanglement](https://arxiv.org/abs/2606.24242) concerns output entanglement. Followed the earlier criterion to later optical studies and checked indexed phase-space approaches. This search cannot establish novelty.

## Fixed comparisons

The observations are six unconditional probabilities on a randomly chosen setting. Compare the conventional coherent boundary with independent quantum inputs, arbitrary mixtures and path superpositions. Use the same 18,000-gate linear statistic, tolerances and risk budget as [77K](fringeandblank-protocol.md). This is a proposed stronger interpretation of one decision, no second rejection opportunity. Include dark counts and unequal upstream loss, and challenge losses that change with setting. Include phase mismatch and higher occupations as negative controls. No inference that initial wave intensity becomes an integer.

Independently propagate number amplitudes and integrate the phase-space expression, varying quadrature separately from the input-state cutoff. Target $10^{-8}$ on finite states, a grid of coherent inputs converging to $10^{-8}$ at high cutoff, and adversarial products, correlated mixtures, signed and randomized phases. Use seed 77012. Show at least one entangled state the test would miss. Keep a failed shortcut if one appears.

## Search log

~~~text
quantum optics entanglement criterion separable states interference beam splitter no click coherence two mode vacuum probabilities multiphoton threshold detector single path entanglement
separable state entanglement witness single photon coherence threshold detectors path entanglement high Fock Schmidt optical visibility coincidence bound Chou witness higher excitation beam splitter
"single-photon entanglement" "visibility" multiphoton emission witness interference visibility witnesses without truncation local measurements no postselection
site:arxiv.org two modes "separable" optical entanglement detection coincidence measurement no click probabilities beam splitter nonlocal interference Owari
quantum state entanglement coherent superposition "single-photon" "witness" interferometer on/off detector arbitrary photon numbers Chou partial transpose multiphoton corrections 2026
site:arxiv.org entanglement detection via interference fringe visibility Cauchy Schwarz multimode Hillery Zubairy higher-order covariance number correlations two mode beam splitter
beam splitter 50:50 "Q functions" vacuum probability overlap Husimi product difference detector two inputs quantum vacuum projection
"vacuum probability" beam splitter Husimi Q functions convolution balanced fidelity quantum state comparison click no click classical optical measure
balanced beam splitter vacuum one output port probability projection product coherent states Cauchy Schwarz entanglement test phase space overlap separable
two copies mixing beam splitter non-Gaussian state vacuum probability Husimi Q Rényi Wehrl entropy two copy purity projection
entanglement criteria "vacuum" convolution coherent state projectors beam splitter detection single excitation two modes "Cauchy" Hillery Zubairy vacuum components
"single-photon path entanglement" visibility entanglement quantification measurements multiphoton effects detectors concurrence Fröwis Morin Monteiro 2025 arxiv
quantum optics "entanglement" "vacuum probabilities" phase space "Husimi" separability bounds two mode interferometer beam splitter Q-norm
site:arxiv.org entanglement detection separability criteria phase space Husimi Q function integration diagonal correlations convolution Wigner quantum states beam splitter vacuum 2025
site:arxiv.org phase space entanglement criteria witnesses one output beam splitter vacuum projection parity separability test overlap balanced entanglement detection light 2026
site:arxiv.org "single-photon" path entanglement detection Bennett concurrence photonic path coherence including multiphoton contributions witnesses higher photon number 2026
Frank Nicola Tilli "generalized Wehrl entropy bound in quantitative form" journal doi
~~~
