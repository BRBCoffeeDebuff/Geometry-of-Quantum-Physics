# 27W · What would exclude an earlier arrival?

28 December 2026 UTC · [Starting revision 203ce69](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/203ce69ef0a13eb4ec60fc7164cf4c58b804937f) · [Temporal boundary question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) · [Delay networks](lag-proof.md) · [Bandwidth](range.md)

## Claim to challenge

A calibrated boundary measurement agrees with one pure delay in every output channel, including its first frequency derivatives. Can a causal lossless interferometer nevertheless send power out earlier? Determine the least allowed duration of its impulse response. Compare with a measurement of values alone and of higher derivatives. Count discrete frequency points, delays, reference phases and accessible ports.

## Before calculation

* **Closest theorem.** [Vladimir Bolotnikov, Proc. AMS, online 2007, Theorem 1.3, (1.1)–(1.2)](https://doi.org/10.1090/S0002-9939-07-09126-5), [open text](https://arxiv.org/pdf/math/0605121#page=1). For a scalar Schur function agreeing with a degree-$d$ Blaschke product up to little-oh order $m_i$ at distinct boundary points, uniqueness holds exactly when $\sum_i\lfloor(m_i+1)/2\rfloor>d$. For $L\ge2$ matching through derivative $L-1$, apply with $m_i=L-1$ to the projection on the desired output and to the reversed conjugate polynomial. This already accounts for the obstruction at **both** ends of the delay budget. The nonunique side allows general Schur functions. We require a bounded degree and a lossless vector response with matching derivatives in the other channels too. Compare the Burns–Krantz case in Theorem 1.1 and the author's [2009 extension, Theorems 1.2 and 2.1](https://files.ele-math.com/articles/oam-03-18.pdf), [preprint](https://arxiv.org/abs/0812.4570).
* [Koeppel et al., incoherent optical frequency domain reflectometry, p. 93, maximum range equation](https://d-nb.info/1160970319/34#page=3) describe the limitation imposed by frequency spacing. A repeated phase for times one inverse spacing apart is familiar. Our test requires the entire complex output vector and slopes and uses a transmission geometry. An ideal derivative adds information beyond a discrete sweep.
* [Jinguji and Yasui, JLT 26, 853 (2008), abstract](https://opg.optica.org/jlt/abstract.cfm?uri=jlt-26-7-853) give optical FIR lattice synthesis. [Alpay, Jorgensen and Lewkowicz, preprint, Theorem 3.1](https://arxiv.org/pdf/1410.0280#page=10) covers rational lossless realizations. [Berntson and Sunderhauf, open version, Theorems 1 and 2](https://arxiv.org/pdf/2406.04246) discuss the polynomial complement and the underlying Fejér–Riesz factorization. Count synthesis, spectral factors and norm preservation as known. Compare also [Strang and Iserles lineage, discussion of stencils, p. 10](https://arxiv.org/pdf/1309.5356#page=10). Stable scalar approximations to translation have related moment conditions. Here the entire column must agree to a specified order at a set of frequencies.
* Searched general and scholarly indexes, including adjacent filter design, wavelets, interpolation, ranging, derivative sampling, shift approximation, inverse scattering and quantum signal processing. Followed the Blaschke result back to the single-point case and forward to generalized Schur functions. The search did not settle priority for the two-sided **finite duration** criterion or its approximate version. Abstracts and indexed excerpts were available for some optical papers, open copies for the main mathematical results. No claim of priority, complete citation coverage or new physical law.

## Freeze the comparison

Use an ideal one-way network with $K$ equally spaced tones over one periodic response, $z=\exp(i\omega\tau)$, a known common flight removed, at least two outputs, taps $0,\ldots,D$ and unit column norm at every frequency. Match the complex column of $ez^d$ and its first $L-1$ derivatives, where $e$ is a fixed unit vector. Seek a sharp test for a different column. Try to break both inequalities $\min(d,D-d)\ge K\lfloor L/2\rfloor$ and $\max(d,D-d)\ge KL$. Test noise with RMS field and slope errors on the short side of the threshold. No change of apparatus during the scan. Exclude feedback, unobserved inputs, spectral loss and fractional delays from the theorem. Challenge these exclusions in the interpretation.

* Standard waves propagate by linear convolution. Standard quantum optics propagates coherent displacements by the same matrix, with vacuum in unused inputs and independent Poisson detections in coherent outputs. A rule inferring one path from these boundary samples fails if the full record agrees there but separated pulses occur in the time domain. This leaves conditional path selection using further variables open.
* Work first with $K=4,d=4,L=2$, slot 10 ps, and maximum delay 11 or 12 slots. Check losslessness at all lags, moments, independent propagation through delay sections and a short impulse. Use rational checks on the explicit example. Omit the last pulse and restore the total pulse energy as a broken control. Hold out $K=1,3,7$, both orientations, orders $L=1,\ldots,6$, a quarter and a half step between tones. Check the general construction against direct polynomial evaluation, tolerance $10^{-8}$ for normalized moments, coefficient lags and propagation. Report any failures. A numerical grid never proves uniqueness.
* Stress a deterministic stability bound using perturbed shorter guides. Scale slopes after removing the reference delay by $1/K$. Require the bound for every case, absolute slack $10^{-10}$. Consider RMS errors $10^{-3}$ in both quantities. Small enough precursor pulses may defeat any exact support test.
* One primary prospective instrument contrast at the half step, signed single-arm flags after recombination with a known reference. Keep all flags, misses and coincidences. Total mean two incident photons per gate split equally between arms, visibility 0.95, efficiency 0.8, dark probability 0.001 per detector per gate. Bound the mean calibration error by 0.01 per group independently. Predeclare a one-sided Hoeffding comparison of two independent groups at size 0.01 and target power 0.95. The quarter step and comb lines are diagnostics. No fitted quantities, random trial claims or choice of the best test after seeing results.

## Search record

Exact query strings, 28 December 2026 UTC. The identifiers are local to the research log.

~~~text
m3538  phase sensitive optical frequency domain reflectometry discrete frequency samples delay ambiguity earliest arrival multipath transfer function unambiguous range comb stepping holography
m3539  lossless multipath passive interferometer finite delay complex transfer FIR paraunitary interpolation exact phase samples pure delay aliasing earliest path group delay spectral comb unambiguous timing holography
m3540  lossless causal frequency response paraunitary polynomial vector pure delay complex samples interpolation nodes unit circle boundary analytic Schur boundary zeros derivative rigidity finite impulse response phase
m3541  passive lossless FIR vector polynomial matches monomial finite samples sharp uniqueness boundary interpolation complex frequency delay response group delay zero derivatives
m3542  "paraunitary" "interpolation" vector polynomial prescribed frequencies unit circle zeros identity channel allpass FIR number samples phase delay filterbank
m3543  "vector-valued" Schur class polynomials boundary interpolation unit circle derivatives finite support allpass delay lossless matrix Nevanlinna Pick
m3544  boundary rigidity finite Blaschke products sum of multiplicities boundary uniqueness Schur map disk monomial Burns Krantz derivative order multiple nodes
m3545  Schur functions boundary contact multiple points Blaschke product degree high order uniqueness Bolotnikov interpolation unit circle monomial
m3546  temporal holography first arrival information finite band detection minimum group delay versus front quantum optical frequencies interferometry earliest time negative delay retarded response
m3547  "frequency comb" measurement group delay "unambiguous range" channel sounding time alias periodic frequency samples earliest arrival multipath optical coherent stepped frequency lidar
m3548  "time of flight" "phase" "multipath" harmonic frequencies sparse frequency measurements resolvability earliest arrival finite rate innovation direct delayed impulse transfer
m3549  optical synthesis paraunitary FIR arbitrary response mesh lossless interferometer ring resonators delay network two port polynomial unit circle discrete frequency optical filters Potapov
m3550  "paraunitary" "frequency sampling" filter banks reconstruction FIR phase measured DFT interpolation alias periodic group delay lossless impulse identification
m3551  "frequency samples" "lossless" identification bounded real transfer pure delay impulse response sampling finite group delay passive length interpolation phase recovery filter bank
m3552  "MIMO" "delay" aliasing spectral transfer function Fourier sample response earliest path super resolution undersampled channel frequency domain channel estimation FIR estimation model order multipath
m3553  unitary interpolating wavelet filters matrix polynomials FIR phase at roots of unity group delay derivatives maximally flat Daubechies
m3554  rigidity inner functions "boundary" prescribed first derivative values finite Blaschke product theorem degree unit disk second derivative boundary Hermite interpolation 2026
m3555  "maximally flat" FIR paraunitary delay moments polynomial interpolating signal group delay zeros fractional delay filter pure shift halfband
m3556  quantum signal processing complementary polynomial synthesis complex polynomials Laurent SU(2) unitary derivatives interpolation delay optical group delay paraunitary
m3557  "lossless" delay filter interpolation phases group delay derivative arbitrary passive interferometers FIR extraction transfer phase unambiguous range clock phase calibration no aliasing
m3558  "boundary rigidity" Blaschke products order of contact derivative multi points floor degree Bolotnikov Schur zero derivatives
m3559  "Schur" "rigidity" Taylor coefficients matching boundary expansions finite Blaschke products floor multiplicities several points boundary interpolation derivatives
m3560  "boundary interpolation" "Schur polynomials" prescribed boundary derivatives finite Blaschke product rigidity polynomial degree unit circle
m3561  "paraunitary" boundary interpolation vector polynomial maximally flat delay frequency constraints wavelet approximation order zeros monomial finite support
m3562  maximally flat FIR lowpass filter given integer group delay polynomial constrained magnitude at most one order of flatness frequency fractional delay asymmetric support Bernstein bounds
m3563  "maximally flat" "group delay" FIR filters polynomial degree magnitude constraints flat phase maximally flat low frequency minimum delay flatness asymmetric halfband
m3564  "maximally flat" "paraunitary" fractional delay function magnitude filter banks prescribed delay order approximation FIR exactly unitary match phase
m3565  "maximally flat" "wavelet" "group delay" "vanishing moments" FIR lowpass integer moment conditions Daubechies Coiflets minimal length degree Remez
m3566  approximate fractional delay lossless polynomial filters Fejer Riesz matching exact delay derivative moments unity over roots of unity spectral pairs
m3567  "vector polynomials" "unit sphere" interpolation at roots of unity degree constraints inner polynomials derivatives FIR paraunitary signals approximation pure delay Reed Solomons
m3568  "power complementary" zero derivatives maximally flat group delay "low delay" FIR filter bank lowpass coefficient maximally flat vanishing moments finite impulse response
m3569  "maximally flat" causal binomial filter order delay Strang Fix filterbank FIR complementary lossless two-channel optical lattice group delay
m3570  "lossless" "FIR" "maximally flat" bounded real transfer polynomial powers roots filter bank order paraunitary high order group delay zero flatness minimal length
m3571  "inner polynomial" interpolation derivatives real roots boundary equivariant disk finite Blaschke sharp degree unit circle polynomial approximation
m3572  "phase slope" frequency domain reflectometry time delay ambiguity uniform sampling swept frequency unambiguous range multi-path phase derivatives passive causal transfer network
m3573  unitary lossless scattering polynomial inverse frequency sampling optical filter channel interpolation Wigner Smith time delay delay lattice beamsplitter realization FIR inner vector polynomial wavelet Potapov rank one
m3574  "finite impulse response" "optical" filter unitary lattice discrete delay beam splitter MZI paraunitary design algorithm power complementary minimum order
m3575  "pulse propagation" geometric phase shifts "group delay" earliest arrival front velocity causal signal reshaping phase slope exact points optics
m3576  interferometric inverse multiple delays frequency phase and derivative measurement ambiguity comb shifted grid delay transfer optical frequency domain reflectometry alias range ambiguity ghost reflections spacing phase holography 2026
m3577  finite difference advection L2 stable approximation integer Courant number exact shift maximum order nontrivial contractive stencil Iserles Strang order star theorem stable scheme
m3578  stable approximation integer delay shift number stencil contractivity local maximal order advection Strang Iserles stability barrier exact Courant number coefficient
m3579  maximum flatness approximate monomial vector polynomial bounded real "maximally flat" transfer function group delay interpolation lossless FIR power complementary approximation order
m3580  "maximally flat" "group delay" unity gain finite impulse response vectors derivative flatness zero prescribed delay filter pairs complementary FIR halfband coiflet orthonormal accuracy
m3581  FIR stable digital filter order constraint pure time delay approximation optimal approximation bounded real monomials unity Schur polynomial unit circle multiplicity
m3582  "maximally flat" "prescribed group delay" filter bank FIR filter length ripple-free polynomials flatness group delay regularity polynomial low-delay filters
m3583  "boundary rigidity" "polynomials" finite Blaschke monomial uniqueness finite degree derivatives contacts multiple points unit disk Bolotnikov theorem polynomial vector degree bound
m3584  "polynomial" boundary Schwarz lemma rigidity higher order contact identity bounded polynomial unit disk degree finite zeros inner functions Burns Krantz sharp
m3585  Fejér Riesz "paraunitary" interpolation vanishing moments prescribed zeros complementary polynomials quantum signal processing Hermite interpolation optimal filter length
m3586  "quantum signal processing" polynomial interpolation values derivatives prescribed points unit circle flatness composite pulses phase robustness minimal degree Haah Low
m3587  "quantum signal processing" complementary polynomial degree unitary Laurent polynomial synthesis exact roots Fejer Riesz generalized GQSP angle derivatives interpolation Hermite
m3588  "frequency sampling" lossless optical FIR pure delay group delay ambiguity multiple phase transfer function all pass interpolation on unit circle measured scattering response
m3589  "two-channel" "flat group delay" orthogonal filter banks maximal delay orders IIR FIR wavelets vanishing moments integer delay derivatives regularity extremal flatness
m3590  "maximally flat" "power complementary" filter banks "group delay" polynomial degree regularity zero-phase group delay at DC orthogonal polynomial construction
m3591  "MIMO" "FIR" "delay" optical lattice coefficient vector lossless filter factorization one input M output circuit 2000 2026 prior art
m3592  "dispersive interferometry" unambiguous range swept frequency delay two path alias Fourier holography phase slope measurements coherence transfer multiple delays
m3593  frequency step optical frequency domain reflectometry OFDR aliasing unambiguous distance equations free spectral interval inverse frequency step optical network reflection time delay
m3594  "lossless" transfer function interpolation on unit circle "group delay" allpass polynomial rational orthogonal filters lossless matrices degree constraint band-limited phase sampled data
m3595  "delay" boundary interpolation finite support "degree" Schur function boundary derivatives prescribed Taylor coefficients polynomial solutions minimum degree monomial 2026
m3596  "A uniqueness result on boundary interpolation" Bolotnikov DOI degree finite Blaschke 1.3
m3597  "boundary interpolation" Bolotnikov rigidity generalized Schur functions derivatives polynomial degree reverse upper uniqueness
m3598  "optical FIR lattice" one input lossless output 2008 synthesis delay M
m3599  "Bernstein inequality" trigonometric polynomial second derivative sup norm proof sharp circle
m3600  equispaced "quadrature" derivatives trigonometric polynomial quadrature formula exact periodic Hermite derivative trapezoidal
m3601  "advection" maximally accurate stable scheme Strang Iserles order accuracy maximal stable explicit difference Laurent polynomial
m3602  sharp lossless FIR column finite support "group delay" interpolation degree constraint allpass monomial phase derivatives
m3603  "perturbation" trigonometric Hermite interpolation equidistant nodes derivative samples sharp L2 frame constants aliasing bandlimited derivative measurements Papoulis
m3604  trigonometric quadrature derivatives equidistant nodes "Turán" quadrature unit circle Hermite cardinal interpolation
m3605  "approximate" "boundary rigidity" stability Schur functions quadrature sampling phase derivative quantitative Burns Krantz upper error finite frequency comb lossless
m3606  "sampling" derivative aliasing quadrature sum Parseval discrete derivative bounds lossless trigonometric energy uniqueness FIR group delay
~~~
