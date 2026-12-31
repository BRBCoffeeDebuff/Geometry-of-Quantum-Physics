# 68T · Do small measured returns certify a nonzero signal for the two loops?

31 December 2026 UTC · [Source dd1bdf73](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dd1bdf736311519aeac913258cdcdb4eb636276d) · [Plan](../RESEARCH_PLAN.md)

## Question before the calculation

Take the maximum-power case of [68S](twoloops.md). Drop exact isoclinicity and keep four rank-r projectors in dimension $2r$. Use uniform illumination on the initial space. For each pair record transmission $c$ and total return $Y$. As a second design apply the coherent reflection $R_j=2P_j-I$ to the initial space i and check how much remains in i. Both designs should estimate the same mean squared error around half transmission. Ask for a dimension-independent lower bound on actual unnormalized interference and whether a small average can protect a biased probe.

## Prior results

* [Kaniewski, Tomamichel and Wehner, Eqs. (1) and (4)](https://arxiv.org/pdf/1402.5722#page=2), [PRA](https://doi.org/10.1103/PhysRevA.90.012332), use expectations of anticommutators. A vanishing mean need not give a small squared norm. [Ostrev and Vidick, Lemma 7 and Eqs. (6)–(7)](https://arxiv.org/pdf/1609.01652#page=8), [QIC](https://doi.org/10.26421/QIC18.7-8-6), turn an approximately anticommuting balanced pair into an exact pair with state-dependent error. Their Lemma 8 starts from a nonlocal game. [Single-system Pauli certification, §V, Eqs. (22),(25)](https://arxiv.org/pdf/2012.07593#page=6), [PRA](https://doi.org/10.1103/PhysRevA.103.062604), obtains robustness for temporal correlations.
* See the [isoclinic loop and order survey](twoloops-protocol.md) and [squared commutator comparison](thirdaxis-protocol.md). These include the two output ports for general unitary gates. Here bound the original attenuating loop product directly from the six imperfect local pairs. Search included approximate Clifford relations, projector errors, related optical measurements and subsequent work. Coverage limited to indexed and accessible sources. No novelty claim.

## Design

Work in root mean squared amplitude. Try the off-diagonal blocks of three reflections relative to A, contraction estimates and the distance between two wave amplitudes. Aim for a positive lower bound on the difference power when all six coherent calibration fractions are at most .0001. No dependence on mode count. Try breaking the result with small defective sectors, independently tilted projectors, biased launch and a relative phase. Compare full wave propagation to calibration by both designs, including non-Pauli filters and common basis changes. Count all launches. Set any sample sizes using the proved bound before drawing trials. One joint test with family false rejection at most .001 including calibration. Target .001 miss probability at a zero port with ideal calibrations. State the accuracy needed to operate the coherent reflections, and compare the budget using only recorded filter passes. Algebra tolerance $10^{-9}$, seed 68020, five standard errors. Treat generic wave optics and quantum propagation identically.

## Search log

~~~text
site:arxiv.org near isoclinic subspaces almost equiangular projections approximation Clifford algebra estimates normalized Frobenius norm
site:arxiv.org robust Clifford algebra self testing anticommutators state dependent norm Pauli braiding test approximate representations
site:arxiv.org approximate anti-commuting matrices normalized Frobenius norm dimension independent Clifford spin factors robust stability
site:arxiv.org approximate projective measurement anticommutator squared measurement incompatibility error Pauli normalized trace robustness
site:arxiv.org robust self-testing effective anti-commutator overlapping Pauli measurements sequential repeated projective Lüders operators bounds
site:arxiv.org sequential isoclinic subspaces calibration projections loop holonomy almost scalar compressions error bounds stability imperfect measurements
site:arxiv.org approximate representation trace Clifford generators error product word state-dependent near anticommute self testing quantum gate certification
site:arxiv.org "effective anti-commutator" Kaniewski robust Clifford algebra uncertainty multi measurements
site:arxiv.org dimension independent "approximate" "isoclinic" projections error correction recovery trace holonomy equiangular
site:arxiv.org "almost anticommuting" Clifford algebra stability Hilbert-Schmidt spin representations robustness 2025 2026
"Clifford" approximate anticommutation normalized Frobenius norm bound Slofstra Prakash Vidick dimension site:arxiv.org
site:arxiv.org CHSH n Clifford anti-commute robust self-test approximate representations Ostrev RSW bounds
"pairwise" "anticommutator" near-optimal approximate representations Clifford observables sequential measurements robust tracial estimates 2025 2026
site:arxiv.org robust self testing Pauli anti-commutation in sequential prepare measure correlations single system temporal Bell
site:arxiv.org "Clifford" "almost anti-commuting" unitary approximate anticommutation Vidick dimension bound
"almost isoclinic" subspaces "holonomy" estimates repeated measurements approximate projections stability
"approximate Clifford" algebra "anticommutator" matrix stability rigidity tracial quantum 2026
"Entanglement of approximate quantum strategies" Clifford Vidick Slofstra CHSH(n) bound site:arxiv.org
site:arxiv.org "anti-commutation" CHSH(n) "Clifford" lower bound entanglement games Ostrev Vidick
site:arxiv.org robustness "binary Pauli measurements" temporal projective measurements certification self-testing
"Entanglement of approximate quantum strategies in XOR games" DOI published Ostrev
"anticommutator" "interferometry" sequential reflection probabilities calibration Clifford state dependent measurements 2026
site:arxiv.org measuring squared anticommutator sequential projector reflection survival incompatibility OTOC Pauli unitary projector weak measurement
site:arxiv.org Clifford witness anticommutation measurement overlap filter order "commutator" interferometry projector survival product propagator 2026
~~~
