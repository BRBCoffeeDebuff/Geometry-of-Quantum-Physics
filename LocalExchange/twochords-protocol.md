# 74G · Can a finite set of average phases certify one amount in one port without a known absolute gain?

1 January 2027 UTC · [Source d3766e6e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d3766e6e373f8a1a0ee6287dc041e5aaf58055d3) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and originality

Use the nonnegative deposits of [74F](colorbalance.md) at one color. A uniformly random tag reads one port, the other port, or their sum, with equal gains in both places. Try to identify a blank-or-one-size law by comparing two complex displacements from phase one. Ask when this forces the deliveries to use exactly one port, what a difference tag would then read, and what is lost at any positive tolerance. The gain and the size can both be unknown. The ratios of phase strengths are prescribed. The two ports and all strengths sample one common preparation. Ordinary random pulses and commuting quantum meters predict the same complex averages. Do not assume a finite support for the alternative.

* [Leonard and Spencer's coauthored two-wavelength analysis, §2, Eqs. (1)–(2)](https://arxiv.org/pdf/2309.10803#page=2), [Applied Optics](https://doi.org/10.1364/AO.506520), explicitly gives uniqueness for incommensurate phases and a practical limit due to measurement error. It concerns the phase of a single distance. Here there is an unknown distribution of distances with possible zero and multiple deposits.
* [Yang, Xie and Stoica, Theorem 1](https://arxiv.org/pdf/1505.02510#page=4), [IEEE Trans. Inf. Theory](https://doi.org/10.1109/TIT.2016.2553041), recover spectral atoms from a low-rank positive multilevel Toeplitz matrix. [Eftekhari et al., Proposition 3 and Theorem 4](https://arxiv.org/pdf/1804.01490#page=4), [Appl. Comput. Harmon. Anal.](https://doi.org/10.1016/j.acha.2019.08.004), prove positive-measure uniqueness and stability with Gaussian windows and a compact interval. Positivity and rank are standard tools. The data here are the three nonzero differences of three phase settings on an unbounded line.
* [Heathcote and Pitman, Eqs. (1)–(2) and subsequent inequalities](https://doi.org/10.1017/S0004972700044191) discuss characteristic function inequalities and integer harmonics. [72V](onefrequency.md) already tests a **specified** frequency with finite delays, including near returns, and [74E](doubleturn.md) exhibits the common full-turn ambiguity. The extension to test here is an **unknown** positive amount from unconditioned complex averages, with randomized choice of the measured subset and an unknown positive common gain.
* Searched probability, optical interferometry, line spectra, sparse measures, characteristic functions and finite phase comparisons. Selected texts and index results only. The geometric tools are standard. No priority claim.

## Comparison and tests

Set the two nonzero strengths to 1 and $\sqrt{2}$ in units of the unknown gain. Read real and imaginary components at both and their positive difference. Use the following necessary equality for a pooled blank-or-one law. The $2\times2$ matrix of average products of the displacements from 1 has determinant zero. Use independent forward simulations of the raw reference amplitudes and a direct ensemble matrix calculation. Test a rational ratio, singular angles, gain imbalance, correlated tag selection, extra turns, zero signal, several sizes and simultaneous deposits. Search large phases for recurrences and include tests on progressively larger ranges. Test a spare third strength $\sqrt3$. Seed 74007. Tolerances $10^{-9}$ for identities at ordinary strengths, $10^{-7}$ for the large phase controls. Preserve any errors separately from physical ambiguities.

One confirmatory challenge at active angle 3.1 radians. Use 25% blanks, 40% exclusive and 35% equal splits of the same total amount, with 70/30 odds on exclusive pulses. Compare with all .75 active launches exclusive. At each of six real components measure an independent sign, absolute bias at most .0005 and exact gain ratios. Take $2^{23}$ launches per component with simultaneous Hoeffding coverage .999 for 12 tails. Reject the whole fixed amount model only if the lower bound on the geometric mean of the two diagonal entries exceeds the upper bound on the absolute cross term. Check worst covered power and simulate 20,000 repetitions, tolerance five standard errors plus .0001. Give a descriptive comparison at 4096 per component. No claim of finite-sample confirmation of equality.

## Search log

~~~text
"characteristic function" "irrational" finitely many values determine discrete distribution Bernoulli two point distribution probability measure characteristic function finite samples
"characteristic function" determined by finitely many values atomic distributions trigonometric moment problem irrational frequencies characteristic functions
site:arxiv.org sparse positive measure characteristic function moments irrational frequencies support recovery polynomial nonnegative alias real line sparse moment problem 2 frequencies
"two point distribution" characterization by values of characteristic function equality covariance characteristic functions exponents
"unit circle" "irrational frequencies" two point measures Fourier transform sampling moment matrix rank trigonometric polynomial finite spectrum
site:arxiv.org recover spectral lines without aliasing two nonuniform frequencies positive semidefinite Gram matrix Vandermonde decomposition superresolution positive arbitrary real line
site:arxiv.org characteristic function two real frequencies determine one unknown atom nonnegative trigonometric polynomial Prony irregular samples spectral estimation no alias
"alias" "two frequencies" "irrational" multi-wavelength interferometry phase unwrapping real numbers exact noise near coincidences range precision
"characteristic functions" "equality" covariance inequality Lukacs inequality |f(t+s)-f(t)f(s)| equality conditions two-point distribution
"positive definite functions" Cramer Krein inequality characteristic functions linearly dependent equality supported few points trigonometric determinant
"irrational" "determine" support "characteristic function" finitely many arguments equality two point distributions spectral measures two moments Fourier
"irrational" "characteristic functions" "two-point" "values" determination probability distribution known points unique discrete decomposition
site:arxiv.org "nonnegative" "dual certificate" super resolution sparse measures positive full rank Vandermonde trigonometric nonuniform measurements known supports finite
site:arxiv.org classical characteristic function inequality Cramer inequality Krein positive definite functions 3x3 matrix moments determinant probability distributions inequality
"irrational" multi frequency ambiguity "range" phase unwrapping synthetic wavelengths noise precision irrational wavelength ratio two frequencies
site:arxiv.org phase wrapping multi wavelength two wavelength absolute distance interferometry irrational frequencies robustness
"phase space analysis of two-wavelength interferometry" 2023 published
"irrational" "unambiguous range" two wavelength interferometry irrational number small errors noise long wavelength dual frequency recurrence
"super-resolution" "nonnegative measures" one dimension exponential sums Chebyshev systems uniqueness dual certificate Eftekhari positivity sparse
"irrational" "interferometry" two wavelength "infinite" phase absolute distance calculation beat length irrational wavelengths unbounded range finite precision
"rank" "characteristic function" Toeplitz rank two point masses unit circle flat extension theorem trigonometric moment probability rank Carathéodory
"two-point" "characteristic function" concentrated on two points determinant positive definite Bochner probability support finite matrix frequency moments
"irrational" shifted frequencies sparse signal aliasing reconstruction one dimensional few Fourier samples nonuniform infinite domain measure spectral superresolution
site:arxiv.org Eftekhari Tanner exact recovery nonnegative super-resolution theorem Chebyshev system dual polynomial positivity measures
site:arxiv.org Vandermonde decomposition multilevel matrices Toeplitz theorem low rank line spectral estimation Yang Xie Stoica
site:arxiv.org "positive sources" "Compressed Super-Resolution" covariance Theorem 1 support
site:arxiv.org "Dirichlet" "recurrence" quantum theorem recurrence arbitrarily close finite eigenvalues time
"Sparse Non-Negative Super-Resolution" simplified stabilized Eftekhari Tanner publication doi
"Vandermonde decomposition of multilevel" "2016" doi theorem Yang Xie
"super-resolution" "nonuniform" positive measures single spike noncommensurate phases Cauchy Schwarz mixtures trigonometric moment zero reference two output probability split aggregation
phase coded pooling random subset detection nonnegative signals unknown amplitude sparsity support one nonzero total sum exclusive outputs single excitation phase comparison interferometry two frequency
~~~
