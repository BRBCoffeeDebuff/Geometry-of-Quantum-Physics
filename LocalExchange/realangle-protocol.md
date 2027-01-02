# 71I · How much of the long-distance overlap can a real measurement attain?

1 January 2027 UTC · [Source 909fce47](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/909fce4772b38dd102d10e3db0cf73d98d9f736b) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior work

For equal reflected cones, seek the leading coefficient of the largest real Maxwell subspace overlap as $q\to0$ in [71H](betweenballs.md). Check whether imposing reality before applying a modular quarter power reduces the coefficient of $q^2$ from one to $3/8$. This concerns normalized covariance, not an optimum for discrete labels or complex postselection.

* [Buchholz, D'Antoni and Longo, §3.1, (3.1)–(3.2)](https://arxiv.org/pdf/math-ph/0603083#page=10), [CMP](https://doi.org/10.1007/s00220-006-0127-9), include the unitary that maps the inner interval to the outer one. [Longo et al., Corollary 4.3](https://arxiv.org/pdf/1806.04967#page=20), [published](https://doi.org/10.1007/s00023-019-00820-4), give the lowest energy two.
* [Fröb and Much, Local Quantum Metrology, Proposition 5.2 and (5.15)](https://arxiv.org/pdf/2611.17948#page=29), preprint as indexed, use the inverse hyperbolic cosine of a boost generator in the sense of **reciprocal** cosh for a local Fisher-information loss. The quantity here is an angle across two separated balls. See also [Longo on Weyl modular structure](https://doi.org/10.1007/s00220-022-04344-7), published, abstract and index access. [Mück and Yang, §3.2](https://arxiv.org/pdf/2205.12815#page=17), [Nucl. Phys. B](https://doi.org/10.1016/j.nuclphysb.2022.115948), discuss the SU(1,1) orthogonal polynomials used below.
* [Dyda, Theorem 1](https://arxiv.org/pdf/1103.3387#page=1) on powers of the ball suggests a direct smearing control for a separate subsequent check. Searches cover real projections, free vacuum correlations, modular metrology, smeared fields and representation kernels. Index and accessible paper limits apply. No priority claim.

## Design

Use the quarter-power image of a real subspace and compute the bottom-energy weight by a boost integral. Try to bound the finite separation remainder with the next same-parity level. Compare $h=2$ with held-out weights 1, 3 and 4. Independently integrate both the boost autocorrelation and the Meixner–Pollaczek density, compare to the closed expression to $10^{-9}$. Check a finite truncation of the boost generator at even and odd cutoffs and retain any slow or incorrect convergence. Test the leading bound against at least two energy cutoffs using **integrals** for compressed matrix entries. Trace separately a dropped-reality control.

Same measurement design and .003 additional bias as [71H](betweenballs-trials.csv). Tabulate the sufficient budgets at equal separations 2.5, 2.8, 3, 3.3, 4 and 6 radii. One test, no new data analysis or random sampling. Any bound on a local binned readout must still account for centering and the operator norm.

## Search log

~~~text
"modular operator" correlation angle real standard subspace "cosh" norm quarter Longo polariser Hilbert entropy
site:arxiv.org "polariser" "standard subspace" Longo cosine hyperbolic polarizer modular cosh standard subspace
site:arxiv.org "standard subspace" "cosh" modular ∆ 1/4 polariser real projection Tomita real orthogonal projection
"lowest weight" "Moebius" boost matrix coefficient cosh discrete series möbius SL2 R lowest vector
site:arxiv.org SU(1,1) "lowest weight" sech coherent states boost matrix coefficient cosh positive discrete series generator
"meixner pollaczek" lowest weight SU(1,1) hyperbolic generator weight gamma hyperbolic sech correlation
site:arxiv.org "sech" "Krylov" sl(2) conformal vacuum two point function hyperbolic cosine raising coefficients generator discrete series
"maximal correlation" CFT distant balls primary operators shadows optimized bound "3/8" Maxwell mutual information long range
"free electromagnetic" "3/8" "two spheres" electric fields maximum correlation vacuum ball radius smearing function square root
"vacuum correlations" "maximal" two spherical regions smeared free Maxwell field spacelike bell inequalities optimal profiles
"angle" "modular" halfspace scalar fields two balls Hilbert space normalized correlations singular values entanglement vacuum 2026
"fractional Laplacian" square root ball constant Dyda explicit power functions optimal energy ball s=1/2 Maxwell transverse magnetic smearing
site:arxiv.org two regions "smeared" spherical vacuum free scalar field entanglement maximum correlations functions profiles ball
site:arxiv.org "optimal" electromagnetic field "smearing" entanglement spacelike vacuum distant measurements ball spherical smearing profiles
site:arxiv.org "relative entropy" electromagnetic field coherent states ball modular operator relative entropy real Hilbert space norm projection
"cosh" "polariser" Modulus Lexell standard subspace second quantization Longo Weyl algebra correlation P projections
site:arxiv.org wave packet field smearing "(1-r" profile spatial region massless scalar Riquelme Agullo Martin Martinez equal time vacuum entanglement
site:arxiv.org CFT "symmetric logarithmic derivative" quantum Fisher information ball far separated conformal modular flow primary operators hyperbolic kernel
"Fisher information" distant balls conformal fields primary operator "cosh" quantum relative entropy sandwiched modular correlation
site:arxiv.org "maximal correlation" "vacuum" QFT distant operators spheres two balls local canonical correlations mutual information optimization 2026
"Modular structure of the Weyl algebra" "polariser" arxiv Longo local projections
site:arxiv.org "Local Quantum Metrology" Precision limits observers QFT CFT long distance kernel norm
site:arxiv.org "maximal correlation" conformal field theory local observers Bures distance distant quantum geometry correlation coefficient
site:arxiv.org "Meixner–Pollaczek" Krylov SU(1,1) conformal matrix elements autocorrelation sech alpha t lowest weights Parker
~~~
