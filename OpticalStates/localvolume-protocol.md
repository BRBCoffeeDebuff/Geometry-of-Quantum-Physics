# 54C · Can twelve readings expose the hidden coordinate?

30 December 2026 UTC · [Source 488bad7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/488bad7bbf1537fdbf79e3b3ce35d5da9a5410fe) · [Plan](../RESEARCH_PLAN.md)

## Comparison before computing

At [54B's extra link](tworeadings-proof.md) choose four prefixes (initial tick and first interior edit) and three suffixes (second edit and final tick, other edits zero). All controls on the twelve-tick grid. For each combination keep the mean signed reading, append a column of ones and form the determinant. Compare the original wave, arbitrary two-dimensional affine models, a single Euclidean ball carrier including a qubit, and the constructed split-coordinate device. Do not conflate an abstract convex body with a physical proposal.

## Prior work

* [Batle and Bednorz, Eqs. (1)–(2) and Table III](https://arxiv.org/pdf/2202.03197#page=2), [published](https://doi.org/10.1103/PhysRevA.105.042433), already give **exactly this determinant test** with $k+1$ preparations, $k$ binary effects and a certain outcome. In their normalization responses are probabilities. [Rybotycki et al., leakage null tests, p. 2](https://arxiv.org/pdf/2405.18827#page=2), [published](https://doi.org/10.1002/qute.202400264), and the [single-measurement variant](https://arxiv.org/abs/2305.08395), [published](https://doi.org/10.1103/PhysRevA.108.062202), extend related tests. No claim to a new witness.
* [Regularity radius, Eqs. (4)–(5) and reference 18](https://arxiv.org/pdf/1806.09988#page=2), [published](https://doi.org/10.13001/1081-3810.3749), give the distance to singularity for independent entry errors, including the rank-one simplification due to Poljak and Rohn. The normalization column here is fixed. [54B's tomography sources](tworeadings-protocol.md) give additional context. Selective search.
* The open application is whether a small set of accessible preparations and effects of this particular example gives a robust separation, including from a ball. Work out the precise scope under common randomness and unused directions. A positive determinant alone need not exclude a qubit.

## Protocol

In simulation reduce redundant rotations and optimize the entrywise distance from a singular augmented matrix over the accessible distinct quadruples and triples up to outcome sign. Use a deterministic choice among numerical ties, retain the design for any future data. No search on observed trials. No claim of a certified global optimum from floating point. Independently check the chosen radius with endpoint determinants on the 12-dimensional error box, to $10^{-9}$. Include duplicated settings, a genuine third Euclidean coordinate, changed axes and deliberately mismatched histories. Use the same joint confidence box for both comparisons, two-sided family error 1% over twelve signed means. Budget 20,000 independent readings per pair and 0.005 absolute calibration bias. Include missing trials. Hold out attenuation and examine whether a spare real coordinate in a qubit could explain the reversal.

## Queries

~~~text
1 prepare measure dimension witness affine rank matrix determinant GPT dimension witnesses Bowles Brunner four preparations three measurements unit ball lower bound experimental errors
2 site:arxiv.org beyond qubit experimental rank test determinant real Hilbert space qubit preparations measurements dimension test affine GPT simultaneous probability zero determinant
3 site:arxiv.org general probabilistic theories rank witness four preparations three measurements determinant real quantum dimension witness null test rank qubit
4 site:arxiv.org minimum width simplex normed spaces l infinity approximating points by hyperplane chebyshev vertical perturbation matrix rank distance singular inverse norm infinity one
5 site:arxiv.org Oettli Prager interval matrix distance singularity componentwise perturbation rank regularity radius Rohn Poljak norm max absolute entries
6 site:arxiv.org dimension witness prepare measure nonlinear determinant probability matrix smallest dimension classical quantum real versus complex qubit experiment extra dimension rank
7 Poljak Rohn regularity radius interval matrix distance singularity maximum norm induced one norm infinity Hladik Hartman
8 qubit real complex Hilbert dimension test determinant witness experiments rank 4 states 3 measurements zero test distance qubit Bednorz 2026
9 generalized probabilistic theory affine tomography smallest witness dimension null witness determinant extra space 2026 qubit preparations rank
~~~
