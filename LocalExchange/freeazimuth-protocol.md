# 75J · Can interference alone exclude every shortest route, even when each launch chooses its own meridian?

1 January 2027 UTC · [Source e6e18c53](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e6e18c53fa8d3af8a2daf8d075280bb19da07ce7) · [Plan](../RESEARCH_PLAN.md)

## Check the equivalences first

Replace the common real arc in [75I](onecrest.md) by all shortest pure qubit rays between two specified orthogonal endpoints. The azimuth may vary freely across launches and correlate with speed. Retain only the two mean transverse components at each stop. Look for an exact ensemble test, an example passing every fixed transverse projection, and a comparison with total variation. Compare with the different dark-direction question in [68M](meridians.md).

* [Cafaro and Alsing](https://arxiv.org/pdf/2210.09142), [Class. Quantum Grav.](https://doi.org/10.1088/1361-6382/acce1a), analyze optimal-speed qubit geodesics. The meridian property is elementary spherical geometry. We minimize ray length without a time or energy constraint.
* [Chandrasekaran et al., §2.1 Eq. (2)](https://arxiv.org/pdf/1012.0621#page=5), [Found. Comput. Math.](https://doi.org/10.1007/s10208-012-9135-7), give the gauge of a convex hull of atoms. [Ciosmak, Thm. 2](https://arxiv.org/pdf/2108.07201), [Calc. Var.](https://doi.org/10.1007/s00526-021-02095-2), gives the vector-measure transport dual. We specifically check a finite set with all distinct indices at distance one. The geometry of those costs has no implication for physical velocities.
* [Jung's theorem](https://mathworld.wolfram.com/JungsTheorem.html) bounds the enclosing radius of a set of given diameter. The [Fermat triangle problem](https://doi.org/10.1155/2008/283846) is classical. The scalar interval decomposition and its earlier combinatorial sources appear in the [75I screen](onecrest-protocol.md).
* Public preprints, selected full texts, abstracts and references. Screen included vector signals, multichannel pulses, discrete transport, phase reading, optimal control and later literature. No claim of new convex geometry. Test the implications for randomly timed geodesics.

## Register before testing

Use independent launches stopped once, with the common choice of endpoints and the launch law independent of the stop and orientation of the analyzer. Compare two transverse mean vectors of length .65 with azimuths $-\pi/6$ and $+\pi/6$. Test the signed means along analyzer directions $-\pi/3$ and $+\pi/3$ respectively. Seek a sharp upper bound on their sum for shortest histories. Check if scalar projections, total variation, basis offsets, random meridians and changing the meridian during a launch give the same constraints. Compare a direct wave construction, analytic extremizers and independent direction-grid linear programming with a certified discretization error. Check irregular cases through at least six stops. Analytic examples to $10^{-8}$ before discretization. Use 8,192 independent launches per analyzer, .003 absolute probability bias per setting including losses, one-sided error .001 and 20,000 synthetic experiments with seed 75010. Keep all trials, count a miss as zero successes. Only the designated pair of settings is confirmatory.

## Search log

~~~text
quantum speed limit geodesic between orthogonal qubit states random meridians mixed state ensemble shortest paths Bloch sphere compatibility at two times
convex hull of interval vectors with vector amplitudes group lasso atomic norm total variation vector-valued signals intervals
vector valued optimal transport Kantorovich Rubinstein Lipschitz maps complete discrete metric flow finite points Euclidean coefficients Ciosmak
vector measures optimal transport discrete metric Jung theorem constant Wasserstein diameter L1 total variation ratio Lipschitz free space finite set
"Jung" vector measures Wasserstein vector valued transport diameter optimal constant total variation equilateral
quantum state trajectories ensemble of shortest paths two measurements complex amplitudes interferometer transverse Bloch mean geodesic ensemble constraints optical phases
"atomic norm" pulses interval dictionary vector valued segmentation convex hull multivariate pulse recovery time series
vector transport geometry three points Fermat median minimum l2 vector flow triangle edge dual velocity vector network
Jung theorem smallest enclosing disk equilateral triangle 1/sqrt 3 planar theorem arxiv
Fermat point three distances triangle minimum sum theorem triangle at 120 degree geometric median Euclidean arxiv
atomic norm Chandrasekaran convex geometry inverse problems atomic sets dual support function arxiv
optimal transport vector measures Ciosmak network triangle vector measures alternative proof duality 2026
"Jung constant" "transport" vector measures finite metric space Euclidean duality norm
"interval" vector signals multivariate norm weighted graph Beckmann finite vector total variation atomic norm Ciosmak geodesics
~~~
