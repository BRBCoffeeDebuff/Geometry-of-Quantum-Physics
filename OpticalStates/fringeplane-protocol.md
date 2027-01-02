# 54A · Does the score actually identify a plane of rotations?

30 December 2026 UTC · [Source 112737d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/112737d92d2a466bfd113c62602e814d3f452371) · [Plan](../RESEARCH_PLAN.md)

## Question and comparison

Use the [independent inputs of 53Z](freshphase.md) with at least one link. On each link allow a real unit ball of any finite dimension at least two. Every allowed update is affine from the entire incoming ball to the outgoing ball. Use a final affine signed expectation in $[-1,1]$. Classical normalized Stokes light and a qubit are examples. Allow arbitrary stage rules, without common axes, group law, assumed rotations or equal dimensions. No other carrier. Determine the maximum cosine score and what exact or approximate saturation implies about the states, gates and readout on every link. Seek a mean-square bound independent of the number of links. Check what happens when only the dimension is retained. Does success fix the kind of system or a unit of action?

## Related work

* [Tavakoli et al., Eq. (15) and Fig. 1](https://arxiv.org/pdf/1801.08520#page=4), [published](https://doi.org/10.1103/PhysRevA.98.062307), and [general prepare-and-measure certification](https://arxiv.org/pdf/2306.00730#page=1), [published](https://doi.org/10.1103/PhysRevLett.131.250802), already infer preparations from witness saturation given quantum assumptions. [Sequential random access codes, Result 1 and §IV](https://arxiv.org/pdf/1905.06726#page=3), [published](https://doi.org/10.1088/1367-2630/ab3773), test instruments.
* [Unitary operations, Theorems 1–2 and Eq. (19)](https://arxiv.org/pdf/2604.19911#page=3), [published](https://doi.org/10.1103/94pf-njhr), uses a variant of an assisted random access code. [General communication network, Fig. 1](https://arxiv.org/pdf/1505.01736#page=1), [published](https://doi.org/10.1103/PhysRevA.92.022351), and [53Z's task B sources](freshphase-protocol.md) set the context. The specific issue is a common first harmonic test across **all cuts** of an arbitrary chain, without specifying a Hilbert space of complex amplitudes.
* [Masanes and Müller, Theorem 2](https://arxiv.org/pdf/1004.1483#page=6), [published](https://doi.org/10.1088/1367-2630/13/6/063001), derive a ball for a two-level system from other requirements. Here roundness is an explicit assumption to challenge. [Polygon effects, Fig. 8](https://arxiv.org/pdf/1803.11006#page=16), [published](https://doi.org/10.1103/PhysRevA.97.062102), and [polygon theories, §4, Fig. 3](https://arxiv.org/pdf/2107.09184#page=6), [published](https://doi.org/10.1103/PhysRevA.104.032220). These countermodels predate our application. Selective search and citation checks do not establish priority.

## Before computing

Compare the ordinary two-path law directly with the first harmonic score at twelve ticks and reference $23\pi/12$, ideal 0.5. Test exact rotation in randomly chosen frames, anisotropic contractions, translations, mixed dimensions, a deliberately changed norm and underresolved grids. Check every cut by forward and backward propagation, compare independent complete enumeration at small sizes to $10^{-10}$ and all claimed inequalities to $10^{-9}$. Hold out five and seven ticks, heterogeneous chains and an unused third direction. If the exact implication fails, retain the smallest counterexample. For a statistical application state how much precision the near-ideal statement would really need.

## Queries

~~~text
1 self testing transformations sequential prepare and measure phase rotation sum cosine inputs qubit dimension witness Fourier chain binary output sequential communication
2 self testing prepare measure continuous qubit cosine witness Fourier phase uniform inputs rigidity Bloch ball theorem classical shared randomness dimension quantum correlations
3 site:arxiv.org self-testing qubit unitary transformations prepare transform measure network sequential measurement unitaries Bloch vectors robust prepare measure self-testing qubits channel
4 site:arxiv.org generalized probabilistic theory euclidean ball communication dimension witness self testing systems dimension prepare measure Tsirelson bound cosine rigidity xor
5 site:arxiv.org sequential quantum communication single qubit sequential function Fourier cosine sum score rigidity self testing temporal correlations communication complexity
6 site:arxiv.org self-test qubit dynamics sequential projective unitary transformations prepare measure network semi device independent channels quantum communication dimension witness phase rotations 2026
7 site:arxiv.org sum of cosines xor game communication protocol self test qubit Bell functional maximum phase equatorial state Schmidt coefficients singular vector spectral norm 2 design measurement Bloch bound
8 site:arxiv.org real quantum theory euclidean ball generalized probabilistic theories communication witness unit ball square gbit two sharp measurements physically distinguishable states phase group
9 site:arxiv.org self-testing continuous equatorial qubit sets prepare and measure analytic quantum bounds dot products cosine sums dimension witness unitary transformations 2026
10 site:arxiv.org self-testing qubit prepare measure channels quantum dynamics semi-device independent random access codes sequential tests saturation Bloch vectors
11 site:arxiv.org self-testing qubit unitary channel cosine game repeated sequential self testing multiple transformations memory stationary phase Pauli measurements self-test gates
12 site:arxiv.org retrieving qubit state from dimension witnesses on the Bloch sphere projective design arbitrary number settings Tight frames vector correlation Bell inequalities self-testing prepare measure
13 site:arxiv.org polygon state spaces generalized probabilistic theory even regular polygon dual cos pi Janotta effect space ray
14 site:arxiv.org preparation measurement witness analytic solution two design tight frames Platonic Bell inequalities preparation measurements self-testing exact cosine sum states dimensions semi device-independent orthogonal Procrustes
15 site:arxiv.org generalized probabilistic theories reversible systems Bloch ball Fourier representations phase group boxworld rotations dimensions polygon
16 site:arxiv.org 2026 self testing rotations Fourier Bloch effect cosine XOR game prepare dimension witness phases self-testing higher dimensions
~~~
