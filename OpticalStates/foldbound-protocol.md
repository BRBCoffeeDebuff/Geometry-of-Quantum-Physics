# 43L · How trustworthy is a nearly minimal time boundary?

30 December 2026 UTC · [Source c9fc6d0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c9fc6d009b586b7de9752fdb71731fd659e32924) · [Plan](../RESEARCH_PLAN.md)

## Claim and closest results

For the [43K](foldcopies-proof.md) ring let the excess in the two-quadrature cost over degree be small and positive. Seek a degree-independent bound on the difference of **restricted blank probabilities and excitation counts** at known template sensitivity. The physical phase need not be close to a particular exact minimum. Try unitary comparison in the polarized one-particle space rather than fitting roots. Seek a counterexample when sensitivity is not fixed.

* [Non-degeneracy and quantitative stability of half-harmonic maps, Theorems 1.3–1.5, especially Eq. (1.9)](https://arxiv.org/pdf/2107.08521#page=4) in the public manuscript gives degree-one stability and the failure of a direct uniform linear energy-gap estimate at degree two. [Our previous literature screen](almost-protocol.md) discusses its role in a one-charge problem. The failure for approximating a map by a Blaschke product does not decide the weaker record comparison.
* [Simon, Theorem 1 and preceding discussion](https://arxiv.org/pdf/1703.05437#page=2) and [Böttcher, Simon and Spitkovsky, pp. 4–5](https://arxiv.org/pdf/1705.08937#page=5) in their public manuscripts treat unitary equivalence of projections, referring to Halmos and Kato. [43K](foldcopies-protocol.md) covers the exact Wold decomposition. Check the finite index and any leftover unitary sector when repairing a small off-diagonal block.
* [Bhattacharyya et al., Eq. (1.3) and reference 3](https://arxiv.org/pdf/2312.08706#page=2) discuss established Schatten perturbation estimates for Lipschitz functions of unitaries. Use a direct Hilbert–Schmidt estimate in the chord metric and distinguish it from operator norm. [40Z](quiet-protocol.md) gives Slater and discrimination sources. Searches included subsequent composition, pair-of-projection and operator perturbation work. Open texts or indexed versions, no complete citation search or priority claim.

## Frozen checks

1. Try to prove an error of order the square root of the excess at fixed Lipschitz sensitivity, including matrix-valued gates. Treat vacuum phase conventions, a possible nonzero index, repeated products and deterioration for narrow pulses. Keep unrestricted physical energy outside the promise. Test sharpness of the exponent separately from its prefactor.
2. Use the family $\phi(t)=d t+(c/m)\sin(2dmt)$ with $d=2$ and $|c|<1/2$. Compare a single spin-axis cosine template of harmonic $m$ and peak $2/\sqrt{dm}$ to copies. Vary $c$ at fixed $m=1$. Then vary $m$ at fixed $c=.35$, holding template action fixed. Hold out $d=3$ and negative $c$. Check the blank directly by occupied levels and independently by variance. Refine numerical depth and Fourier grid separately. Test a noncommuting two-axis product. Require resolved differences below $10^{-8}$. Include a failed sensitivity-free prediction. Check the unitary repair on a finite toy example if helpful.
3. Give a calibration precision for a one-percentage-point tolerance and a single primary fixed-budget violation test against the exact-copy prediction for $d=2,m=8,c=.35$. Use an absolute bias allowance of 10% of the contrast, size and miss .01. Identify which information must be measured independently.

## Queries

~~~text
1 site:arxiv.org stability half harmonic maps degree 2 circle Blaschke products failure quantitative estimate negative frequencies
2 site:arxiv.org almost invariant subspace isometry perturbation unilateral shift Hilbert Schmidt triangular unitary restricted Grassmannian pair of projections index Wold
3 site:arxiv.org trace ideals two projections canonical direct rotation Hilbert Schmidt difference equivalence Halmos index pair projections Avron Seiler Simon
4 site:arxiv.org Lipschitz functions unitary operators Hilbert Schmidt inequality Birman Solomyak double operator integrals Schatten p=2
5 site:arxiv.org fermionic full counting statistics bounds perturbation Slater determinant distribution Hilbert Schmidt difference principal angles vacuum survival
6 site:arxiv.org Hankel operator singular values composition circle homeomorphism Blaschke products near inner degree stability Hardy Peller
7 stability composing Toeplitz symbols nonanalytic near Blaschke variable rotation singular values Hankel operator equality multiple shifts
8 site:arxiv.org closest unitary direct rotation subspaces Sz Nagy Kato Fan Hoffman Schatten minimal Hilbert Schmidt polar factor
9 site:arxiv.org 'Hilbert--Schmidt' 'Lipschitz' functions normal operators double operator integral inequality unitary perturbation Peller Schatten S2
10 site:arxiv.org singular values Hilbert-Schmidt Hoffman Wielandt Mirsky inequality compact operators infinite-dimensional matrices trace class approximation
11 site:arxiv.org quasi free fermions states overlap fidelity angles Shale-Stinespring Hilbert Schmidt bound projectors
~~~
