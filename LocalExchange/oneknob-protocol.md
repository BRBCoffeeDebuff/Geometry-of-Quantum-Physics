# 79J · Can independent tilt and threshold noise reproduce the entire angular law with one increasing response?

1 January 2027 UTC · [Source 98d36ec1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/98d36ec153cc48dce4d7cd3529c32ee0ed9b0c57) · [Plan](../RESEARCH_PLAN.md)

## Claim, sources and originality limits

In [79I](justtheshares.md) a pre-choice flag selects one of two complete strategies. Remove the flag. Let each incoming wave have unit Stokes length but random direction about the nominal north axis, with mean forward component strictly between $2/3$ and 1. The receiver sees only the arriving imbalance $t$ and draws an independent threshold from the **same** symmetric continuous distribution on every launch. Ask for $(1+z)/2$ at every setting of height $z$. Monotonicity here means nondecreasing. Check separately what strict increase would imply.

* [Leifer, Example 4.6 and Appendix B](https://arxiv.org/pdf/1409.1570#page=19), [Quanta 2014](https://doi.org/10.12743/quanta.v3i1.22), treats the Kochen–Specker tilted source with a fixed zero threshold. The independent uniform threshold for a fixed input and the clipped variant are old hidden-measurement constructions, see [Aerts et al., epsilon discussion p. 6](https://arxiv.org/pdf/quant-ph/0404068#page=6), 2004 preprint, and [79E's search](hiddenplans-protocol.md). [Aaronson et al., Theorem 1](https://arxiv.org/pdf/1303.2834#page=11), [PRA 2013](https://doi.org/10.1103/PhysRevA.88.032111), excludes a strong symmetry class in dimension at least three. This is one qubit. The 79E mixture correlates the cut and the axis through the type of instruction. The [cubic of 79I](justtheshares.md) is nonmonotone.
* The ingredients of the calculation are established. See NIST DLMF [14.18.1](https://dlmf.nist.gov/14.18.E1) for the addition formula, [18.5.7](https://dlmf.nist.gov/18.5.E7) for the terminating Jacobi series, [Table 18.3.1](https://dlmf.nist.gov/18.3.T1) for orthogonality, and [5.12.1](https://dlmf.nist.gov/5.12.E1) for beta integration. The extra step is to assign the unwanted harmonics to two independent positive laws with compatible supports. A ring alone faces a separate obstruction. See [Deng, Thm. 1.1](https://arxiv.org/pdf/2609.22330#page=1) and [Thm. 1.2 of the subsequent treatment](https://arxiv.org/pdf/2611.09312#page=1), 2026 preprints on Legendre common zeros. The proposed positive construction does not depend on those recent proofs.
* Screened related model names, angular convolutions, orthogonal polynomial transforms, symmetry restrictions, citations and subsequent work. I did not locate an exact independent pair giving this intermediate example. Search and full-text coverage are incomplete. No claim of priority or exhaustive classification.

## Predeclared design

Test the following construction before optimizing anything. Convert the odd Legendre source coefficients and the derivative coefficients of the response to two terminating polynomials in the squared transverse radius and squared threshold. Try beta multiplication to make both Jacobi parameters $1/4$. Give one side the midpoint of the interval and the other the symmetric weight restricted to its lower half. Try both assignments. Undo the measure weights, check positivity, support, calibration, label reversal in law, and every harmonic. Check whether the response is strictly increasing inside the active band and whether source and detector share any fresh information.

Classical waves supply two actual shares. One pure photon has a binary projective probability with the same angular dependence. No simultaneous undisturbed single-photon share is assumed. The receiver supplies the entire unit to one pad by assumption. Track $A$, the one-dimensional response, the motion cost and the rates. Hold the design fixed while changing one law at a time, using the same midpoint twice, omitting a change of measure, or changing the source alone. Preserve any failed controls. Distinguish matching counts from a receiver test.

Before running, require the harmonic product through degree 41 to be zero in exact arithmetic or below $10^{-10}$ for all unwanted odd orders. Compare independent draws with a separate direct angular integral at a sequence of resolutions, including the poles and held-out heights near saturation. Target .001 error for the finest spatial integration, .006 for individual rates, polarization and mean motion with at least 180,000 draws per case, seed 79010. Include at least one broken control with a deviation greater than .006. State what calibration would distinguish intermediate models.

## Search log

~~~text
qubit hidden variable model rotation symmetric preparations monotone response hemisphere Kochen Specker unique maximally psi-epistemic Legendre convolution spherical caps
"Kochen-Specker model" uniqueness qubit covariant measurement response rotationally symmetric ontic states hemispheres Legendre functions continuous probability monotone
qubit convex decomposition ontological models symmetric qubits rank one projectors Born rule hemispheres single threshold distribution Malus law
site:arxiv.org ontological model qubit pure states rotation covariant random measurement tilted hidden direction uniform cap detector projections 2026
site:arxiv.org local hidden variable single polarization measurement classical sphere threshold monotonic detector response Legendre coefficients Kochen Specker qubit detector models
monotone zonal function spherical convolution support complementary disjoint Legendre coefficients spherical caps linear response sign function
site:arxiv.org factorization uniform measure sphere radial convolution zeros spherical harmonics Legendre compact interval spherical cap probability measures
site:arxiv.org factorization uniform distribution convolution positive compact measures indecomposable entire functions cosine arcsine distribution zeros decomposition
site:arxiv.org spherical cap transformation Legendre polynomials simultaneous vanishing at fixed radius two radii theorem freak theorem spherical means support
site:arxiv.org Legendre polynomials common roots odd irreducible conjecture fixed value zeros finite degrees nonzero point
site:arxiv.org monotone spherical convolution rigidity Legendre coefficients zero product probability measures positive polarization rotatory symmetric single projection
site:arxiv.org single qubit spin classical Malus law response rotational symmetry threshold polar axis optical detector detection probability hidden measurement 2025 2026
site:arxiv.org Legendre functions Mehler Dirichlet cosine transform Jacobi distribution beta kernel spherical factorization caps gamma multiplication Gegenbauer zeros
site:arxiv.org Gauss second summation theorem Jacobi polynomials hypergeometric value one half complementary zeros integral beta distribution even odd duplication
site:arxiv.org Jacobi polynomials odd even indices vanishing orthogonality halves Sonine formula beta measures distribution Bessel transform positive parameters
site:arxiv.org spherical designs odd moments annihilate even moments beta distributions Jacobi polynomials harmonic indices quadrature positive interval
site:arxiv.org Legendre polynomial harmonic support spherical caps convolution hemisphere Malus flat distribution hidden variable model positive coefficients Bell quantum probability
site:arxiv.org Gegenbauer convolution product formulas beta integrals quadratic transform inverse Abel angular Jacobi product distribution compact support 2026
site:arxiv.org factorization hypergeometric transform gamma distribution random variable spherical distribution spherical function vanishing complementary zeros
site:arxiv.org integral one half hypergeometric Whipple Watson Jacobi polynomial Gauss second summation Euler transformation orthogonal restriction mixed moments
"qubit" "Jacobi polynomials" "Kochen-Specker" sphere hidden variable model threshold classical probability monotone Born rule
"qubit" "Kochen-Specker" "spherical caps" ontological model covariant response thresholds beta distributions hidden measurement EPR continuous symmetry
"Legendre polynomials" "hidden variables" rotationally symmetric model qubit reproducing quantum probabilities detection response monotone scalar
"measurement" "Kochen-Specker model" rotational covariance ontological qubit hemisphere maximally nontrivial Bell spherical caps non deterministic monotone response
"qubit" Kochen-Specker "beta distribution" random threshold hemisphere Malus optical quantum probability Bloch sphere
"Bloch sphere" "spherical harmonics" ontological models ontic states invariance preparation qubit distributions probability response classical simulation
"ontological model" "spherically symmetric" qubit distribution Montina preparation detection spherical harmonics noncontextual pure states sinusoidal
"Gauss" "Gegenbauer" "beta" product Abel transform complementary zeros Jacobi spherical convolution quantum measurement probability
site:dlmf.nist.gov Jacobi polynomials symmetry orthogonality relation Legendre Gegenbauer Gauss 2F1 18.5.7
site:dlmf.nist.gov Legendre polynomial addition theorem 14.18.1 spherical harmonics orthogonality gamma
site:dlmf.nist.gov Euler integral representation 2F1 beta integral 15.6.1 orthogonality Jacobi polynomials roots
site:arxiv.org hidden variable models projective qubit sphere overlap symmetric Montina generalized classical simulation Bell theorem harmonic analysis qubit POVM protocols 2026
~~~
