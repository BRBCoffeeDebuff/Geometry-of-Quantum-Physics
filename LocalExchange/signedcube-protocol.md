# 89Q · Can a single averaged reading certify a time shift of a real pulse?

2 January 2027 UTC · [Source 12893605](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/12893605f51384c7c3fa8e6f88f9f44573031d57) · [Plan](../RESEARCH_PLAN.md)

## Originality screen and scope

The instrument observes a real periodic voltage with complete positive harmonics 1 through $d$, unit calibrated Fourier magnitudes and fixed phase convention. Ask if knowing the average of its **signed cube** relative to a synchronized reference constrains the squared waveform error after optimizing one time shift. Also test a common phase left free by repeating on the quadrature. Screen the fourth power of the complex envelope here as a separate follow-up for a carrier band.

* [Elgar, IEEE Trans. ASSP 35 (1987), Relationships Involving Third Moments and Bispectra of a Harmonic Process](https://www.whoi.edu/science/AOPE/dept/Publications/007.pdf#page=2) is prior for skewness and asymmetry. The scan gave partial search text only. Checked the later explicit formula in [Byers and Duvvuri, public manuscript, §D, Eq. (12) and Fig. 7](https://arxiv.org/pdf/2511.13566#page=11), following their ref. 53 back. The real sum counts off-diagonal triads twelve times and repeated ones six times before dividing by rms cubed. These are familiar wave statistics. A near-maximal statistic as a certificate for a best single time shift is a different use.
* [Dou, Fan and Zhou, Ann. Statist. 52 (2024), Lemma 4.9 and text following Corollary 4.10](https://arxiv.org/pdf/2205.01847#page=12) treat phase inversion with uniform small error. See the search and deterministic mean-square proof in [89P](wraptime.md). Any certificate obtained by summing those errors is a corollary.
* [Clerckx et al., ISWCS 2015, Eq. (10) and Phase Optimization](https://arxiv.org/pdf/1506.08879#page=3), [DOI](https://doi.org/10.1109/ISWCS.2015.7454345), align received phases to maximize a rectifier objective. That expansion has different passband and detector assumptions. [Dudovich et al., PRL 86 (2001)](https://doi.org/10.1103/PhysRevLett.86.47), [Eq. (1) and resonant example](https://arxiv.org/pdf/physics/0302014), caution against inferring the same optimum for resonant two-photon excitation.
* The phase-insensitive follow-up has direct mathematical prior. [Eisner and Tao, J. Anal. Math. 2012, Theorem 1.2](https://arxiv.org/pdf/1012.3509#page=7) already characterize near-maximal interval uniformity norms. For order two the fourth power is exactly the normalized integral of the fourth power of the envelope magnitude. Their conclusion for large intervals is qualitative closeness in mean absolute value to an affine phase. [Fan and Konieczny, Bull. Lond. Math. Soc., Eq. (17) and Lemma 2.1](https://arxiv.org/pdf/1806.04267#page=6) use interval norm inequalities in a study of digit sequences. A finite explicit squared-error guarantee for a particular detector is the remaining question.

Search covered harmonic process statistics, phase retrieval, waveform optimization, optics, additive combinatorics and later references. Public texts and indexed snippets only. No priority claim for an identity, bound or implementation.

## Checks fixed before simulation

Use the classical Fourier waveform, or its coherent-state mean voltage after independent phase calibration. In quantum optics distinguish normal ordering or averaging the mean field from raw powers of a noisy record. Compare full-period direct samples with the triad sum and a separate Fourier-grid fit. Check $1-C=L/2$ and $(1-C)/6\le F\le5(d-1)(1-C)/(d+1)$ for the real normalized cube $C$ using the definitions of [89P](wraptime.md). Check also the modulus with the best common phase free. Reject identities at absolute error above $10^{-9}$ and bounds outside the rigorous angular grid allowance plus $10^{-9}$.

Use binary signs through eight tones, and delays, phase rotations, chirp, reversals and random phases. Reserve 127 tones and a gain ripple for extrapolation. Refine sampling independently of the alignment grid. Include the limiting sample count $3d$, incorrect sign readout, missing tones, narrow carrier band and one-tone failure. Compare calibrated and uncalibrated weights. Use seed 89017. Give a single primary rejection threshold, noise and bias budget before interpreting the examples. Grids and exhaustive profiles are deterministic checks. No claim of a measured field or of optical count statistics.

## Search log

~~~text
optical pulse shaping "third moment" maximum bispectrum phase locking compression skewness time delay spectral phase harmonic multisine
site:arxiv.org third moment harmonic comb multisine maximizing time average third order nonlinear rectifier phase alignment wireless power transfer waveform phase synchronization
site:arxiv.org maximize third moment real trigonometric polynomial fixed Fourier magnitudes harmonic phases stability translation bandlimited function extremizer Dirichlet
site:arxiv.org optical pulse compression two photon signal maximize nonlinear yield spectral phase transform limited pulse uniqueness phase shaping integrated second harmonic power
site:arxiv.org cubic moment waveform harmonic locked phases skewness signal Fourier bispectrum time shift extrema quantitative stability
site:arxiv.org "third moment" skewness "bispectrum" integral Fourier phases wave signal statistic sum phase
site:arxiv.org stability Dirichlet kernel Lp Fourier coefficients trigonometric polynomials majorant problem even exponents near extremizers translation phase alignment
site:arxiv.org phase retrieval third moment integral sum frequency representation skewness quadratic coupling bicoherence signals Fourier phase
site:arxiv.org blind phase recovery time traces harmonic optical pulses phase closure third harmonic generation integrated intensities extremum
site:arxiv.org "sum-frequency" nonlinear interference pulse characterization optimizing spectral phases maximum two photon absorption intensity minimum pulse duration time
site:arxiv.org "third moment" diodes multiple harmonics multisine phase control maximization rectification output waveform wireless power
site:arxiv.org optical comb phase locking by integrating third order time domain correlation maximizing second harmonic intensity flat spectral amplitudes time shift
site:arxiv.org "fourth moment" "phase" transform limited pulse near maximal two photon absorption nonlinear autocorrelation total yield phase quantitative stability
site:arxiv.org "second harmonic" intensity modulation transform limited pulse optimization phase curvature integrated signal maximum quadratic chirp stability spectral phase uniform
"transform-limited" "maximum" "integrated" second harmonic generation pulse compression nonlinear optimization spectral phase pulse energy total signal bound
site:arxiv.org "near-extremizers" U2 norm intervals Freiman homomorphism stability of phases affine interval Gowers stability near extremizers phase polynomials restricted domains
site:arxiv.org "near extremizers" Gowers norms intervals Eisner Tao U2 approximate polynomial phases restricted interval N
site:arxiv.org additive energy interval near equality Fourier phases L4-norm bounds approximate character Gowers U2 uniform quantitative 1-bounded
site:arxiv.org "near-extremizers" Gowers norms stability sharp quantitative exponent arbitrary intervals Cauchy inverse U^2 functions phases 2026
site:arxiv.org Freiman homomorphism almost all additive quadruples interval character stability circle group inverse derivative approximate Gowers norm 1-bounded phases
site:arxiv.org "U2" norm "interval" inverse with error near 1 character square quantitative Eisner Tao stability greater exponent
site:arxiv.org sharp stability inequality majorant problem sum equal frequency translation phase near equality L4 torus interval additive energy
site:arxiv.org "Fourier" "skewness" multisine reverse temporal field third order moment phases sum positive skew equal amplitudes bound normalized
site:arxiv.org "bispectrum" "skewness" zero lag third order moment summing frequencies phase coupling time moments discrete Fourier
site:arxiv.org sparse frequency comb third order skewness fourth moment waves biphase asymmetry bicoherence quantitative harmonic phase sum
Eisner Tao large values Gowers Host Kra seminorms necessary sufficient interval inverse theorem near extremisers arxiv
"intervals" "Gowers norms" U^2 near maximal almost phase polynomial Tao 99 percent inverse theorem quantitative stability interval bounded functions
site:arxiv.org "Eisner" "Tao" "near-maximal" interval Gowers uniformity norms 99 percent 1 bounded functions quantitative
site:arxiv.org 99% inverse theorem Gowers uniformity norms intervals extremely structured quantitative polynomial phase stability discrete near maximal
site:arxiv.org "Eisner and Tao" "99%" phase polynomial inverse theorem U2 quantitative Gowers norms
site:arxiv.org "near-extremisers" Gowers norms "interval" quantitative stability almost all polynomial phase Eisner Tao
"quantitative" "Eisner" "Tao" inverse theorem 99% polynomial phase near maximal intervals U2 concentration Fourier large extremum
"phase" "quantitative" "extremizers" Gowers norms Eisner Tao progression interval affine characters entropy L2
site:arxiv.org "skewness" "integral of the bispectrum" third moment phase correlations sum Fourier triangles waveform statistics sum cos
site:arxiv.org "total second-harmonic" efficiency maximum transform limited phase pulse Fourier transform limited pulses SHG phase sum convolution integrated pulse
site:arxiv.org optical second harmonic generation integrated pulse transform limited maximum spectral phase two-photon yield Gerber Silberberg
site:arxiv.org "phase" optimal waveform wireless power transfer maximum "fourth-order" multisine nonlinear signal Clerckx
Elgar skewness asymmetry bispectrum Sum "Statistics" ocean wave 1987 DOI third moment eq bispectrum
"99%" "intervals" inverse theorems Eisner Tao quantitative Gowers uniformity norms 2026 arxiv polynomial small error linear estimate
sharp Fourier extremizers U^2 intervals stability deficit phase autocorrelation ultraflat polynomial near Dirichlet kernel phase time shift stability constant optical comb
site:arxiv.org integral of bispectrum skewness zero lag third cumulant bispectral phases harmonics sum phase quadratic coupling Elgar 2026
site:arxiv.org "Eisner and Tao" Gowers L1 function "near-extremisers" intervals inverse functions quantitative
"Relationships involving third moments and bispectra of a harmonic process" Elgar DOI 1987
site:arxiv.org "third moments" "Elgar" harmonic process skewness asymmetry bispectrum phase coupling 2025
site:arxiv.org "Dou" "Fan" "Zhou" bispectrum stability transitive recovery circular shift 2026 average squared error
site:arxiv.org "Waveform Optimization" "Clerckx" phase optimization amplitude fourth order rectifier phase control 2025 wireless power transmission
~~~

## Primary comparison before computing

At $d=16$ test a stable flat source against the claim $F\ge0.04$ by a lower confidence limit on $C$ exceeding $1-0.04(17)/(5\cdot15)$. Take 400 independent period records for a fixed waveform, independently bounded normalized systematic error 0.002 and sub-Gaussian noise proxy 0.02 per record. Use one-sided level 0.005, reserving a second 0.005 for the envelope comparison. This tests phase consistency in the calibrated analogue. All other settings are diagnostics.

~~~text

~~~
