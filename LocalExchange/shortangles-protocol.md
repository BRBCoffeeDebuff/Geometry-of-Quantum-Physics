# 89C · Can short waits establish integer spacing if the shift is bounded?

2 January 2027 UTC · [Source b959d619](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b959d6196063560b1b2a674c08ef5baac4ae0ab0) · [Plan](../RESEARCH_PLAN.md)

## Question before calculation

Take a common, fixed-per-launch scalar shift $\Omega X$, with independently known $\Omega>0$ and support $0\le X\le M$ for integer $M\ge1$. Retain each setting's minus-port rate in [89A](delaylift.md). Only the cosine quadrature is available. Given a reference law positive at every integer from zero through M and nowhere else, can a smooth law give exactly those rates? Test the conjectured sharp boundary at **2M distinct nonzero angles anywhere in a half-cycle**, including its end. Keep separate the question of resolving a half-unit displacement in noisy records.

## Prior work and possible difference

* In [85S](whenturn.md) there is no upper bound and the reference has an entire integer tail. A full cycle gives the classical lattice test. [89B](finitewait.md) optimizes a different criterion conditional on integer occupations.
* [Dette and Schorning, §2](https://arxiv.org/pdf/1306.4872#page=3), [Annals of Statistics](https://doi.org/10.1214/13-AOS1108), review the classical half-weight endpoint index and boundary criterion for Chebyshev systems. [De Castro and Gamboa, Thm 2.1](https://arxiv.org/pdf/1103.4951#page=9) give positive atomic recovery under a system hypothesis. Consecutive harmonics on a monotone cosine arc reduce to standard polynomial moments. Distinct, irregular angles through $\pi$ need an argument at these specific nodes. For example even one cosine may have several oscillations on the support. [Schmüdgen, Thm 40](https://doi.org/10.1016/j.jfa.2017.11.013) and [di Dio, Thm 2.5](https://doi.org/10.1007/s00013-025-02175-1) give the moment-cone and density principles as used in [85S](whenturn-protocol.md).
* Compare [Fidalgo Prieto and López Lagomasino, Thm 1.1](https://arxiv.org/pdf/1009.1922#page=4) on AT systems from Markov functions with separated evaluation interval, and the generalized Vandermonde determinant in [Khare and Tao, p. 4](https://arxiv.org/pdf/1708.05197#page=4), [AJM](https://doi.org/10.1353/ajm.2021.0049). Check any integral reduction at the touching endpoint explicitly.
* Compare [Batenkov, Goldman and Yomdin, Thm 2.8](https://doi.org/10.1093/imaiai/iaaa005), [Liu and Ammari, Thm 2.2](https://arxiv.org/pdf/2212.00536#page=7) on instability of nearby sources, and [Michael et al., §II](https://arxiv.org/pdf/1602.00008#page=5), [PRX](https://doi.org/10.1103/PhysRevX.6.031006) on even and odd binomial weights. See also [63P](quadrature.md). Test a folded even/odd construction against arbitrary independent-launch delay choices. Distinguish noisy binary records from complex Fourier data or quantum coding.

Public searches and linked references, with arXiv versions used where journal texts or status were unavailable. No priority claim. Look for a proof specific to these data before appealing to any general Chebyshev assertion.

## Checks fixed in advance

Normalize the two interfering paths separately. Compare direct amplitudes to cosine moments and binomial power formulas within $10^{-12}$ absolute. Test the certificate by multiprecision linear algebra independently of the sign proof. Include M=1,2,3,7, equal steps, irregular steps ending at $\pi$ and a tightly grouped holdout, at least two precisions, target agreement $10^{-20}$ in normalized coefficients and strict sign on an off-grid mesh. Compare the regular case with an explicit polynomial. Try a smooth positive fit for M=2 with three irregular settings, double quadrature 128 to 256, require moment residual below $10^{-10}$ and predict separation with a fourth setting. Check zero delay, missing mass, an alias or a full turn outside the window. Retain failures. For the separated pair compute a necessary trial count for both errors at most 5%, compare with a fixed design and allow a calibration budget. There is no finite uniform resolution against arbitrary approximations to the grid.

## Search log

~~~text
site:arxiv.org Hermite interpolation positive trigonometric polynomial discrete measure recovery Chebyshev system nonharmonic sin frequencies small interval positivity
site:arxiv.org extended Chebyshev systems "cos" distinct frequencies harmonics critical length trigonometric Chebyshev subspace sine zeros disconjugacy
site:arxiv.org Chebyshev system sines frequencies sin lambda x maximum interval sine Fourier Sturm zeros real frequencies
site:arxiv.org mixture identifiability finite support truncated moment curve boundary lower quadrature Gaussian representing positive measure index atoms interval endpoint Karlin Studden
site:arxiv.org moment space T systems exact recovery nonnegative sparsity positive measure minimum number samples endpoints Chebychev Fourier data
site:arxiv.org positive superresolution T-system moments Fourier measurements recovery nonnegative discrete supports separation minimal samples generalized moment estimation robustness
site:arxiv.org Fourier super-resolution positive atomic measure dual polynomial squared Chebyshev roots real support moment recovery without separation nonnegative signals
site:arxiv.org determining discreteness continuous vs photon number distribution finite support Ramsey measurements characteristic function dispersive spectra continuous classical variables
site:arxiv.org quantum spectroscopy finite delay certifying Hamiltonian spectrum finite integral equally spaced unknown shifts Chebyshev measurements discreteness
site:arxiv.org nonnegative super-resolution nearly colliding sources moment matching minimax detection positive measures stability powers bandwidth separation 2026
site:arxiv.org fractional photon statistics hidden number discreteness quantum Ramsey spectroscopy characteristic function moment matrix positivity finite maximum photon
site:arxiv.org detection classical continuous vs discrete measurement delay apparent quantization Fourier interpolation trigonometric sum finite positive measures moments
site:arxiv.org moment space finite atomic moment matching Wasserstein distance noisy generalized moments Chebyshev superresolution limits
site:arxiv.org convex hull moment curve principal representation Tchebycheff system lower upper moment space nodes endpoint interior Markov Krein Karlin
site:arxiv.org "cosine" "Chebyshev system" arbitrary frequencies cos lambda positive zeros theorem operator sine system sign-regular Schoenberg
site:arxiv.org "sine" "Tchebycheff system" interval distinct frequencies eigenfunction oscillatory system Sturm first eigenvalues trigonometric zeros
"Sine functions" "Chebyshev system" frequencies sin(ax) positive real line argument Sturm Liouville zero theorem
"cosines" "T-system" arbitrary frequencies Chebyshev system sin ax pi interval exponential polynomials Sturm comparison
site:arxiv.org "Chebyshev systems" nonharmonic sines cosine determinant bounded argument pi eigenfunction different eigenvalues Chebyshev
site:arxiv.org optimal design Chebyshev coefficients moment variance estimator signal frequency finite interval superresolution positive measures bandwidth minimum support cancellation
site:arxiv.org "binomial" "even" "odd" super-resolution positive Fourier measures lower bounds Candès Donoho sine power finite difference
site:arxiv.org "binomial" "super-resolution" probability distributions support alternating sign equally spaced atoms near collision positive Demanet Donoho Morgenshtern
site:arxiv.org "binomial" "super resolution" nonnegative sources optimality indistinguishable measures condition number positive trigonometric polynomial
site:arxiv.org "binomial" "odd" "even" Fourier probability measures optical resolution separation photon number moment matching spatial imaging quantum interference
site:arxiv.org "Chebyshev system" "exponential polynomials" critical length purely imaginary interval largest frequency extended Bernstein
site:arxiv.org "Chebyshev systems" positive measures de Castro Gamboa T-system source support exact threshold necessary samples 2s+1
site:arxiv.org "moment spaces" endpoints weights index interior boundary Tchebycheff system 1/2 endpoint Karlin Studden moment representations
site:arxiv.org "T-system" "extended" superresolution positive source number of measurements rank support location identifiability
site:arxiv.org "Chebyshev polynomials" finite positive measure inversion cosine transforms sharp stability powers k exponential frequency positive superresolution testing
site:arxiv.org binomial distribution parity conditioned quantum phase estimation occupation mod binomial codes equal moments errors Fourier characteristic function
site:arxiv.org quantum error correction binomial codes photon number distributions even odd mean moments matched dispersive spectroscopy phase shifts
site:arxiv.org critical length sine and cosine frequencies extended Chebychev "π" analytic functions exponential polynomial Bernstein length interval b-a
site:arxiv.org "Markov functions" "AT-system" Chebyshev systems multiple orthogonal polynomials Stieltjes transforms divided differences Nikishin proof
site:arxiv.org "Nikishin" AT systems proof Theorem 1.1 two intervals touching Stieltjes transforms Chebyshev systems index
site:arxiv.org reciprocal sinc integral representation arccos sqrt(1−x^2) stieltjes transform pade approximation Chebyshev system arccos
"arccos" "Chebyshev system" square root multiple orthogonal polynomials Pade approximation inverse cosine polynomial arccos rational interpolation
"arccos" Stieltjes function arccos(x) / sqrt(1-x^2) integral cosh Padé approximation
site:arxiv.org Hermite Pade interpolation trigonometric functions sine cosine Chebyshev AT system Markov functions Delsarte
site:arxiv.org sparse spectral superresolution positive measures exact number real frequency irregular lowpass sampling non-equidistant measurements dual certificate discrete Fourier frequencies
site:arxiv.org nonuniform Fourier samples super-resolution minimal number measurements positive sources T system positive moments arbitrary samples trig nonuniform
site:arxiv.org Markov system Hermite-Pade Stieltjes transform trigonometric interpolation equidistant points derivative cosine superresolution
site:arxiv.org Hermite-Birkhoff trigonometric interpolation discrete frequencies regularly spaced zeros double cosine arbitrary frequencies pi positive measure
site:arxiv.org Nikishin Chebyshev system Laplace kernel Cauchy functions perfect touching supports Angelesco dimension proof
site:arxiv.org Chebyshev Hermite arccos Markov kernel rational approximation Zolotarev multiple orthogonality "arccos" sine cosine quadrature
site:arxiv.org noninteger Chebyshev polynomial arccos x cos integral representation cut negative line sin pi nu sinh nu u divided differences Stieltjes function
site:arxiv.org fractional Chebyshev polynomials second kind sinh interpolation derivatives positive absolutely monotonic functions hypergeometric Gegenbauer z>1
site:dlmf.nist.gov Chebyshev function hypergeometric cos z arccos hypergeometric sin z second kind 3/2 formula sine
site:dlmf.nist.gov Gauss hypergeometric derivatives 15.5.1 Euler integral 15.6.1 hypergeometric integral
site:arxiv.org total positivity strictly sign regular cosine kernel determinant real domain cosine pi totally positive noninteger bandlimited sin x y addition
site:arxiv.org Hermite interpolation cardinal Chebyshev systems Müntz cosine frequencies positive dual certificate equally spaced nodes Cauchy kernel multiple orthogonal polynomials
site:arxiv.org non-integer Chebyshev polynomials Stieltjes complete monotonicity hyperbolic sine ratio Yang Guo derivatives sinh(p arccosh(t)) positive definite
site:arxiv.org "Chebyshev functions" operator monotone cosh(p arccosh x) Pick function integral representation Chebyshev derivatives
site:arxiv.org generalized Chebyshev polynomial noninteger parameter matrix monotone derivatives ratio "sinh" cosh arccosh
site:arxiv.org total positivity cosh transform sign variation Chebyshev systems kernel sinh(x y) TP infinity
site:arxiv.org Fourier measurements positive measures arbitrary low frequencies sparse nonnegative sources identifiability dual certificate equidistant grid
site:arxiv.org superresolution continuous Fourier frequencies positive inverse moment problem minimum number samples unique discrete positive evenly spaced trigonometric Hermite dual polynomial
"sinh(xy)" "totally positive" kernel positive series generalized Vandermonde Chebyshev determinant Karlin
"total positivity" "sinh" kernel Jacobi polynomial sinh(xy) Cauchy-Binet powers generalized Vandermonde
site:arxiv.org "generalized Vandermonde" "totally positive" determinant distinct nodes integers Schur function
site:arxiv.org transition positivity "power series" totally positive kernel Cauchy Binet monomials generalized Vandermonde Chebyshev system lemma
site:arxiv.org Fourier cosine series cos(a x) coefficients noninteger sampling formula sinc Whittaker Shannon Poisson kernel trigonometric interpolation
site:arxiv.org bandlimited function real zeros integers nonuniform interpolation double-zero cosine positive combination polynomial Pólya frequencies
site:arxiv.org Hermite trigonometric sampling density arbitrary frequencies positive certificates Fourier phase characteristic functions integer values Chebyshev systems
site:arxiv.org "positive" "nonuniform Fourier" samples gridded sparsity positivity arbitrary frequencies unique super-resolution positive sources phase transition Nguyen
~~~

## Follow-up registered after the first run

The initial continuous fit with bump half-width .10 failed. At .05 it passed. The first program includes both, plus the registered path and precision checks and a conservative Pinsker bound. Follow-up question for the separated pair alone — can every allowed delay be simulated by randomized processing of one half-cycle bit? Use [the Blackwell comparison by garbling, p. 5](https://arxiv.org/pdf/1906.02838#page=5) and compare [Nitinawarat, Atia and Veeravalli, Prop. 1 and Remark 2](https://arxiv.org/pdf/1205.0858#page=4) on optimal asymptotic exponents for controlled binary sensing. Versions checked on arXiv. Look for an explicit finite-experiment kernel, check it against the stored phase grid to $10^{-12}$ and outside the permitted window. Compare the resulting data processing bound with the earlier one. No new experimental observations.

~~~text
Blackwell comparison binary experiments classical postprocessing Bernoulli dominance garbling likelihood ratio Blackwell theorem 1953 pdf
site:arxiv.org Blackwell dominance dichotomies binary experiments stochastic processing binary hypothesis testing ROC curves dominance
site:arxiv.org controlled sensing binary hypothesis testing optimal non adaptive Chernoff adaptive finite sample Blackwell ordering
site:arxiv.org quantum spectroscopy Ramsey phases Blackwell optimality binary signals interferometer binary hypothesis adaptive design
site:arxiv.org Ramsey clocks sampling times optimal delay two hypotheses adaptive maximal wait controlled inference cos theta Blackwell
site:arxiv.org "Blackwell" "adaptive" sequential experiment optimal adaptive hypothesis testing single dominating action binary signals
site:arxiv.org conditional distributions binomial parity matched moments Blackwell dominance quantum binomial codes statistical inference
site:arxiv.org quantum sensor dephasing discrimination two distributions characteristic function frequency noise optimum time equal prior Chernoff bound
~~~
