# 76B · Can the same delay experiment fit two different units of action?

1 January 2027 UTC · [Source 40db74de](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/40db74dee3fe42ac38f2627813fe7e45f2253f25) · [Plan](../RESEARCH_PLAN.md)

## Screen and design before analysis

Hold one marked receiver fixed. For each trial inverse action $b>0$, [76A](phasedates.md) corrects each output phase by $btQ$. How far apart could two accurate fits lie? Seek a bound from the single-launch energy histogram and delay law, with a confidence interval for an unknown **exact** conversion if it exists. Include irregular energy laws and missed responses. Do not optimize over trials and then report a single-test error rate.

* [Miyadera and Imai, Theorem 2](https://arxiv.org/pdf/0707.4450#page=4), [PRA](https://doi.org/10.1103/PhysRevA.76.062108), already give the sharp sum of two projection probabilities via the product norm. This and the ordinary angle argument in [76A](phasedates-protocol.md) cover each energy fiber. [VanderPlas, Fig. 6 and accompanying discussion](https://arxiv.org/pdf/1703.09824#page=11), [ApJS](https://doi.org/10.3847/1538-4365/aab766), gives the sinc response of a time window. [Sequential Bayesian experiment design for adaptive Ramsey sequence measurements, §II A](https://arxiv.org/pdf/2105.02327#page=3), [publication](https://doi.org/10.1063/5.0055630), describes estimating a phase rate on a qubit. A slope and an independent physical energy measurement are essential. No derivation of a numerical constant follows from an inverse problem.
* Public papers and indexes, including searches for frequency ambiguity, irregular sampling, time windows, phase estimation and uncertainty. The target is an operational bound using the actual distribution of local energy on marked outputs, for arbitrary coherent receiver responses, with a single reference phase correction. No priority claim.

## Fixed comparisons

Use continuous dates uniform over a length $2\pi$ and contrast eight equally spaced dates. Compare exact unit conversion for a two-line wave with energies 1 and 2 equally weighted, response .8 and reference inverse action one. Hold out an inverse action 1.12 and an alias at 9. Check a hidden zero-payment component, a receiver accepting a superposition, variable loss, a continuous energy band and a complex receiver. Compare direct propagation, independent Fourier integration and the projection bound to $10^{-8}$ after mesh refinement. Attempt to saturate the two-trial bound. Retain failures of alias removal with finite grids. Ordinary quantum or coherent wave calculations use the same amplitudes. State the extra assumptions for interpreting a trial as a count.

For a single prospective confidence rule under an assumed exact spectral law use two batches of $2^{20}$ trials, four phase choices, a bounded randomized binary encoding of the signed score, energy threshold 1, and simultaneous one-sided risk .001. Allow absolute bias .002 per unconditional mean, including the energy threshold classification, validated externally. Simulate 20,000 experiments with seed 76002. Report typical precision, explicit noninformative cases and coverage for valid continuous settings. All other designs are exploratory.

## Search log

~~~text
site:arxiv.org norm sum two projections 1 norm product Duncan Taylor uncertainty inequality projection overlap two subspaces
site:arxiv.org time frequency resolution estimation two frequencies pure tone window correlation characteristic function ambiguity function sinc Rayleigh bound near optimal ambiguity
site:arxiv.org quantum energy time rate parameter infer Planck constant interference two excitation duration ambiguity alias sampling phase slope unknown energy
site:arxiv.org Ramsey phase estimation random interrogation time characteristic function prior two frequencies ambiguity aliasing
site:arxiv.org energy distribution spectroscopy quantum phase time translation clock unknown scale Hamiltonian discrimination multiple hypotheses inverse energy frequency gap
site:arxiv.org Landau Pollak uncertainty principle sum probabilities POVM two projections norm Miyadera Imai Kittaneh
site:arxiv.org calibration Planck constant two temperatures energy time photoelectric measurement single photon interference delay ambiguity variable hbar determination
irregular samples aliasing pure tone spectral window function random sampling maximum sidelobe frequency uncertainty 2025 2026
~~~
