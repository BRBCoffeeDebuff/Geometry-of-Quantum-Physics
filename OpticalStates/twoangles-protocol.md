# 48Z · When does a pair always admit two angle tags?

30 December 2026 UTC · [Source 71678de](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/71678de40baf6dc438bf1ce91dd3e67c7b699a32) · [Plan](../RESEARCH_PLAN.md)

## Prior and claim

Consider [48Y's time-resolved independent routing](phasecards-proof.md) at one fixed positive delay, common marker overlap and arbitrary scanned phase, restricting the incident support to zero, one or two photons. Compare source-dependent tag distributions with a single affine assignment on all preparations. Ask if the elementary harmonic obstruction for a pair is also sufficient to mark the boundary. Check applicability of planar positive-map results before doing any numerical work.

* [Filippov and Magadov, Prop. 4](https://arxiv.org/pdf/1604.01716#page=4), [journal](https://doi.org/10.1088/1751-8121/aa5301), give the two-fold positivity condition for unital qubit maps. Applied to the planar multiplier $(r,r,0)$ it selects $2r^2\le1$. [Müller-Hermes](https://doi.org/10.1063/5.0049533) studies tensor squares and decomposability. [Caves, Fuchs and Rungta, Eq. (3.3)](https://arxiv.org/pdf/quant-ph/0009063#page=9) and [Horodecki et al., Theorem 3](https://doi.org/10.1016/S0375-9601%2896%2900706-2) give the two-body separability criterion needed in the real plane. Count the mathematical threshold implicit in this combination as prior. Seek a direct two-angle rule and check it suffices for all clock outcomes without assuming arbitrary local phase scans.
* [48Y's prior work](phasecards-protocol.md) covers optical implementations and compatibility. A mixture-respecting assignment is stronger than independently fitting every source. Search limited to indexed results and selected citation chains. No priority claim.

## Tests

Derive the conditional state at each arrival pair, retaining hidden labels. Build explicit positive angle lists if possible. Test random complex inputs including internal states and arbitrary independent local phases as a stronger numerical control. Compare at, below and above the claimed threshold. Include a pair with unobserved orthogonal labels, a basis change, the maximally coherent pair and a broken mixture-consistency example. Verify all joint probabilities to $10^{-8}$. Check the interpretation of the existing [48Y test](phasecards-check.md) rather than launching a new significance comparison.

## Queries

~~~text
1 positive tensor products Pauli diagonal qubit maps tensor stable positivity Filippov Magadov two copy condition lambda 1/sqrt2 theorem
2 site:arxiv.org tensor square positive maps qubit Pauli diagonal 2 tensor stable positive theorem tensor product Filippov optimal positive
3 site:arxiv.org qubit planar Pauli product equatorial hidden variable representation separable n tensor positive maps noisy GHZ depolarizing channels lambda real quantum states
4 site:arxiv.org locally real quantum theory rebit bipartite separability partial transpose real product decomposition Caves Fuchs Rungta Bloch plane
5 site:arxiv.org two qubits tensor stable positive map 2025 2026 higher tensor powers Pauli channels entanglement annihilating Filippov criteria
6 site:arxiv.org tensor stable positive maps phase covariant Pauli diagonal GHZ conjecture positivity n-copy sharp threshold 1/sqrt(2)
7 site:arxiv.org measurement incompatibility equatorial qubit pair correlations separability noise tensor product sharp planar visibility 1/sqrt2 entanglement annihilating
8 "Filippov" "gap" tensor square positive maps Müller-Hermes positivity criterion proof qubit decomposability Pauli theorem
9 site:arxiv.org equatorial Bloch plane separability rebit hidden classical angles simulation photons noisy measurements separable POVM plane tensor positivity 2026
10 site:arxiv.org affine preparation noncontextual models POVM postprocessing equivalence joint measurability sinusoidal visibility qubit phase measurement Spekkens 2017
11 site:arxiv.org equatorial qubit planar correlations local hidden state affine preparation noncontextual Born rule classical representation joint measurement phase cosine
~~~
