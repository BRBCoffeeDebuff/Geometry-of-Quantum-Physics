# 54E · Must the mark survive perfectly for an unknown input?

30 December 2026 UTC · [Source d7a3364](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d7a33645c65e96e42fe4b4c09a6a735f26d493b8) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

[54D](paritymark.md) permits four separately prepared quantum messages. Impose one extra physical premise. A trusted unknown input qubit in one of four calibrated directions reaches a station with a binary history $h$. At each $h$ the station has one fixed channel acting on the unknown qubit with no classical input label. The receiver gets its output and later chooses between four signed readers. No data-program tensor product at the receiver is assumed. Do the specified input and output means force the two maximally mixed input images to have orthogonal support? Can the input itself be recovered? Seek a quantitative stability statement independent of receiver dimension. Give the smallest comparison that fails if a reader setting or the input premise is removed.

## Prior work

* [Nielsen and Chuang, Eq. (8) and conclusion on p. 2](https://arxiv.org/pdf/quant-ph/9703032#page=2), [published](https://doi.org/10.1103/PhysRevLett.79.321), prove orthogonality of programs for distinct unitaries. [Heinosaari and Tukiainen, Proposition 7](https://arxiv.org/pdf/1412.0419#page=11), [published](https://doi.org/10.1007/s11128-015-1025-x), prove a related result for distinct sharp observables. [Post-processing assistance, Proposition 1](https://arxiv.org/pdf/1610.07319#page=8), [published](https://doi.org/10.1007/s11128-017-1541-y), and [approximate processors](https://arxiv.org/pdf/quant-ph/0510161#page=2), [published](https://doi.org/10.1103/PhysRevA.73.022345), address variations. Here two channels may encode input and history jointly without independent program states. Only single-reader statistics are supplied.
* [Choi, Johnston and Kribs, Theorem 6 and subsequent discussion](https://arxiv.org/pdf/0811.0947#page=7), [published](https://doi.org/10.1088/1751-8113/42/24/245303), treat multiplicative domains in error correction. [Kretschmann, Schlingemann and Werner](https://arxiv.org/abs/0710.2495) give continuity of dilation. [Bowles et al., Lemma 2](https://arxiv.org/pdf/1801.10446#page=5), [published](https://doi.org/10.1103/PhysRevA.98.042336), treat Pauli self-testing and conjugation ambiguities. Preserving sharp operators and multiplying their relations are established techniques. This application asks specifically how much history can be read **at the cut** from finite mean data. Literature and citations sampled selectively.

## Predeclared checks

Use four trusted input directions after compensating the known first turn, ticks 0, 3, 6, 9. Compare second-edit and final tick pairs $(0,0),(0,9),(1,11),(1,8)$ so the nominal axes are $-15$ and $75$ degrees for either edit. On the marked history the second pair alone negates the cosine component. Compare an unmarked wave, the [four-level construction](paritymark-proof.md), partially overlapping marks, unsharp readers and channels with private environments. Verify the inferred distinction against exact trace distance and an independent density matrix calculation, require $10^{-10}$ agreement for equalities and no bound violation beyond $10^{-9}$. Hold out larger output dimensions and nontrivial mixtures. Specify one 99% score test accounting for missing outcomes, calibration and preparation quality. All results prospective or simulated.

## Queries

~~~text
1 quantum programmable processor no programming theorem unitary distinct programs pure orthogonal Nielsen Chuang approximate programming reversible channels program retrieval mixed Choi
2 quantum memory random access unknown state preserve qubit two decoder channels one retrieve identity second independent program Pauli rotations quantum error correction no information without disturbance
3 site:arxiv.org no programming theorem programmable quantum channels approximate lower bounds distinguishability orthogonality Nielsen Chuang exact retrieval mixed states unitary programming entanglement fidelity
4 site:arxiv.org programmable measurement different sharp projective observables orthogonal program states no programming theorem measurements effect Heinosaari detector
5 site:arxiv.org approximate error correction information disturbance trace distance recover unknown quantum state external flag environment quantum erasure recoverability
6 site:arxiv.org pure state self testing channels prepare and measure sharp binary input trusted measurements qubit tomography gate self testing channel Wigner isometry robust sequential
7 site:arxiv.org qubit program distinguishability no-programming approximate observables orthogonal programming information fidelity quantitative tradeoff processor angles HZB
8 site:arxiv.org self testing extraction anticommuting Pauli sigma Y complex conjugate transposition flag operator certification selftesting Pauli transpose chirality tomography
9 site:arxiv.org prepare and measure self-test quantum channels approximate intertwining products robust quantum information distinguish orthogonal encodings rigidity Pauli swap
10 site:arxiv.org compressed observables multiplicative domain unital completely positive maps sharp measurements exactly correctable quantum algebra error correction observables
11 site:arxiv.org flag memory orientation self test Pauli anticommuting operators self testing reductions Bell tests sum of squares robustness Choi Pauli sets channels input certified
~~~
