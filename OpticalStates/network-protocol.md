# 38Y · A passive network in place of a free metric choice

29 December 2026 UTC · [Source ba34256](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ba342566f8b290d5c46b03e9497735bf855cdd63) · [Three-ring counterexample](simplex.md)

## Minimum question

Suppose the step costs arise from a network of ordinary positive two-terminal capacitors with a reference conductor, fixed internal charges and no external active elements. The kinetic matrix of the corresponding phase variables is proportional to the inverse reduced capacitance. Can such a device admit an unwanted simultaneous deposit even though every pair passes? Can auxiliary electrodes change the answer? Distinguish exact matching to one frequency from independently compensated site energies.

## Predecessors and limits of the search

* **Closest identity.** [Richman, Shokrieh and Wu, Eqs. 4.1–4.3 and Prop. 4.2](https://arxiv.org/pdf/2308.03859#page=8), [listed as accepted](https://imstat.org/journals-and-publications/annales-de-linstitut-henri-poincare/annales-de-linstitut-henri-poincare-accepted-papers/), express inverse grounded Laplacian entries as separating two-forest counts over tree counts. They trace the resistance formula to Kirchhoff and its kernel version to earlier graph theory. The weighted case follows by parallel copies and continuity. Use that representation to test the integer-energy inequality and its equality cases.
* [Devriendt, Linear Algebra Appl. 2022](https://doi.org/10.1016/j.laa.2022.01.002), [Lemma 1 and triangle argument](https://arxiv.org/pdf/2010.04521#page=11), relates graph Laplacians, simplices and Schur complements. [Dörfler and Bullo, IEEE Trans. Circuits Syst. I](https://doi.org/10.1109/TCSI.2012.2215780), [Theorem 3.4](https://arxiv.org/pdf/1102.2950#page=15), analyze the connections surviving network reduction. See also [Wang, 2026 preprint](https://arxiv.org/abs/2606.18061) for recent work on resistance minors, forests and reduction.
* [38X and its cited precedents](simplex-protocol.md) cover the empty-sphere interpretation, the electrostatic quadratic form and charge frustration. The same Laplacian equations describe static capacitors and resistive potentials, with distinct physical units. Treat network reduction, potentials, forest identities, and the nonnegative cut representation as prior methods. Focus on the implications and limitations for a signed mark after one resonant transfer. The public search on graphs, charge arrays and optical motivation is incomplete. No claim of priority.

## Frozen checks

1. Compare arbitrary positive quadratic costs with the inverse of a grounded capacitor matrix. Allow a network of any finite size. Test a cut vertex, a disconnected set after removal of ground, several electrodes behind one junction, an eliminated uncharged internal node and the suspended assumption of exact site calibration. Require an argument for all integer patterns and distinguish energy from dynamics. Identify any prior physical input behind the integer scale.
2. Primary observable is the third cross coefficient $G_{12}$ under independent calibration of $G_{13}=G_{23}=2/3$ and $G_{ii}=1$. Compare $G_{12}=1/3$ of 38X with the lowest possible passive value. Propagate calibration intervals of 0.005 on both other links and on $G_{33}$. Use the worst-case midpoint with absolute 0.005 systematic allowance on $G_{12}$ and assumed sub-Gaussian noise scale 0.1. Total one-sided risk 0.01 split between the two benchmark classes conditional on calibration. Specify a route to spectroscopy without relying on rare transition counts. Zero deviations from quantum mechanics are expected.
3. Check direct energy, matrix inversion, an independent weighted-forest calculation and the gap from enumeration. Use exact small integer circuit cases, every unweighted connected graph including the reference through five vertices, and held-out weighted graphs through seven vertices. Check all signs, reference convention, cuts and a broken passivity control. Use absolute tolerance $10^{-9}$ on resolved energies. Count graphs as checks, never independent physical trials.

## Search ledger

n9930–33 used literature search, the rest web search.

~~~text
n9930  effective resistance metric hypermetric inequalities cut cone spanning two forests Delaunay simplex discrete electrical potential charge Kron reduction graph
n9931  inverse grounded Laplacian Green function spanning forests covariance kernel grounded network tree matrix two connected components
n9932  graph Laplacians hyperacute simplex inverse M matrix positive definite inverse minimum charge integer lattice Voronoi Delaunay Coulomb blockade graph cuts
n9933  single electron Coulomb blockade capacitance matrix inverse positive energy excess virtual tunneling electron hole pair inequalities ground degenerate dots convexity
n9934  site:arxiv.org effective resistance metric cut cone two forests hypermetric inequality strict electrical network forest decomposition Green function Laplacian
n9935  site:arxiv.org graph laplacian resistance hyperacute simplex grounded inverse M matrix Schur complement forest effective resistance metric link Schur complement Devriendt
n9936  site:arxiv.org inverse grounded Laplacian minors two forests Green function cofactor cut decomposition effective resistance spanning trees
n9937  site:arxiv.org capacitance network charge stability diagram tunnel dot Coulomb blockade array nearest neighbor multi electronic transitions ground state convex charge network capacitance dual lattice
n9938  "resistance distance" "cut cone" metric two spanning forests incidence electric hypermetric inequalities cuts l1 metric effective resistance decomposition
n9939  site:arxiv.org "two-forest" resistance metric probability two trees separated equation effective conductance resistance forests spannning forest
n9940  site:arxiv.org "Kron reduction" Dörfler Bullo connectivity nodes graph Schur complement connected loopless positive weighted conductance
n9941  "resistance" "hypermetric" electric network effective resistance Delaunay inequality resistance metric decomposition hyperacute strict cut sum combinatorics
n9942  "Kron Reduction of Graphs with Applications to Electrical Networks" 2013 ieee doi theorem conductance Dorfler Bullo
n9943  "Counting two-forests and random cut size via potential theory" published journal 2024 2025
n9944  site:arxiv.org graph resistance strict triangle equality cut vertices simplex separability resistance distance tree grounded inverse incidence forest Dirichlet matrix decomposition positivity cut metric
n9945  "Counting Two-Forests and Random Cut Size via Potential Theory" "10." Shokrieh Wu journal 2026 DOI
n9946  "effective resistance" "cut" "hypermetric" spanning forests one negative type strict hypermetric resistance metric graphic block connectivity
n9947  site:arxiv.org electrostatics capacitance charging network inverse capacitance minimum integer single-electron island ground state quantum dot matrix collective tunneling capacitance pair screening
~~~
