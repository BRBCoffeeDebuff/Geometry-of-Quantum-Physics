# 50B · What if all three dials can move independently?

30 December 2026 UTC · [Source fc762f1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fc762f12dc3cc3cf6f3408c1bd4a9ed921d8e0a6) · [Plan](../RESEARCH_PLAN.md)

## Claim and comparisons

Use the full phase-covariant [49C channel](phaseprice-proof.md) on an unknown input qubit, all three independent equatorial angles and perfect registration. A single decoder may learn all settings after the cut. Require the eight probabilities at every triple. The rotated sharp [49U](sixrays-proof.md) subfamily suggests a candidate lower bound of $15/16$ on the [50A](qubitshare-proof.md) retained fraction. For an upper bound try extracting a common amount of input-independent output from **every** setting. A scalar subtraction need not be the most general classical measurement.

## Prior work

[Filippov, Heinosaari and Leppäjärvi, Proposition 1](https://arxiv.org/pdf/1609.08416#page=5), [published](https://doi.org/10.1103/PhysRevA.95.032127), identify the trivial noise content of one observable. In quantum theory it is the sum of minimum eigenvalues. [Cope and Uola, Eqs. 12–14](https://arxiv.org/pdf/2207.05722#page=7) and [50A](qubitshare-protocol.md) establish the memory program. [The all-noisy-qubit compatibility result](https://doi.org/10.1103/PhysRevLett.132.250202) concerns a different family of measurements. [Bagan et al.](https://doi.org/10.1103/PhysRevLett.89.277904) compare local estimates on several copies. The three outputs here are correlated and only one input was given. Searches by phase estimation, intrinsic noise, rank-one support, cloning and subsequent work did not settle the minimum for this device. Priority unverified.

## Tests

First search for a counterexample to the scalar subtraction at arbitrary angles. Include repeated axes, antipodal and permutation changes, distinct choices of global rotation and regular and random scans. Compare independent matrix and moment calculations at tolerance $10^{-10}$, seed 5002. A lower sum than $1/16$ rules out this scalar argument. If the bound survives, seek an analytic proof or a rigorous certificate, and test the actual residual measurement. Do not infer optimality from a grid. Keep instrument and time or energy statements separate.

## Queries

~~~text
1 incompatibility weight continuum phase measurement qubit rank one POVMs all equatorial triples optimal phase estimation memory cost incompatible fraction cloning
2 site:arxiv.org compatibility weight covariant sets phase POVMs qubit sharp loss countable infinitely many measurements supported rank 1 qubit effects steering detection efficiency
3 site:arxiv.org phase covariant qubit cloning local measurements equatorial phase estimation fidelity three qubits nonadaptive optimal directions trine all identical copies
4 site:arxiv.org extract classical noise content observables noise content incompatible joint measurability noise POVM sum minimum eigenvalue trivial noise phase measurements
5 site:arxiv.org single qubit optimal estimation phase local equatorial measurement three clone sum norm rank-1 POVM Bloch vectors sharpness fidelity 2025
6 site:arxiv.org common classical part of a measurement incompatibility weight steering weight symmetric qubit measurements nonclassical fraction hidden states rank one POVM 2026
7 site:arxiv.org Barbieri Filippov noise content POVM smallest eigenvalue general probabilistic theories distinguish trivial noise on a measurement
8 site:arxiv.org qubit general POVM purity sum Bloch vector lengths average minimum eigenvalue noise content intrinsic POVM unsharpness robustness sharpness measure
9 site:arxiv.org cloning conjecture accessible fidelity phase estimation single qubit covariant cloning output measurement product trine equatorial axis optimization
~~~
