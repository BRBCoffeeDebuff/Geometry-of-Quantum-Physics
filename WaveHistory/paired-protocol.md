# 27O · What do two opposite calibration pulses actually determine?

28 December 2026 UTC · [Starting revision 28a087b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/28a087b64ae6beb3cb7a421886ca260342edac72) · [Splitter geometry](../Fields/ladder-proof.md) · [Action calibration](../Fields/energy.md) · [Four-axis test](four.md)

## Originality screen before calculation

Take the coherent preparation geometry of 26L as a conditional input. Use just two **real opposite** pulses and an arbitrary fixed quantum measurement, with no operator model for the quadrature. Ask for the full set of possible **absolute** single-excitation histograms given the signed, reflection-averaged calibration histograms. Seek extremal score bounds and measurements attaining them. Check the weak-pulse limit, the strength scale, and what would follow outside the positive Hilbert measurement model.

* [Yuan et al., PRA 94, 062305 (2016)](https://doi.org/10.1103/PhysRevA.94.062305) and [Valente, Failache and Lezama, JOSA B 34, 924 (2017)](https://doi.org/10.1364/JOSAB.34.000924), [latter Eqs. 2–6 and Fig. 3](https://arxiv.org/pdf/1610.06854#page=2), already estimate a single-photon response with coherent light. The latter report **experimental quadrature reconstruction** using phase randomization and the Poisson mixture across several intensities. The references to the former's Eqs. 15 and 19 are through that paper. Skip a new claim for that inversion.
* [Grandi et al., NJP 19 (2017)](https://doi.org/10.1088/1367-2630/aa6f2c), [Eqs. 4–6](https://arxiv.org/pdf/1505.03297#page=2), estimate a quadrature-diagonal detector by least squares. [Izumi et al., Scientific Reports (2018)](https://doi.org/10.1038/s41598-018-21092-8), [p. 3 and Methods, Eqs. A1–A2](https://arxiv.org/pdf/1702.06242#page=3), use the two coherent probes and extra imaginary displacements for superposition-basis detector tomography. [Nielsen and Mølmer, PRA 76 (2007)](https://doi.org/10.1103/PhysRevA.76.043840), [Eq. 1 and following paragraph](https://arxiv.org/pdf/0708.1956), already point out the odd superposition approaches one photon.
* [Shi et al., PRA 100 (2019)](https://doi.org/10.1103/PhysRevA.100.042108), [§II, Eq. 3](https://arxiv.org/pdf/1904.05692#page=2), reduce two preparations to a symmetric pair of real qubit vectors. [Primaatmaja et al., PRA 99 (2019)](https://doi.org/10.1103/PhysRevA.99.062332), [p. 3, Gram matrix constraints](https://arxiv.org/pdf/1901.01942#page=3), illustrate the general use of conserved inner products and positive matrices. Our target is a third known vector partly **outside** this probe plane. The positive matrix method is prior work.
* The classical overlap of measured distributions bounds the quantum overlap by the usual fidelity inequality of Fuchs and Caves. [Oh et al., PRA 100 (2019)](https://doi.org/10.1103/PhysRevA.100.012323), [§IV A, displacement estimation](https://arxiv.org/pdf/1901.02994#page=5), treat optimal homodyne measurements. [Chen and Zhu, preprint](https://arxiv.org/abs/2511.22487), [Propositions 5–6](https://arxiv.org/pdf/2511.22487#page=4), characterize optimal measurements for pure states. The related Fisher information equality conditions appear in [Barndorff-Nielsen and Gill, J. Phys. A (2000)](https://doi.org/10.1088/0305-4470/33/24/306), [§§2–3](https://arxiv.org/pdf/quant-ph/9808009#page=4). Do not treat equality of overlaps or a saturated first derivative as a new physical postulate.
* [Pereira, Zhuang and Banchi, PRX Quantum 6 (2025)](https://doi.org/10.1103/5m7p-kbf3), [Theorems 2–3 and Fock examples](https://arxiv.org/pdf/2502.04454#page=5), address extrapolating channel agreement on a low-energy disk to nonclassical inputs. Here the calibration data are two distributions at one strength with no assumptions about intermediate displacements. [2026 review](https://arxiv.org/abs/2603.23604), § on overlap constraints, gives wider context.

The screens cover coherent detector tomography, subsequent work on extrapolation, superposition-basis detection, fidelity, unknown measurements and estimation of divergences. The candidate difference is a necessary **and sufficient** finite-histogram region for the third state's readings with an explicit saturating detector, plus a usable test of 27N's score. No matching closed region located. Coverage includes accessible texts and abstracts and is not a priority claim.

## Fixed comparison

1. The pulse strength $a$ is in the dimensionless overlap units of 26L. On each calibration attempt send $+a$ or $-a$ with a fresh fair choice. Keep sign, apparatus setting, signed reading, loss flags and missed events. Examine a histogram indexed by the sign-corrected reading and its magnitude. Randomize the sign of exact zero or a blank and retain it as a zero-score category. Seek the full probability region for a target with overlap $t$ with the normalized difference and zero with the normalized sum. Try extending compatible vectors outside the two-state span explicitly. Check atoms, ties, coarse graining, nonidentifiability and a counterexample if the common measurement is dropped.
2. Baseline instrument simulation uses the normal vacuum law with RMS one and signed means $\pm 2\sqrt{\xi}a$ for the probes. The design has $\xi=1$ and $a=0.28$. Model loss as intrinsic probe/readout attenuation for this variation. Hold out $\xi=0.95,0.90,0.50$ and $a=0.1,0.5,0.8$. The target is one excitation at the **same input plane**, with the usual lossy distribution for comparison only. Derive or break the prediction without using target data to determine the meter. A classical model should fit the same calibration and make its own target prediction. Check the scaling of $a$ and the response to ordinary pulses when the target is unspecified.
3. Use the fixed 27N score with peak 1.5 and slopes from the four-projection identity. Compare predicted bounds with the ideal $1/\sqrt2$ and the conservative valid-reading limit 0.71861615. Use binned lower and upper envelopes with at least three resolutions. Compare a separate numerical optimization on a small partition to any exact formula. Construct measurement effects independently and check positivity, normalization and calibrated probabilities through $10^{-8}$, treating extremely small probabilities stably.
4. For an independent finite-sample check use a lower bound obtained by linearizing the square-root overlap with the **nominal** normal density ratio. Use the bounded weight $w=h/(h+\lambda)$ for the 27N score $h$, and clip the absolute reading at 3.25 in the exponential density ratio only. Choose $\lambda$ from the ideal calibration expectation before simulating. Document this choice and the final inequality in a separate commit. Test one primary comparison with 2,000,000 calibration attempts, seed 271500, one-sided 99% coverage, strength uncertainty 0.0002 and allowance of 0.00001 in the undivided mean of the calibration score. Simulate other settings for sensitivity only. Bound sampling error separately and give a sufficient count for 95% power or record lack of power. Repeated use of the same apparatus rules out label or setting side channels by assumption. A calibration comparison cannot empirically reject a classical model that reproduces those same calibrations.
5. Make the geometry accessible. Distinguish an actual pulse from a formal difference of two state vectors. Retain the strongest negative result. No hidden invocation of an absolute action, phase randomization or a separate detector fit.

## Searches on 28 December 2026 UTC

~~~text
m2994  phase randomized coherent probes recover single photon probability measurement tomography single photon quadrature distribution weak pulse homodyne decoy yield
m2995  coherent state optical detector tomography single photon homodyne detection photon number measurement coherent probes output histograms data pattern tomography
m2996  single photon Fock state response extracted from coherent pulses decoy state phase randomization two intensities lower bound photon yields finite statistics
m2997  single-photon simulation using coherent states phase averaged decoy Fock expectation experimental quadrature measurements finite difference derivative
m2998  "single-photon" "phase-randomized coherent states" homodyne detector tomography recover linear combination Fock probabilities expectation 2026
m2999  "coherent states" "quadrature distributions" detector tomography displacement covariance calibrated homodyne POVM 2026
m3000  continuous variable nonclassicality witness emulate single photon phase randomized coherent states weak lasers Wigner negativity single quanta homodyne decoy simulation
m3001  site:arxiv.org detector tomography homodyne detector coherent probe reconstruct quadratures position POVM Gaussian results derivative one-norm efficiency
m3002  "coherent states" homodyne Wigner negativity nonclassicality quantum simulation conditional phase randomized optical detector data pattern few settings Fock states 2026
m3003  "decoy" "single-photon" quadrature measurement homodyne tomography yield lower upper bounds quantum optics
m3004  recover measurement expectation coherent states linear combinations Fock basis decoy random phase detector tomography per photon 2026
m3005  "minimum" optical homodyne "fidelity" "coherent states" measurement classical Bhattacharyya coefficient equal quantum overlap optimality displaced vacuum
m3006  characterization optimal fidelity measurement pure states saturation equality quantum Bhattacharyya coefficient Fuchs Caves POVM unique condition
m3007  certification of quadrature measurements homodyne coherent states quantum fidelity saturation two probes measurement self-testing optical field
m3008  "coherent" "homodyne" quadrature estimation attain quantum fisher information Gaussian displaced state optimal measurement unique equality Fisher information
m3009  "homodyne" "Bhattacharyya" coherent states fidelity discrimination optimal measurement two real amplitudes coherent superposition quadrature functions
m3010  quadrature homodyne tomography few coherent probes self test measurement cat state single photon overlap fidelity saturation Cauchy Schwarz quantum detector measurement
m3011  few coherent states real axis calibrate quantum measurements limited probe nonclassical superposition odd cat detector tomography linear span robustness self-testing 2026
m3012  certify output statistics coherent superposition from measurement fidelity saturation two known nonorthogonal pure states interferometry classical fidelity quantum eraser
m3013  "quadrature" homodyne certification detector quantum "coherent states" self testing semi-device independent Gaussian detection robust few inputs fingers
m3014  fiducial tomography prepare measure fidelity saturation preserving input Gram matrix measurement certify coherent superpositions homodyne detector optimal
m3015  "Fuchs" "Caves" optimal POVM two pure states real homodyne Bhattacharyya Wootters statistical distance equality conditions all optimal measurement
m3016  classical fidelity quantum fidelity equality pure state quantum channels recover measurement near equality measurement conditional amplitude robust Gram decomposition coherent states
m3017  "coherent states" "classical fidelity" homodyne minimal quantum fidelity saturation real amplitudes one mode Wigner functions phase space
m3018  "odd coherent state" approximate single photon fidelity quadrature histograms detector calibration measurements coherent pulses difference two phases
m3019  "homodyne" "odd cat" measurement tomography two coherent states interference reconstruction detector tomography coherent probes real displacements hidden output
m3020  reconstruct single photon statistics from laser quadrature distributions quantum detector calibration fidelity overlap displaced vacuum finite few probes nonclassicality test 2026
m3021  equivalence of optical homodyne measurement determined by responses to coherent states along one quadrature displacement real axis POVM informational completeness
m3022  Saturation of quantum fisher information can determine measurement Cramer Rao homodyne Gaussian displacement pure states quadrature observable POVM
m3023  continuous variable detector characterization coherent probes finite quadrature calibration phase sensitive coherent states self testing detector homodyne 2026 positive measurement
m3024  positive quantum phase space observable true margin theorem unsharp quadrature displacement covariant characterize operator measure with Gaussian coherent states known responses
m3025  calibrate homodyne measurements with coherent states "self-testing" Gaussian measurement certifying detector finite coherent states displacement 2025 2026
m3026  "Probing single-photon state tomography" later work "single photon" PRCS quadrature bounded statistical errors 2026
m3027  "Probing single-photon state tomography using phase-randomized coherent states" Fock reconstructed detector tomography classical simulation nonclassical properties 2026
m3028  "quantum process" tomography coherent probes phase locked single photon expectation two displaced coherent states low-energy constraints analytic continuity 2026
m3029  "Projective measurement onto arbitrary superposition" coherent states detectors tomography inference cat superposition homodyne data
m3030  "experimental quantum tomography of a homodyne detector" arxiv tomography optical coherent states apparatus
m3031  "Fuchs" "optimal quantum measurements with respect to the fidelity" equality all POVMs singular states geometric measurement pure 2026 conditions
m3032  Fisher information Braunstein caves attainability condition POVM rank one pure state scores derivative tangent likelihood probability local equality
m3033  Fisher information equality Braunstein Caves inequality unique measurement real pure family derivative distribution homodyne gaussian coherent states displacement locally efficient
m3034  "Fisher information" "tangent" "Braunstein" "Caves" pure state measurement locally saturating conditional likelihood function Wootters source
m3035  optimal quantum estimation equality Fisher information pure states derivative POVM conditions Barndorff Gill theorem pure state
m3036  "quantum detector tomography" measurement property certification finitely many coherent probes stable trace distance superposition robust classical shadows
m3037  "coherent states" sufficient approximate any quantum channel extrapolation on photon state Gauss tomography energy bounds coherent states trace distance 2026
m3038  certification channel outputs small set coherent probe states nonclassical quantum process extrapolation homodyne trace distance bosonic state learning 2026
m3039  approximate coherent state process tomography extrapolating to single photon Fock state guaranteed error bounds finite samples homodyne coherent state measurement tomography
m3040  two coherent probes real homodyne response superposition measurement probability joint fidelity constrain odd cats semidefinite coherent state measurement tomography
m3041  certify "odd cat" quadrature measurement POVM homodyne shot noise probes Fock states detector tomography classical fidelity overlap
m3042  bounds on quantum measurements from known inner products pure states coherence visibility interference which path distinguishability fidelity Hellinger detector conditional superposition knowledge density
m3043  two coherent states certified quantum random number source optimal overlap output classical distributions fidelity saturation prepare measure particular inputs quantum self testing POVM
m3044  "Bhattacharyya" coherent states homodyne tomography odd superposition interference classical fidelity source measurement constraints
m3045  "self-testing" "coherent states" homodyne prepare measure detectors overlap saturation quantum efficiency calibration classical distributions equality projectors 2026
m3046  robust certification quadrature projective POVM quantum detector tomography optimal fidelity finite set input coherent pulses Fisher information
m3047  "measurement" "classical fidelity" Fuchs Caves saturation characterize distribution of superposition given two states classical measurement overlap maximum POVM
m3048  "nonorthogonal states" optimal measurement fidelity preserving superposition certify projective measurement Gram matrix equality classical Bhattacharyya probability matrix semidefinite
m3049  "Fisher information" homodyne coherent state "single photon" scores conditional likelihood number state wavefunction Hermite gaussian measurement
m3050  reconstruction of fock quadrature state response coherent states phase randomized pulses "PRCS" homodyne results quantum process tomography finite data error bounds 2025 2026
m3051  "coherent states" few pulses optical tomography real axis complete trajectories quadrature gaussian detector POVM self-testing measurement efficiency lower bound 2026
m3052  quantum measurements allowed probability distributions superposition known pure states overlap classical fidelity Hellinger affinity sharp bounds interference data Gram constraints prepare measure POVM
m3053  semidefinite Gram matrix quantum coin phase error bound Cauchy Schwarz distinguishability prepare measure known input Gram matrices overlap probabilities superposition visibility two states
m3054  "semi-device-independent characterization" "minimum overlap" two pure states binary inputs overlap output certification measurements analytic bounds
m3055  "statistics of superpositions" quantum "fidelity" fixed measurement probabilities maximal interference classical Hellinger detector probability
m3056  "superposition" "measurement probabilities" pure states overlap interference unknown measurement Hellinger distance bounded sharp mixture triangle inequality
m3057  finite coherent state probes linear span projection "Fock state" optimal approximate single photon output trace distance nonclassical detector tomography
m3058  "Out-of-distribution" "coherent states" bounds optical characterisation detector photon number state finite 2026 learning few probes
m3059  "coherent states" quantum channel extrapolation Fock states measurement tomography two bounds classical optical states 2026 energy limited data
m3060  "Gram" "output distributions" homodyne optical quantum detector tomography superposition linear combination states unknown measurement probability overlap sharp
m3061  "Fuchs Caves" fidelity saturation pure states POVM equality fixed input classical Bhattacharyya probabilities overlap rigidity coherent superposition
m3062  quantum distinguishability bounds optimal measurement superposition probabilities known measurement outcomes two states interference saturation POVM "Fuchs" 2026
m3063  homodyne measurements calibration measurement operator "real coherent states" output position POVM Gaussian coherent states wavefunction optimal equality
m3064  "self-test" "homodyne" POVM coherent state calibrate optimal quantum limited detector tomography projective measurement displaced coherent states
m3065  finite probes quantum measurement self-test homodyne POVM few coherent "Hellinger" inequalities certified error positive kernels photon states
m3066  optimal bound probability measured test state from pure calibration states coherent superposition Bhattacharyya Gram outcomes data spherical triangle inequality Fock
m3067  "Gram matrix" "reference states" measurement probability yield quantum states sharp inequality probability transfer arbitrary coherent states Cauchy Schwarz
m3068  classical fidelity saturation constraints probabilities known output Gram optimal "quantum state exclusion" superpositions measurement certification data classical moment constraints few coherent states
m3069  nonclassicality from coherent pulses homodyne detector self test one photon few weak probe states decoy method "quantum detector tomography" 2026
m3070  characterization feasible measurement distributions known pair pure states iff classical fidelity bigger quantum overlap prepare measure Gram criterion theorem joint range
m3071  "characterize" "Gram matrix" prepare measure overlap two pure states unrestricted dimension classical fidelity criterion semidefinite hidden input detector output 2026
m3072  "single-photon" process estimation decoy method Yuan single photon response coherent states inequalities Y1 bounds experiments homodyne PRCS
m3073  certify "odd cat" "two" coherent state probes tomography fidelity positivity lower bound joint measurement superposition quadrature optical Cauchy
m3074  Cauchy-Schwarz probability bounds Gram measurement yields two source states optimal fidelity test conditional output data probability deviations closed form angles
m3075  optimal probability distributions pure states given POVM classical quantum fidelity necessary sufficient mixed preparations quantum vector overlap simulation measurement Bhattacharyya 2026
m3076  "probability distribution" "two pure states" classical distributions POVM feasibility quantum overlap Bhattacharyya coefficient necessary sufficient Hellinger characterization
m3077  known coherent quantum state source overlap "Gram" Hoeffding Fuchs Caves bounded Hellinger divergence variational representation directly lower bound finite samples estimator quadrature
m3078  variational estimate Hellinger distance f divergence empirical two sample lower bound supporting hyperplane Nguyen Wainwright Jordan
m3079  phase randomized decoy single photon process "Yuan" tomography single-photon pulses finite intensities yield formulas calibrate response optics
m3080  quantum optics odd cat fiducial single photon "sinh" squared overlap alpha small single-photon fidelity formula odd coherent state
m3081  "photon" "sinh" "odd cat" approximation single photon fidelity alpha cat state coherent superposition
m3082  "optimal quantum measurements with respect to the fidelity" Chen Zhu publication Physical Review 2026
~~~
