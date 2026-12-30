# 43V · Can one harmonic filling and a flow replace the separate minima?

30 December 2026 UTC · [Source deea9b1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/deea9b11d17e8142c99a7b7768d7e34fff20997d) · [Plan](../RESEARCH_PLAN.md)

## Screen

Use the two-input setting of [43R](oneport-proof.md) with the **unit common character**. This is a restriction during relaxation, even if an exact minimizer of [43U](turnclass-proof.md) would acquire it at the end. Ask whether the total harmonic cost averaged over uniform inputs and mixers equals an affine function of the minimum Dirichlet energy extending the vector on the entire input sphere into its ball. Test whether the negative projected gradient selects a linear isometry from arbitrary initial data.

* [Struwe, Eqs. (1.3)–(1.5)](https://arxiv.org/pdf/2202.02083#page=2), [APDE 17](https://doi.org/10.2140/apde.2024.17.1397), uses a harmonic filling with target-projected normal derivative flow for circle data. [Koch and Melcher, Theorem 2](https://arxiv.org/pdf/2504.06933#page=5), preprint, treat half-harmonic map flow for rough Euclidean data in a specified solution class. [Millot and Pegon](https://arxiv.org/abs/1901.05790), manuscript, study minimizing maps to spheres. These are related differential equations. Do not assume global smooth convergence for our domain from their results.
* [Raulot and Savo, §1](https://arxiv.org/pdf/1202.3605#page=2), manuscript, discuss Dirichlet-to-Neumann spectra on balls. The scalar spectrum follows by homogeneous extension. [43S](twomix-protocol.md) covers the spin polynomial and unitary-group facts for the present averaging. The remaining check is the exact spectral weight of **this phase apparatus**, its response under a projected flow and the meaning of the auxiliary coordinates. Screened public manuscripts and indexed citations. No priority inference.

## Frozen checks

1. Compute both forms in each representation and challenge the identity without the phase condition. Check the sign of dissipation, stationary responses, linear stability at the minimum and any explicit basin or obstruction to universal selection. Distinguish a global theorem from an invariant family. Identify where external driving, normalization and a clock enter.
2. Compare pointwise flow on the input sphere from the normal derivative of a harmonic extension with an independently computed stationary example and a mixed trajectory. Try the degree-three traceless component of $g\otimes g\otimes\bar g$ and a degree-one response in orthogonal output slots. Refine step and input sampling separately. Compare with a second time integrator and a reversed sign. Target $10^{-7}$ for a resolved trajectory at time two. Hold out a different initial fraction and remove pointwise normalization. Check the full cost in the phase basis without using the filling to drive it.
3. Primary test on a programmable response surface uses equal squared contributions at time zero, normalized flow duration two and the exterior shift probability averaged over inputs and bases. Compare the dissipative law with an unchanged device after independent time calibration. One comparison with .01 size and miss at absolute total bias .1 of contrast. Record which system is changing and what this fails to explain about a single event.

## Queries

~~~text
1 site:arxiv.org half harmonic map heat flow Dirichlet to Neumann free boundary Plateau flow Struwe existence maps spheres boundary
2 site:arxiv.org half harmonic maps flow higher dimensions nonlocal harmonic heat flow projection sphere Dirichlet Neumann blow up stability
3 site:arxiv.org free boundary harmonic balls harmonic extension sphere eigenmaps Dirichlet to Neumann homogeneous spherical harmonic maps stability spectral index
4 site:arxiv.org fractional harmonic maps stable spheres nonlocal 1/2 stability higher dimensions identity stationary minimizing
5 site:arxiv.org half harmonic maps critical heat flow equator map conformal fractional laplacian on sphere spectral instability saddle stability
6 site:arxiv.org Steklov eigenmaps spherical harmonics homogeneous polynomial maps minimal sphere maps higher degree free boundary harmonic cone
7 site:arxiv.org mean absolute velocity torus orbit SU(2) Casimir spherical harmonics Dirichlet to Neumann operator sum generator absolute value averaging
8 site:arxiv.org Radon transform SU(2) average fractional energy of great circles sphere fractional Sobolev Crofton formula Gagliardo seminorm Hopf circle
9 site:arxiv.org fractional sobolev conformal Laplacian sphere S3 eigenvalues Dirichlet-to-Neumann unit ball Yang Chang harmonic trace
10 site:arxiv.org energy minimizing equivariant maps harmonic unit sphere Hopf torus degree heat flow stable conformal maps equivariant
11 stability harmonic maps S3 to sphere Dirichlet-to-Neumann functional sphere-valued boundary equatorial maps equivariant spectral inequalities
12 site:arxiv.org sphere Kohn Laplacian conformal fractional CR operator eigenvalues complex sphere bidegrees Dirichlet to Neumann
13 site:arxiv.org stable harmonic eigenmaps sphere Xin instability higher spherical harmonics identity equivariant variations
14 site:arxiv.org free boundary harmonic maps high dimensional domains 1/2 harmonic maps stability inequality singular cones sphere valued
15 site:arxiv.org harmonic solutions map ball free boundary sphere harmonic homogeneous polynomial degree normal derivative Steklov
16 site:arxiv.org S3 SU(2) spin coherent harmonic maps irreducible equivariant monomial Veronese degree Hopf circle spin weights minimal embeddings
17 site:arxiv.org gradient flow half-harmonic maps S^1 Plateau flow long time convergence stationary compact manifolds Struwe Wettstein Wright
18 site:arxiv.org stability estimate fractional harmonic map heat flow half harmonic maps stationary estimates quantitative identity degree
~~~
