# 38Y · Test one passive inequality and check the graph argument

[Reader](network.md) · [Proof](network-proof.md) · [Protocol and precedents](network-protocol.md)

## Prospective energy test

Use independently addressable signed charge states on a single local device with exchange switched off. For each pair, the mixed change in energy, in calibrated units, obeys
$$
G_{ij}=\frac{E(e_i+e_j)-E(e_i)-E(e_j)+E(0)}{2E_0}.
$$
One may also measure the shift of the $i$ transition when $j$ is charged. Use a common independently calibrated energy reference. A constant background and fixed linear terms cancel in the mixed difference. Calibrate $G_{ii}$ by a symmetric second difference. Check reverse signs, leakage into other islands, reservoir bias, charging of nominally floating conductors, gate dependence, thermal relaxation and dispersive shifts separately. Calibrate both signs of charge and the conversion between energy and measured frequency.

The passive prediction is $G_{12}\ge G_{13}G_{23}/G_{33}$. The opposing abstract spectrum predicts $G_{12}=1/3$ with $G_{13}=G_{23}=2/3$ and $G_{33}=1$. At independent calibration errors bounded by 0.005, the conservative passive limit is
$$
a_{\min}=\frac{(2/3-0.005)^2}{1+0.005}=0.43562465\ldots
$$
At exact matching the limit is $4/9$. The [exact realizations](network-control.csv) use rational weights. The comparison needs no spontaneous three-step events.

Use the [specified threshold](network-test.csv) 0.38447899. A smaller mean challenges the reduced passive network. A larger mean challenges the specified three-step tie. An intermediate value could be incompatible with both in a tighter analysis. This decision only separates the two predeclared benchmarks. If the other coefficients are not independently within calibration limits, neither conclusion follows. Treat ambiguous assignments of records both ways and require agreement. A sign error, drifting reference or operation outside the quadratic regime is a model failure to check before interpreting a rejection.

Assume each independent determination of $G_{12}$ has centered sub-Gaussian scale at most 0.1 and systematic bias at most 0.005. These are requirements on the complete mixed estimate, not on one raw reading. Allocate the bias across drift and energy conversion, state misassignment and the fixed-element approximation, for instance 0.002, 0.002 and 0.001. For $N=50$ determinations per setting, $m=(a_{\min}-1/3)/2-0.005$ gives a sum of one-sided error bounds $2\exp[-Nm^2/(2\cdot0.1^2)]<0.01$. This is conditional on the calibration bounds and independent noise. The direct nonpassive target is a mathematical comparison. A physical negative circuit element is unnecessary for testing a passive lower bound. No measurements or hardware realization are claimed.

## Replay

Use [the pinned environment](README.md#replay) at the repository root.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/network.py
python3 -B OpticalStates/network_plot.py
~~~

[Source](network.py) and [plot](network_plot.py) are deterministic. No seed or sampling of experimental trials.

1. The [summary](network-data.csv) and [full census](network-graphs.csv) include all connected, undirected, simple labeled graphs on two through five vertices including ground 0. The edge mask indexes lexicographically ordered vertex pairs with bit 0 for the first pair. There are 771 graphs. In 250, deleting any single vertex leaves a connected remainder. The integer checks use the separately compensated mismatch if the diagonal costs differ. The matched subset is recorded separately.
2. Independently enumerate sets of edges forming trees and two-component forests. Work with integer weights for their numerators. Compare the forest matrix with direct inversion and the energy difference on every signed pattern with coordinates −2 through 2 outside the intended marks. The largest energy discrepancy in this census is below $10^{-13}$. The reported minimum over the box is an upper bound on the true gap. The forest estimate is a lower bound. The theorem gives the zero-versus-positive conclusion without a finite-box assumption.
3. [Held-out weighted networks](network-weighted.csv) include chains, rings, meshes and a star centered on ground through seven vertices. All satisfy the equivalence of the deletion, pair and forest criteria. The weighted energy discrepancies stay below $10^{-9}$. A chain can fail through an intermediate terminal even though all edges are positive. A star **centered on ground** permits independent simultaneous marks.
4. In contrast, the [neutral center](network-star.csv) is eliminated with its incremental charge fixed at zero. Direct inversion of the enlarged network, Schur reduction and direct charge accounting agree within $10^{-9}$ on arrays through 32 terminals. The [broken control](network-control.csv) solves the inverse problem with rational arithmetic and exhibits a negative edge weight for the proposed extra tie.
