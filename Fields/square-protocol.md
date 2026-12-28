# 26S · Can one square test every mixture?

28 December 2026 UTC · [Source 130f98f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/130f98fd200ee797fddea763165b1f1b2e5caf8e) · [Previous mixture assumption](chords-proof.md#what-is-guaranteed)

**Small claim to screen.** Take a single square inscribed in the pure two-path sphere at a fixed height above its equator. Rotate it as a rigid object. A private fair coin selects an endpoint of one diagonal. Can equality of output laws for the two diagonals, at every rotation, replace all equal-midpoint comparisons in 26R? Which height gives the best sensitivity to the least visible non-affine variation? Use uniformly random rotations, squared probability discrepancies for a fixed event, and area-weighted mean square variation around the best affine fit. Also ask separately about **pointwise** output errors for a measurable response.

## Prior results and limits of the search

* [Caves, Fuchs, Manne and Renes, Found. Phys. 34 (2004)](https://doi.org/10.1023/B%3AFOOP.0000019581.00318.a5), [§IV A, Eqs. 4.9–4.11 and §IV B, Eqs. 4.13–4.17](https://arxiv.org/pdf/quant-ph/0306179#page=7) are the closest match. Their harmonic test on all rotations of a fixed collection of effects is the method to use. They already show the sufficiency of a trine and the survival of degrees 2 and 5 for the tetrahedron. In particular, **give them credit for the fifth-degree blind spot**. For odd harmonics the minus signs for the second diagonal can be absorbed into antipodes. At square height squared one third the resulting four points form a regular tetrahedron. Their frame condition normalizes measurement probabilities, assumes continuity in this restricted part and sums with positive weights. Ours compares two preparations for one fixed receiver. A signed rotation test alone is an application of their technique.
* Their ref. 14 credits Peres §7–2 on real orthogonal triples. [Busch, PRL 91, 120403 (2003), conditions P1–P3 for all effects](https://arxiv.org/pdf/quant-ph/9909073) and the later [Wright and Weigert, J. Phys. A 52, 055301 (2019), Theorem 3 and discussion pp. 11–12](https://arxiv.org/pdf/1808.08091) concern much richer classes of effects and their mixtures. An effect representation gives the prediction for free. Our observable is the discrepancy under a restricted set of input rotations.
* [Szegő, Orthogonal Polynomials, 4th ed., Theorem 7.3.3, Eq. 7.3.8, p. 165](https://people.math.osu.edu/nevai.1/AT/SZEGO/szego%3Dszego1975%3Dops%3DOCR.pdf#page=174) provides a uniform Bernstein bound on Legendre polynomials. [Gallier, Notes on Spherical Harmonics, Theorem 1.27](https://www.cis.upenn.edu/~cis6100/sharmonics.pdf#page=51) gives the Funk–Hecke formula for integrable kernels. A single circle has zero area, so justify its operator separately by rotational averaging. Standard harmonic identities carry no priority claim.
* [Mazurek et al., Nature Communications 7, 11780 (2016), construction of secondary preparations](https://pmc.ncbi.nlm.nih.gov/articles/PMC4909951/) address approximate operational equivalences through processing of measured preparations for noncontextuality tests. We use raw event probabilities and make no inference about hidden state distributions. [Quantum ensembles and the statistical operator, Theorem 2.2](https://arxiv.org/pdf/2212.13027) assumes the Born trace identity to characterize the reduced state. [Causal Rigidity, preprint 2602.09056, Theorem 1](https://arxiv.org/pdf/2602.09056#page=9) assumes steering, affinity and a continuous monotone overlap rule. We do not rely on its proof or the assertion in step 1. The goal here includes phase-sensitive responses and does not assume steering.
* Checked prior and later citations, restricted Gleason results, spherical averages, harmonic designs, chord functional equations, operational equivalence and steering. Some sources were visible as search excerpts only, including the book scans. The journal page for Mazurek et al. did not open directly. No source checked gave the exact maximin calibration problem or a uniform error guarantee for this signed square test. This is a search limit, no claim of priority.

## Freeze before computation

1. Keep all 26R readout conventions and require Borel measurability of each event probability on the sphere. No axial symmetry. In conventional quantum mechanics any event effect gives a constant plus a linear function of the input vector. An ordinary classical device using that response also passes. Compare exact and imperfect squares. Seek a global lower bound on the mean square signal per unit non-affine variance, then an upper bound valid for every height. A floating scan is exploratory. A sharp optimum needs analytic or exact interval certification including all degrees. If inaccessible, give a certified serviceable height and bounds on the optimum.
2. Test the great circle, the collapsed square and height squared one third. Try to hide an explicit nonlinear correction **with correct definite labels**. Also break a finite or an average test by changing one input. A claimed pointwise result must survive that control. For uniform discrepancy try iterated rotational averages. Separate the cost of continuity, measurability, full rotation coverage, independent coins and calibration.
3. Use exact arithmetic for the decisive finite-degree claims. Check independently by evaluating actual probabilities at rotated points. Use normalized Haar rotations via independent random quaternions, seed 261900. Refine from 4,096 to 65,536 orientations, compare with analytic moments and deterministic quadrature. Include degrees 2, 3, 5 and held-out 7, 11, 17. Require finite-degree quadrature agreement within $10^{-10}$ and report Monte Carlo error separately. Sampled rotations are numerical integration points.
4. Plan a one-event contrast test on a specified orientation exposing the fifth-degree control, and a second orientation or height where it vanishes. Choose any settings by geometry before generating counts. Give power or conservative precision at 99% simultaneous coverage and 0.002 absolute bias per rate. Keep misses, no selection over orientations with the same data. State how independent alignment or source error can defeat the comparison. Do not infer continuous uniform certification from a finite experiment.

## Search log

Queries on 28 December 2026 UTC. Combined web and scholarly searches. The wording of this log records the search strings verbatim.

~~~text
m2004  "fixed chord" "sphere" "affine" functions chord sum equal midpoint functional equation on sphere
m2005  "chords" sphere equal midpoints sum "affine" functions spherical harmonics Jensen restricted equations rigid
m2006  "frame functions" qubit trine single POVM spherical harmonics Caves Gleason rotations
m2007  "Born rule" "fixed" entanglement steering equal preparations nonmaximally entangled Gleason qubit no signalling bias
m2008  spherical harmonic stability approximate Gleason qubit fixed angle frame functions trine stability Legendre polynomials
m2009  "probabilities" "trine" "Gleason" POVM qubit frame function follow up Caves 2004 nonnegative bounded
m2010  fixed figure zeros spherical harmonic Pompeiu problem sphere characterization measures congruent copies functions
m2011  spherical generalised mean operator eigenvalues Legendre polynomial Funk Hecke convolution iterates uniform convergence Bernstein bound
m2012  noncontextuality finite preparation set qubit midpoint chord sphere equal mixtures probabilities deriving Born rule
m2013  "parallelograms" "sphere" functional equations rectangle sum affine functions restricted spherical harmonics
m2014  "frame functions" regular polygons qubit approximate "Gleason" stability spherical harmonics trines 2026
m2015  fixed separation "Bloch sphere" pure states no signaling preparation mixtures quadratic probability postulate
m2016  Legendre polynomial pointwise bound Bernstein (sin theta)^(1/2) theorem Legendre inequality constant Szego 7.3.2
m2017  spherical averaging operator at fixed angles multipliers Legendre polynomial spherical means translation eigenfunction spherical harmonics approximation sphere iterates
m2018  "approximate Gleason" stability frame functions uniform bounds sphere frame representations
m2019  "Bloch sphere" "trine" Gleason Caves extension proof spherical harmonics frame functions qubits group coherent states finite set 2025
m2020  qubit "Born" probability "non-maximally" entangled states no signalling derivation HJW steering no-signaling
m2021  "chord" density matrices "Born rule" equidistant qubit preparation noncontextuality Born derivation mixed states
m2022  "fixed angle" orthogonally additive functions sphere conditional Jensen equation restricted domain chord additive
m2023  "Pompeiu" "sphere" finite sets spherical harmonics rotation integral fixed vertices functions on sphere
m2024  Funk-Hecke theorem spherical harmonics addition theorem S2 probability measure Legendre spherical averaging zonal functions pdf
m2025  Caves et al "frame function" arxiv 0306179 general Gleason theorem qubits progress finite projective designs stability
m2026  spherical harmonics "quantum probability" "trines" Gleason theorem qubit approximate solutions probability rule
m2027  "tetrahedral" "Gleason" "l=5" Caves spherical harmonics stability qubit POVM fixed simplex
m2028  "qubit" "frame functions" "tetrahedron" Gleason-type probability rule equal norm generalised measurements regular polygons citing Caves
m2029  "spherical harmonics" rotation four vectors signed measure weighted spherical design 4 points harmonic index 5 tetrahedron
m2030  "fixed" POVM "Gleason" informationally complete "qubit" "trine" Caves Manne Renes generalized measurements Gleason-type proof variants
m2031  optimization minimum eigenvalue Legendre spherical harmonics "frame functions" qubit probability rule fixed measurements Gleason stability
m2032  spherical averaging finite set rotations "spectral gap" Legendre polynomials sum distances spherical designs Fourier uniform pointwise
m2033  "equal mixture" "Bloch sphere" preparation contextuality square tilted qubit robustness preparation noncontextuality probabilities Spekkens Pusey
m2034  approximate "Gleason" bound finite measurement spherical harmonics POVM stability Born rule robust
m2035  "tetrahedron" "harmonic index" 5 design "spherical" Legendre Y5
m2036  "frame" "trine" "Caves" 0306179 extensions spherical harmonics probability POVM Gleason 2025
m2037  "fixed" "four" qubit "rigidity" affine Born Rule equal ensembles qubit no signaling
m2038  "tetrahedron" "5" "harmonic index" spherical design proof Bannai
m2039  "Born rule" "Gleason" "rotations" 2602.09056 causality rigidity no signalling qubit POVM
~~~
