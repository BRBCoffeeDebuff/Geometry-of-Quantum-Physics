# 70R · How accurately can a few transverse measurements cover the sky?

31 December 2026 UTC · [Source 4739ae37](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4739ae37edfdfe1cff6353196e6f6a8094c05ede) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Use [70Q](fourrays.md). For the trace of its positive transverse matrix quartic, find the best constant bounding its peak by an angularly weighted average. Compare four tetrahedral lines, six lines through opposite icosahedron vertices, and the full sky. Test optimality against rotations of an extremal profile, and carry the result through the temporal estimate of [70O](onequarter.md). Distinguish an optimal angular inequality from an optimal counting experiment.

## Screen

* [Dai, Gorbachev and Tikhonov, Proposition 5.2](https://arxiv.org/pdf/1708.09837#page=17), arXiv version, gives the exact Nikolskii ratio for general nonnegative spherical polynomials. Here the candidate is a trace of a **transverse** matrix polynomial, even and homogeneous. [Gustafsson and Capek, Eq. (29)](https://arxiv.org/pdf/1812.07058#page=7), [IEEE TAP](https://doi.org/10.1109/TAP.2019.2916760), review Harrington's modal directivity. Antenna mode bounds give close analogues for sums of intensities. Do not assume a square decomposition into transverse polynomial vectors for every admissible matrix.
* Spherical designs, the icosahedron rule, the rank count for degree-four quadrature and tight frames are established. Compare [Delsarte, Goethals and Seidel](https://doi.org/10.1007/BF03187604), [recent tight-design discussion, introduction](https://arxiv.org/pdf/2612.17520#page=1), preprint, and [70P](threedirections-protocol.md). Looked through earlier and subsequent designs, antenna bounds, scalar sharp inequalities, matrix positivity and optical probes, using available papers and abstracts. No priority claim.

## Before calculation

Use the 70Q field construction with c one, v half and slow weight $P(k)/|k|^2$. On the unit sphere let P have meridional eigenvalue x and azimuthal eigenvalue $(5x-1)^2/16$ for x the square of the cosine to the preferred axis. Verify that the polynomial, locality and spectral conditions actually hold. Compare the null fast wave with this rotated control using uniform random choices among six icosahedral lines and two orthogonal polarizations. At unit radius and time $\pi/2$ reject the null at 2,610 or more bright outcomes in 6,000 independent launches keeping all misses. Calibrate angular weight, front, polarization, phase and timing independently. Gain .8, absolute rate bias .005. Require each exact risk below .001 for this single comparison.

Check the analytical inequalities with angular grids, positive tensor families, direct polynomial and eigenvalue calculations, a tilted control, ordinary tetrahedral and degenerate choices. Refine angular and statistical sizes separately. Seed 70018, algebra and refined smooth quadrature $10^{-9}$, sampling five standard errors. Keep all other comparisons diagnostic.

## Search log

~~~text
site:arxiv.org sharp Nikolskii inequality nonnegative spherical polynomials quartic L1 Linfty positive peak reproducing kernel extremal
site:arxiv.org upper bound maximum nonnegative polynomial on sphere average ternary quartics SOS spherical design isotropic
site:arxiv.org "transverse" tangential positive tensor spherical polynomials evaluation bound pointwise Nikolskii inequality Maxwell radiation directivity Harrington
site:arxiv.org "directivity" bounds vector spherical harmonics finite spherical modes antenna 1 and 2 transverse radiation patterns superdirectivity
site:arxiv.org icosahedron spherical 5 design six lines projective 2 designs tight quadrature spherical harmonics
site:arxiv.org tetrahedron sampling fourth moment spherical design polarization tensors tetrahedral symmetry fourth order tensor positive quadrature
site:arxiv.org "positive" spherical polynomial on sphere sharp inequality non-negative directivity maximum mean bound quartic antenna patterns 2026
site:arxiv.org spherical harmonics "maximum directivity" Harrington dipole quadrupole same parity available TE TM antenna elementary directivity N(N+2)
"spherical" "directivity" antenna maximum even parity transverse quadrupole model half Harrington electric dipole magnetic quadrupole
site:arxiv.org "vector spherical harmonics" "tight frames" spherical design "tangential" quadrature
"ternary quartic" positive matrix "cross product" sum of squares syzygies Veronese orthogonal rank one nine elasticity
site:arxiv.org "nonnegative" "ternary quartic" "matrix" biquadratic form constraints positive transverse tensor tangent quartic polarization
site:arxiv.org tetrahedron icosahedron minimal number real projective 2 design fourth moment proof simplex sphere formula
"Nikolskii constants for polynomials on the unit sphere" journal Dai Gorbachev Tikhonov DOI
"icosahedron" "spherical 5-design" projective six lines theorem invariant Delsarte Goethals Seidel weighted
"maximal directivity" "electric dipole" "magnetic quadrupole" same parity limit 4 dipoles antenna spherical modes
Delsarte Goethals Seidel spherical codes and designs 1977 doi geometry dedicata Theorem Fisher bound
"10.1016/0097-3165(77)90076-8"
"maximum gain effective area and directivity" capek gustafsson publication
~~~
