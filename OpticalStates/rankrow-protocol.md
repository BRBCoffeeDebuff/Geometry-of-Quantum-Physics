# 41Y · Can the scan test its own rank assumption?

29 December 2026 UTC · [Source 9c55b5e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9c55b5ee406edf0dea9398e101ed3aa6ea0f92bd) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

For the [41X protocol](widths-proof.md), one candidate has rank at most $r$. A second positive source can have any rank. Can the rows exclude it? Compare normalized and unnormalized operation. In the second case total brightness is unknown but absolute storage is recorded, so multiplying two signals separately is not free.

* [Baldwin, Deutsch and Kalev, Definition 2 and following inertia criterion](https://arxiv.org/pdf/1605.02109#page=3) distinguish strict completeness from identifiability within a rank class, citing [Carmeli et al., J. Phys. A 47, 075302](https://doi.org/10.1088/1751-8113/47/7/075302). Use the exact all-input version without a failure set. In particular a kernel direction with few negative eigenvalues can defeat a claim against all competitors. [Kalev, Kosut and Deutsch, Theorem 1](https://arxiv.org/pdf/1502.00536#page=3) uses positivity for a different compressed sensing guarantee.
* [Analytic diagonal recovery](polescan-protocol.md), [two lines in the pure problem and the Casorati determinant](widths-protocol.md) supply the earlier mathematical ingredients. A single scan row admits analytic continuation to correlations between two decay rates whose average is that row. The question is whether the resulting Gram matrices witness the rank against an unrestricted source and what happens at one row fewer.
* Searched strict completeness, certification of purity, coherence rank, positive extensions and measurement Gram matrices via open versions, published records and indexed excerpts. No claim of novelty or exhaustive citation coverage. These conditions differ from identifying an arbitrary state from a full image and from measuring purity using joint copies.

## Fixed tests

1. Try $2r+1$ equally spaced decays, interpolating Gram entries. Seek a lower bound at $2r$ both without a known trace and with normalized states. At rank one compare pairs $.2,.4$ and $.2,.8$ with a centered polynomial times a narrow, bounded spectral envelope. Preserve unsuccessful cases. Distinguish a single bad design from a lower bound for every design.
2. For the Gram check use the first $r+1$ orthonormal shapes on $[1,3]$ given by centered Legendre polynomials. Compare ranks one through four with one extra independent mode. Base decay .2, spacing .2 between rows, pitch 1.5 with other pitches diagnostic. Check continued entries against independently integrated complex overlaps. Refine step or quadrature and verify both positive and indefinite controls. Matrix error tolerance $10^{-8}$, eigenvalue rank threshold $10^{-10}$ relative to maximum. Include finite-error failures and a direct physical way to measure a Gram witness.
3. Use $r=1$ for the primary finite test. For rate pair .2 and .6, project a two-arm filter response onto a normalized combination orthogonal to the known constant spectrum on $[1,3]$. Challenge with an equal mixture of that pulse and the first orthogonal linear shape. Keep the same pitch 1.5. Include the splitter penalty. Systematic probability allowance .001, one-sided .01 risk. Retain all launches. Secondary cases and seed 4133 are diagnostic. Ordinary quantum and wave propagation predict the same stored fractions.

## Queries

~~~text
1 rank r strictly complete tomography distinguish all states low rank positivity Gram determinant minimum settings quantum measurement rank certificate
2 finite rank positive analytic kernel diagonal continuation strip horizontal lines positive operator sampling Hankel rank flat extension moments
3 analytic wavelet scalogram determines purity rank mixed state two lines Cauchy transforms rank certificate Schur complement tomography
4 quantum optics temporal spectral single photon purity witness two linewidths frequency scan correlation rank tomography lower bounds
5 positive kernels Gram matrices flat extension finite rank Toeplitz Hankel measure positive moment matrix rank r tomography spectral moments
6 strictly complete measurement low rank optical state reconstruction rank bounded verification full rank competitor Carmeli Heinosaari positive operator support theorem
7 quantum state rank measurement verification lower rank Carmeli Heinosaari Schultz Toigo theorem 2014 state determination task inertia criterion
8 nonclassical light optical coherence mode rank determinant positivity correlation purity matrix two point measurement Wolf modes rank Gram inequality
9 Hardy analytic vector functions modulus lines strip inner functions Schur complement rank-1 rigidity analytic kernel mixed state Cauchy transform
10 quantum state tomography strictly complete rank certification minimal purity adaptive rank efficient measurements Gram low rank positive operator kernel states premise
~~~
