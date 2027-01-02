# 49C · What does a pairwise arrow rule cost three receivers?

30 December 2026 UTC · [Source f980b5e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f980b5e3dfcbc7036cdc79f5e7f1a1d675d2fcbc) · [Plan](../RESEARCH_PLAN.md)

## Comparison

One unknown equatorial qubit goes into a fixed, deterministic quantum channel with three labeled qubit outputs. Uniformly average the matched single-receiver sign over the six inputs in [49B](thirdreader.md) and the receivers. Require every pair of outputs, for each pure input phase, to admit the independent sinusoidal responses of [49B](thirdreader-proof.md). The hidden mixture may be phase specific. A single law for all triple signs would be stronger. Compare the unrestricted channel, the best pair-compatible channel and measurement followed by preparation. Count the extra physical resources. No access to the source label is allowed in the channel.

## Prior

* [D'Ariano and Macchiavello, Sec. on single-particle fidelity, Eqs. 41–47](https://arxiv.org/pdf/quant-ph/0301175#page=5), [published](https://doi.org/10.1103/PhysRevA.67.042306), and [Buscemi et al., Eqs. 29 onward](https://arxiv.org/pdf/quant-ph/0407103#page=5), [published](https://doi.org/10.1103/PhysRevA.71.042327), optimize phase cloning. [2026 SDP study, p. 11](https://arxiv.org/pdf/2605.21274#page=11), preprint consulted, recovers the single isometry for three outputs.
* [Buscemi et al., Sec. V](https://arxiv.org/pdf/quant-ph/0602125#page=11), [published](https://doi.org/10.1103/PhysRevA.74.042309), examine entanglement between two outputs of optimal broadcasting maps. [Rezakhani et al., Sec. III B](https://doi.org/10.1016/j.physleta.2004.12.015) examine optimal output separability in a two-output family. [D'Ariano et al.](https://doi.org/10.1103/PhysRevA.77.032344) consider decorrelation, which excludes classical correlations we permit. [Tóth Eq. 23 and optical tests](thirdreader-protocol.md) supply the pair witness. The exact constrained three-output optimum is the residual question. Search limited to indexed results, selected references and later papers. No priority claim.

## Checks and rejection

Bound the optimum without assuming symmetric support or even covariance of the competitor. Produce a valid channel if attainable. Compare an operator bound built directly from six probes with propagation on all matched probes and independent analyzer directions, also test full two-qubit states and the triple record. Use three additional source phases and stress the bound with random asymmetric channels. Include a conventional optimum and an implementation given the label as broken controls. Verify probabilities and spectra to $10^{-8}$. Seed 4903.

Use one proposed comparison of the average matched sign at efficiency .90 with .005 absolute score bias per model and one-sided .01 risk. Keep all launches. State the exact model class a high score would rule out, including the restriction to a single qubit. Additional variants are numerical controls.

## Queries

~~~text
1 phase covariant qubit cloning separability between clones optimal tradeoff pairwise separable clones machine 1 to M phase fidelity separable cloning
2 site:arxiv.org qubit cloning without entangled copies optimal cloning separable output 1 to 3 phase covariant quantum broadcasting fidelity bound
3 site:arxiv.org optimal phase covariant cloning Dicke states average fidelity correlations spin squeezing collective cloning inequality equatorial pairwise entanglement phase estimation
4 site:arxiv.org optimal measure prepare separable clones output quantum cloning entanglement free phase covariant 2025 2026 qubit
5 site:arxiv.org quantum correlations among outputs of cloning machine 2 particle marginals separability phase covariant cloning 1 to M Werner universal symmetric separable
6 site:arxiv.org optimal unentangled clones Bae Acin Horodecki separable output phase covariant cloning economical fidelity site:arxiv.org
7 site:arxiv.org 'separable cloning' optimal bounds cloning separable copies cloner without entanglement
8 site:arxiv.org quantum cloning decorrelation superbroadcasting clone pairwise correlations separable phase covariant restricted correlations tradeoff
9 site:arxiv.org 'phase-covariant' broadcasting one to three correlation cloning global local fidelity quantum channel weights adjacent qubits co-measurability
10 site:arxiv.org clone single qubit to many phase covariant channel inequality quantum Fisher information broadcasting marginal separable qubits 2026
11 site:arxiv.org phase covariant cloners equator Dicke spin ladder Choi sector fidelity three qubits separability cloning with separable outputs 0.8125
12 "phase-covariant" cloning "separable" outputs 1 to 3 optimal pairwise correlations 5/8 fidelity 13/16 power
13 site:arxiv.org symmetric cloning 1-N optimal trade off single clone fidelity collective correlations XX YY total spin separable broadcasting optimal fidelity 1 to 3
14 site:arxiv.org 2026 optimal cloning separable multiple copies entanglement between clones phase covariant channel Choi qubit time crystal synchronization
15 site:arxiv.org phase-covariant broadcasting qubits equatorial spin coherent state multipartite entanglement channel correlation performance 1 to M broadcasting many
~~~
