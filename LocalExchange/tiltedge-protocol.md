# 79K · Must one distribution pile up near a sharp edge?

1 January 2027 UTC · [Source 0cee0c83](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0cee0c83537f231992624b8824420888a3b59375) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Assume the independent scalar threshold model of [79J](oneknob.md), unit Stokes length, symmetric continuous threshold law and pure nominal angular response at every setting. The source need not have uniform azimuth for a necessary test. Average the experiment over rotations about the preparation axis. First consider supports separated by a gap, then meeting at an interior value $h$. Assume absolutely continuous laws with smooth profiles away from their meeting edges. At the lower source edge and upper threshold edge allow one-sided positive power densities with exponents $a-1,b-1>-1$ times smooth positive functions. Seek necessary conditions. Explicitly test whether bounded ordinary densities can ever be exact in this class.

* [79J](oneknob-protocol.md) supplies the harmonic factorization from standard addition and orthogonality formulas. The two constructed examples have endpoint powers. [DLMF 18.15.12–13](https://dlmf.nist.gov/18.15.E12) gives the uniform interior Legendre expansion with phase. The endpoint Fourier integral in [DLMF 2.3.20](https://dlmf.nist.gov/2.3.E20) supplies the power and phase shifts after a smooth cutoff. These asymptotic tools are classical.
* Compare [pointwise Jacobi approximation, Thm. 2.2 and §2](https://arxiv.org/pdf/2302.05824#page=9), 2023 preprint version, and [single-radius cap discrepancy, Thm. 5](https://arxiv.org/pdf/2308.00694#page=4), 2023 preprint version. The latter needs control of the size of particular Gegenbauer values at a cap radius. Here the exact product of two independent averages is zero at every unwanted degree. Neither an asymptotic expansion alone nor a result on common roots of polynomials supplies that constraint.
* Searches include support theorems, positive zonal functions, spherical caps, spectral products, subsequent work and hidden-variable terminology. No matching joint restriction found in the accessible material. This does not establish priority.

## Before testing

Compare the small-angle probability with the quantum law $\sin^2(\theta/2)$. Combine its order with the phases of both high-degree coefficients to test a common edge of $1/\sqrt2$ and the two possible pairs of exponents suggested by 79J. Check that the regularity assumptions apply to the two examples. Retain any exceptional classes. Try matching the small-angle term with bounded independent densities, and perturb an edge. Perfect agreement is different from approximate agreement. Compare the actual observable with an ordinary projection and retain all launches.

Use direct near-pole integrations at several resolutions with a separately evaluated asymptotic constant. Require relative error below .005 at a sufficiently small angle, and selected analytic moments or high-degree phases accurate to .03 after normalization at order at least 300. Test smooth, singular and altered cutoffs. Include independent sampling at seed 79011, at least 200,000 draws at each of several resolved angles with .005 absolute tolerance. No experimental claim of distinguishing a mathematical divergence at finite resolution.

## Search log

~~~text
site:arxiv.org Legendre expansion coefficients interior algebraic singularity precise oscillatory asymptotics Gegenbauer Jacobi truncated power pointwise Hilb error Xiang Wang
site:arxiv.org sharp pointwise error estimates Legendre coefficients one sided singularity interior truncated powers Jacobi expansions oscillations asymptotic formula coefficient
site:arxiv.org spherical cap discrepancy two radii spherical harmonics common zeros Gegenbauer finite union caps freak theorem asymptotic zonal coefficients cap
site:arxiv.org compactly supported positive definite radial functions spheres oscillating spectral coefficients Schoenberg endpoint necessity Wendland asymptotics
site:arxiv.org convolution of spherical zonal measures sum bandlimited Titchmarsh theorem Paley Wiener Jacobi support zero harmonics spherical caps tilings
site:arxiv.org polynomial spherical convolution disjoint Legendre spectrum saturation spherical cap complementary Abel integral nonnegative endpoint law
"spherical" "convolution" "Legendre" "disjoint" support bounded degree Jacobi product convolution theorem zonal distributions orthogonality
site:arxiv.org functions with complementary spectra quadrature Legendre coefficients angular correlation hidden variable models symmetric Malus threshold probability
site:arxiv.org qubit hidden variable smooth distribution hemisphere probability response isotropic model endpoint vanishing continuity Kochen Specker gamma singular threshold
site:arxiv.org rate saturation probability small angle qubit response spherical threshold ontic state polarization edge singularity convolution Born model
site:dlmf.nist.gov 18.15 Jacobi polynomials Darboux Legendre asymptotic expansion DLMF 14.15
site:dlmf.nist.gov 2.3 Fourier integral asymptotics algebraic endpoint 2.3.23 Watson lemma complex exponential
~~~
