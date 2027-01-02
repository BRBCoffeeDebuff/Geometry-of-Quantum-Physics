# 53S · How pure can a wave appear without a timing reference?

30 December 2026 UTC · [Source 76bc7dc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/76bc7dcc75e0e85aa0618b483d48045a5028fb85) · [Plan](../RESEARCH_PLAN.md)

## Question

Use the [53P clock window](gateclock-proof.md) with arbitrary energy blocks, discard the driver, and compare two outgoing identical independent single excitations without a shared timed gate. Use a calibrated balanced exchange test admitting **all** path and frequency modes. Given just the frequency weights (sum both paths) of the nine-tone target, find sharp upper bounds on purity for allowed clock widths 1 through 9. Seek exact certificates. If a relaxation is loose, report what remains. Compare a pair prepared on the same drive with fresh independent pairs. Treat photon input and the usual exchange probabilities as assumptions.

## Screen

* [Iyoda et al. p. 15](https://arxiv.org/pdf/1112.1485#page=15), [published](https://doi.org/10.7566/JPSJ.82.014301) give the coincidence formula $(1-P)/2$ in terms of purity. [Cassemiro et al. §2](https://arxiv.org/pdf/1007.2599#page=3), [published](https://doi.org/10.1088/1367-2630/12/11/113052), compare spectral purity and interference. Independent matching and single photons matter.
* [Vaccaro, Croke and Barnett, Eqs. 16–21](https://arxiv.org/pdf/1804.05154#page=6), [published](https://doi.org/10.1088/1751-8121/aac112), and [earlier comment](https://arxiv.org/abs/1603.00003), on correlations from repeated reservoir use. [53P](gateclock-protocol.md) and [53R](commonclock-protocol.md) address independent and shared references. A collective phase can already correlate the emissions.
* A partition into groups of frequencies gives an attainable sum of squares. Compare [cluster deletion on interval graphs, introduction and citations](https://arxiv.org/pdf/1904.09470#page=1), [strong triadic closure on proper interval graphs, Fig. 3 and following section](https://arxiv.org/pdf/1609.09433#page=9), [ISAAC 2017 version](https://doi.org/10.4230/LIPIcs.ISAAC.2017.53) and [later comparison](https://arxiv.org/abs/1803.00807). For overlaps of unit vectors, the sum of squared projections onto two orthogonal vectors is at most one. This gives a fractional version of a forbidden induced two-edge path. The graph problems do not by themselves bound arbitrary Gram overlaps. Public sources and search coverage are partial. No priority inference.

## Checks

Seek both a dual bound with exact arithmetic and a physical ensemble realizing it. Try a linear relaxation of the squared pair overlaps. Check generality separately on different weights including uniform, a heavy middle and a missing tone. Require $10^{-10}$ agreement with direct two-input interference amplitudes, including incoherent and perfectly coherent limits. Include a repeated-drive control and a conventional classical independent phase control. Specify an uncertainty allowance for spectrum, correlation and instrument calibration and one prospective rejection rule.

## Queries

~~~text
1 maximum purity positive semidefinite matrix with fixed diagonal sparse graph banded clique partition Gram representation chordal graph trace square
2 site:arxiv.org maximize Tr(X^2) positive semidefinite matrix diagonal graph orthogonal representation minimum entropy rank chordal orthogonal packing fractional clique partition graph purity Lovasz theta
3 site:arxiv.org graph entropy minimum Renyi entropy coloring perfect graphs interval clique partition weighted fractional coloring quadratic
4 site:arxiv.org Hong Ou Mandel purity identical mixed photon sources independent inputs spectral reduced state visibility swap operator correlated sources phase memory
5 site:arxiv.org correlated photons high indistinguishability mixed purity uncorrelated sources common noise spectral wandering Hong Ou Mandel timescale emissions visibility
6 site:arxiv.org catalytic coherence Aberg repeated discarded systems coherence correlations overlap collective phase reference quantum reservoir sequential uses time
7 site:arxiv.org shift asymmetry reference clock minimal width interval resources test purity spectrum single photon frequency coherence purity visibility Hong Ou Mandel energy time 2026
8 site:arxiv.org maximal frame potential prescribed norms graph orthogonality constraints maximization Lovasz theta orthonormal representations sum squares inner products graph coloring weighted clique
9 site:arxiv.org orthogonal rank graph entropy von Neumann entropy minimize orthogonal representation density operator graph coloring contextuality perfect graph maximum eigenvalue theta
10 site:arxiv.org optimal quantum encodings Renyi entropy chromatic entropy graph nondistinguishability orthogonal representations perfect graphs quantum single shot coloring
11 site:arxiv.org optimal coherence resource theory purity banded k coherent state fixed diagonal maximum purity quantum chromatic entropy orthogonality graph
12 site:arxiv.org maximum sum of squares clique partition interval scheduling convex cost interval graphs max edge clique partition MEC
13 site:arxiv.org delayed single photon indistinguishability visibility temporally correlated noise environment memory Hong Ou Mandel consecutive photons
14 site:arxiv.org quantum control coherence repeated use coherent reservoir correlated outputs joint state classical random collective dephasing Åberg Vaccaro Croke
15 site:arxiv.org 'purity' 'Hong-Ou-Mandel' indistinguishability correlated inputs photon purity tr rho^2 two copies single photon visibility swap measurement mixed states
16 site:arxiv.org graph entropy quantum orthonormal representation minimum von Neumann entropy clique coloring complementary graph entropy graph convex corners perfect graphs probabilistic refinements maximum purity projectors
17 site:arxiv.org indifference graph clique partition sum of squares proper interval graph clustering graph max edges kept cluster deletion algorithms
18 site:arxiv.org strong triadic closure proper interval graphs weighted cluster deletion Gallai graph equivalence edge vertex weights closed neighborhood
19 site:arxiv.org Lovasz theta strong triadic closure unit interval graphs cluster deletion integral half linear programming edge packing vertex cover
~~~
