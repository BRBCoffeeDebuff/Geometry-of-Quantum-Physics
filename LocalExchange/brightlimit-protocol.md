# 89S · Can a high squared-intensity reading bound the waveform error almost one for one?

2 January 2027 UTC · [Source ef9984a3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ef9984a3aa0faba47b40c0359368e3b5a0f9aa5a) · [Plan](../RESEARCH_PLAN.md)

## Prior screen and reduced claim

[89R](intensityfit.md) and its [originality screen](intensityfit-protocol.md) supply the finite global estimate and interval prior. An important additional precedent surfaced in the spectral-gap search. [Maldague, J. Geom. Anal. 29, 1259–1301, DOI](https://doi.org/10.1007/s12220-018-0038-y), [Theorem 1.1 (1.7–1.8), §§6.2–6.3](https://arxiv.org/pdf/1802.01748#page=3), already proves a deficit bound controlling squared distance from affine phase on a continuous interval, indeed on Euclidean balls in a more general theorem. Use dimension one, unit support length, modulus one and exponent four. That method also studies a quadratic operator and its gap. The spectrum here is a finite consecutive list of equally spaced lines. The target is an explicit coefficient and threshold uniform in that number, including large individual errors. No priority claim on the stability principle or the method.

[Shir, Roslund, Whitley and Rabitz, public FOCAL manuscript, Fig. 8 and Appendix Eqs. (36–38)](https://arxiv.org/pdf/1112.4454#page=27) derive the spectral-phase Hessian of integrated second-harmonic generation and compare a measured spectrum to theory. Using this observable near its optimum and removing phase freedoms are established ideas. A Hessian alone does not bound the full error at finite deviation. Compare also [Christ, A sharpened Hausdorff-Young inequality, public version](https://arxiv.org/abs/1406.1210) for a different extremizing family, and [Eisner and Tao, Theorem 1.2](https://arxiv.org/pdf/1012.3509#page=7) for interval near-extremality. Followed prior references and searched subsequent work in Fourier optimization, pulse control, additive quadruples and conditional expectations. Access limited to indexed public material.

## Registered experiment and proof checks

Use $e=1-J/J_*$ and the best affine squared error $F$ from 89R, and exactly its assumptions. Try to prove **$F\le1.1 e$ whenever $e\le0.0022$**, uniformly in band size with no componentwise smallness. Approach by centering at the best phase line, bounding a quadratic form on the complement of the affine directions, controlling the remainder, then using the global inequality to rule out a distant solution. Test if the same slope holds for all deficits. A failure of that extension is useful.

Compare explicit time sums against a finite convolution, the exact expansion and a separately resolved maximum of the intensity. Check the quadratic gap via projected matrices and finite differences on small examples. Tolerances $10^{-9}$ for normalized identities, $10^{-6}$ for central differences with step $10^{-4}$, analytic grid allowance on global fitting. Include chirps, an offset, one reversed phase, random perturbations, discrete counterexamples and unseen 4,097 and 8,193 tones for a rare outlier. Use seed 89019. Remove the phase or lag stationarity condition to challenge the proof.

Reanalyse the same proposed 16-tone comparison and lower confidence limit as 89R, no extra primary test or independent evidence. Give achievable mathematical precision conditional on its bias and noise budget and compare the required number of periods with the old guarantee. Report any threshold effect and preserve failures.

## Search log

~~~text
site:arxiv.org linearized near extremizers spectral gap additive quadruples interval operator Gowers U2 stability Hessian L4 norm phase Fourier affine
site:arxiv.org spectral gap "additive quadruples" matrix phases Freiman relations stability interval Cauchy regression discrete Pexider equations
site:arxiv.org "Hessian" "Dirichlet kernel" Fourier phases transform limited second harmonic generation maximum pulse integrated Hessian optimal phases stability
site:arxiv.org discrete Fourier majorant problem "second variation" complex phases extremizers stability arithmetic progression spectral gap polynomial L4
site:arxiv.org Hessian nonlinear second harmonic generation pulse Fourier phase control landscape optimal quadratic forms transform limits analytic SHG
site:arxiv.org quantitative sharp stability convolution bound phase functions support interval U2 affine uniform near extremizers Young functional equations
site:arxiv.org "additive energy" spectral gap Freiman functions averaged interval stability approximate character parallelogram functional equation
site:arxiv.org "Gowers" "stability" near-extremizers norm phase polynomials quantitative inequality sharpened Christ intervals compact Euclidean
site:arxiv.org "spectral gap" "U^2" phases uniformity norm stability near-extremizer interval
"second harmonic generation" "Hessian" pulse shaping landscape control spectral phase second order Fourier transform limited phase response quadratic laser
"sharp" stability majorant Fourier phase additive quadruples interval norm Gowers U2 spectral gap affine approximations quadratic form
site:arxiv.org quantitative stability "affine" Jensen functional equation mean square pair sums random variables spectral gap covariance conditional expectation uniform interval
site:arxiv.org Efron Stein Kac collision operator energy exchange process uniformly distributed pairs sum spectral gap intervals simple exclusion
site:arxiv.org U statistics conditional expectation uniform sum independent variance stability near linear functions maximal correlation entropy jump
optical control "Hessian" "second harmonic generation" phase landscapes pulse shaping SHG total yield eigenfunctions transform limited pulse
"second harmonic generation" "Hessian" Rabitz control landscape phase-only pulses integrated second harmonic optimal phase masks eigenvectors
"second harmonic generation" "Hessian" pulse shaping integrated phase variance deviation pulse bandwidth Fourier phase yield second harmonic dispersion multiphoton integrated yield
site:arxiv.org "Christ" sharpened inequality Gowers norm near extremizers phase stability L^p affine Fourier transform paraboloid spectral gap Young
site:arxiv.org "A sharpened" "Hausdorff-Young" phase function support interval stability second variation spectrum
site:arxiv.org "Gowers" "sharp" phase extremizers stability near-extremizers Euclidean Neuman
site:arxiv.org "Gowers" "stability" near-extremizers Euclidean Gaussian norm complex functions Charalambides Christ intervals
site:arxiv.org "near-extremizers" phase "affine" functions Fourier stability Christ constrained modulus Hausdorff Young maximizers essentially fixed phase near affine interval even exponent
site:arxiv.org extremizers “near” Riesz Sobolev constrained maximizer Fourier transform modulus stability linear phase function convex Maldague
site:arxiv.org Maldague Fourier inequality stability extremizer functions support interval bounded phase Fourier norm Hausdorff Young q even
"Evolutionary Hessian Learning" pulse shaping Rabitz DOI SHG phase second harmonic generation Hessian eigenvalues experimental
"Maldague" "A constrained optimization problem for the Fourier transform" quantitative analysis  journal publication DOI
"Maldague" "Quantitative analysis" Fourier stability discrete phases affine ellipsoids quantitative extremizers citing generalized intervals
"Evolutionary Hessian learning" "SHG" Rabitz Hessian integrated pulse second harmonic optimization Fourier eigenvalues cosine landscape laser control
"phase" "fourier transform" Maldague linear quantitative analysis extremizers extension bounded intervals 2025 2026 optimization phase majorant
"evolutionary Hessian learning" paper authors Hessian laser control DOI Princeton
"Maldague" "Quantitative analysis" Math Res Lett  "constrained optimization" analysis PDE DOI springer
"SHG" “Hessian” D-MORPH Fourier laser phase control linear phase Rabitz second harmonic generation landscape orthogonal directions theoretical optical pulses
"evolutionary Hessian learning" Shir Roslund Whitley 2014 Adaptive learning FOCAL published journal
site:arxiv.org "Maldague" "quantitative analysis" Fourier stability constrained phase Christ near-extremizers 2026
"Fourier transform" "quantitative" majorized discrete phase stability spectral gap discrete Hessian bounded coefficients interference phase Maldague interval 2026
site:arxiv.org Hessian "SHG" phase estimation boundary stability near transform limited pulse Hessian second harmonic generation Shir Rabitz linear spectral phase
~~~
