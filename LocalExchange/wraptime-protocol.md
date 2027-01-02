# 89P · Does small average error on phase triples imply one displacement in time?

2 January 2027 UTC · [Source 3a2cf7de](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3a2cf7de75b40ec46afe676eceab776e29af8b46) · [Plan](../RESEARCH_PLAN.md)

## Claim and observable

Given any unit complex ratios $z_1,\ldots,z_d$ of two boundary records at positive harmonics, compare the average squared chord $|z_i z_j-z_{i+j}|^2$ over ordered $i+j\le d$ with the best mean squared chord to $e^{ik\theta}$. No phase lift, continuity, small worst error or measured zero tone. Seek constants independent of the number of harmonics and a concrete recovery of the delay. Also state the wrapped-angle version. Check if a simple comparison can be made without all the phases in a given shot.

## Related results

* [Dou, Fan and Zhou, arXiv v2 Lemmas 4.7 and 4.9, pp. 10–12](https://arxiv.org/pdf/2205.01847#page=11), [Ann. Statist.](https://doi.org/10.1214/23-AOS2346), give the exact nonwrapping design for real lifts and a circular maximum-error theorem requiring every triple below a tolerance smaller than $\pi/3$. Their [discussion after Corollary 4.10](https://arxiv.org/pdf/2205.01847#page=12) specifically raises the difficulty of the periodic squared-error version. [89O](sametone.md) uses their linear result. Check the deterministic mean-square question separately from their statistical estimation rates.
* [Bendory et al., Proposition II.2](https://arxiv.org/pdf/1705.00641#page=4), [IEEE Trans. Signal Process.](https://doi.org/10.1109/TSP.2017.2775591), use a complete circular bispectrum with local constants depending on the signal. [84I](shortlong.md) bounds worst errors with a different menu of physical readings, phase signs and an absolute calibration.
* The Fourier argument for approximate characters on a full finite group is standard. Compare [Gowers and Hatami, introduction pp. 2–3](https://arxiv.org/pdf/1510.04085#page=3) on inverse theorems and representations, and [integer self-testing, Algorithm 1 and Theorem 3.1](https://arxiv.org/pdf/1412.5484#page=3), [Theory Comput. Syst.](https://doi.org/10.1007/s00224-015-9639-z), for random splits with a carry. Our missing ingredient is control of **unmeasured** sums crossing the upper end of the harmonic interval using only the measured ones and an adjustable phase. The periodic completion is a proof device. It is not a physical identification of frequencies.
* Searches included continuous multireference alignment, recent citations to Dou, Fan and Zhou, phase estimation, approximate characters, group tests and local exponential equations. Based on public versions and snippets only. No priority claim.

## Design

Test the target upper factor $5/2$ for squared chord errors and a dimension-independent converse. Compare the construction with exact maximization over all time shifts by stationary roots for small grids and an independent refined Fourier grid with an explicit discretization allowance. Include a true delay with many full turns, smooth curvature, an isolated phase reversal, a wrong endpoint, a broken adjacent-only rule, severe random errors, missing tones and a held-out prime length. Exhaust small discrete phase alphabets. Check the algebraic identities to $10^{-9}$. Keep failed variants. Treat the optical response and its independent phase calibration as assumptions, and compare to the ordinary time-shift theorem. Give a prospective noise budget and a separately calibrated rejection criterion.

## Search log

~~~text
site:arxiv.org stability phase recovery continuous bispectrum alignment L2 uniform phases distance minimization translation Dou Fan Zhou 4.9 lower bound stability
site:arxiv.org "bispectrum" "Dou" "Fan" phase stability L2 large errors global conditioning continuous SO(2) multireference alignment quantitative orbit recovery
site:arxiv.org "bispectrum" phase distance stability bi-Lipschitz continuous translations orbit recovery low degree triple correlations MRA circle quantitative uniform
site:arxiv.org inverse theorem approximate multiplicative characters interval average Cauchy equation phase function exp eix additive uniform pair triangle
site:arxiv.org approximate characters interval L2 stability circle values Cauchy exponential Pexider Michael Christ near extremizers
site:arxiv.org Fourier analysis linearity testing cyclic group approximate homomorphism circle phase interval complex exponential smooth stability
site:arxiv.org "approximate homomorphisms" interval "characters" average L2 approximate exponential bounded Cauchy
site:arxiv.org "phase retrieval" "bispectrum" injectivity bi-lipschitz translation continuous compact group stability invariant finite frequencies circle phase
site:arxiv.org "bispectral" "stability" lower bound minimum distance phase estimation translation K frequencies additive phase Fourier series cumulative errors
site:arxiv.org bispectrum stabilty global inverse inequality orbit distance SO2 2026 phase alignment powers Fourier
site:arxiv.org "approximate characters" local interval stability Cauchy homomorphism unit circle exponentials approximate additive equations l2
site:arxiv.org "Fourier" "approximate homomorphism" interval phase linearity testing Cauchy Ulam L2 finite integers invariant function
site:arxiv.org "Approximate" character testing group stability Gowers Hatami unit circle approximate representations multiplicativity average BLR
site:arxiv.org average case linearity testing homomorphism testing groups representations robustness approximate multiplicative equality characters Fourier
site:arxiv.org phase "Young" "Christ" near-extremizers approximate functional equation exponential modulus functions Cauchy Pexider linear phase measurable
site:arxiv.org near-extremizers real line convolution imaginary exponential phases Christ approximate character on interval disc Cauchy
site:arxiv.org testing approximate linearity integer inputs uniformly random pairs finite intervals average error RandSplit property BLR
site:arxiv.org "phase" "bispectrum" finite Fourier unwrapping alignment translation continuous circle optimal bound lemma rates of estimation multi-reference alignment stability L2
site:arxiv.org "bispectrum" bi-Lipschitz SO(2) continuous recovery global stability phase retrieval with translations Fourier orbit distance
site:arxiv.org "phase" "multireference alignment" minimax upper bound bispectrum SO2 continuous weighted non uniform harmonic frequencies inverse stability Hölder
site:arxiv.org "Approximate Homomorphisms" "intervals" unit complex modulus Fourier linearity test stability on integers continuous phases additive U2
site:arxiv.org "bispectral invariants" "stability" phase retrieval cyclic group three point correlations shift invariance Fourier inversion Lipschitz
"approximate homomorphisms" "interval" phase additive characters "linearity" testing approximation unit circle
"bispectrum inversion" stable triangle invariant Fourier frequencies lower and upper bounds signal recovery continuous "phases" stability 2026
site:arxiv.org "stability" "Cauchy" exponential functional equation "integral" approximately multiplicative near-extremizers restricted interval additive complex functions
"stability" "bispectrum inversion" "Dou" l2 analogue Dou Fan Zhou 2025 2026 stability guarantee
"Lemma 4.9" "bispectrum" stability "Dou" 2026 solution multi-reference alignment Fourier inversion continuous L2 average
"bispectrum inversion" "multireference alignment" quantitative stability circular Euclidean l2 estimate lower bound high dimension min phase angle recovery triangle 2026
site:arxiv.org "bispectrum" stability guarantee "Dou" "Zhou" phase circular distances restricted nonlinear terms high noise minimax rates
site:arxiv.org "multireference alignment" "bispectrum" continuous SO(2) robust phases 2025 2026 sparse frequency proof orbit
site:arxiv.org "continuous multireference alignment" "Dou" low degree computational statistical estimation Fourier stable bispectrum phases
site:arxiv.org "bispectrum" "alignment" circle band limited stability invariant estimation frequency uniform global metric inverse Lipschitz orbit distance 2026
site:arxiv.org "stability" "Dou, Fan" multi-reference alignment high dimensions 2026 recovery minimax phases signals
"bispectrum" "stability" l2 "phase" noncyclic uniform amplitude invariant frequency "up to translation"
site:arxiv.org "bi-Lipschitz" bispectrum stable invariant SO(2) orbit space angular harmonics moment representations
site:arxiv.org "approximate homomorphisms" "interval" integers circle average defect local inverse linearity tests character
site:arxiv.org "approximate character" finite interval integers robust approximate exponential function Christ Young imaginary additive
"approximate homomorphisms" "interval" finite cyclic group lift characters approximate Cauchy exponential function stability average
site:arxiv.org interval approximate homomorphism cyclic group mod N extension approximate multiplicative equation testing f(i+j) character linear phases average squared error
site:arxiv.org Fourier inverse linearity testing on integers interval approximate character completion twisted cyclic group BLR
site:arxiv.org "multiplicative Cauchy" phase "Christ" additive Pexider near optimizers measurable local function bounded interval stability
site:arxiv.org "near-extremizers" "exponential" Christ approximate Cauchy exponential near-extremizers Young phases
site:arxiv.org linearity test complex valued bounded functions unit circle observed bispectrum inversion approximate character phase stability Fan Dou Zhou L2 2026
"multireference alignment" "ℓ2-analogue" stability guarantee phases inverse angle bispectrum
site:arxiv.org coherent sum frequency generation interference visibility origins time measurement closure phase harmonic reconstruction relative delays sum phase measurements optical bispectrum
~~~
