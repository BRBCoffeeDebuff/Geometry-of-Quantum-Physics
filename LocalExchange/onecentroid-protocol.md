# 89V · Can one measured spectral mean replace every line-strength calibration?

2 January 2027 UTC · [Source 63885407](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/638854071a1b44130159168267d28ed1bbdbb72d) · [Plan](../RESEARCH_PLAN.md)

## Claim and closest results

Keep the independent one-photon inputs and the calibrated sum projection $P$ in [89U](samepulse.md). Drop every assumption about the individual line probabilities, including full support within the chosen grid. Only the **pooled** mean line number should need checking. Let $\mu$ be its deviation from the band center in units of the uniform standard deviation. Let $\epsilon$ be the sum-projection rejection rate and $r$ the best common mean infidelity. Try for a uniform estimate $r\le1.01(\epsilon+\mu^2/4)$ if $\epsilon+\mu^2\le10^{-6}$ and replace the first term inside by $3\epsilon/4$ for pure inputs. Check whether the separate leading coefficients are necessary. Fixed carrier, complete receiver band with known equal spacings, product state conditional on the common origin. Frequencies are identified spectroscopically, without a law relating energy to frequency.

* [Bhat, Theorem 2](https://arxiv.org/pdf/quant-ph/0409032#page=5) and the [89U screen](samepulse-protocol.md) give the exact geometric sequences allowed by the accepted subspace. Matching their mean to the band midpoint fixes the tilt by strict monotonicity. Treat exact uniqueness as a corollary. The question is quantitative stability at arbitrary finite dimension, including mixtures.
* An equivalent classical problem is random redistribution of two quantities at fixed sum. [Cao, Jabin and Motsch, Math. Models Methods Appl. Sci. 33 (2023)](https://doi.org/10.1142/S0218202523500185), [§3.3, Proposition 3.2, Eq. (3.5) and Theorem 4](https://arxiv.org/pdf/2104.01302#page=17), study Wasserstein convergence to an exponential on the positive half-line. Here the finite upper wall truncates the available splits. We need a one-step residual bound between two different input distributions and a fixed uniform target using the mean of the two together. Use the cumulative sums of the distribution errors and examine the overlap of the rows obtained by shifting an input one step. [89K](resplit.md) gives the subsequent local estimate.
* Also searched for stability via the functional equation for exponentials, conditional uniformity characterizations, constrained exchange models and Hankel fitting. The [rank-one Hankel optimization, Thm. 3.1](https://arxiv.org/pdf/2004.11099#page=7) is a different loss. Public manuscripts, abstracts and indexed forward references only. A missed match remains possible.

## Predeclared checks

Enumerate the finite redistribution kernel and compare with a cumulative-difference formula and the actual spectral marginals of arbitrary product inputs. Compare sharp response to common exponential tilt with mismatched means and the [89U](samepulse.md) mixed and pure limiting examples. Search all integer histograms of small total size, plus concentrated endpoints, missing lines, unbalanced slopes and randomly mixed spectra. Test pooled centering, the nonlinear residual and the bound in their specified regimes. Compare quantum rejection from sums of squared amplitudes with conditional variances and measure infidelity by a refined phase grid. Reserve $d=2,37,127$ and an exact zero bin. Absolute numerical tolerance $10^{-9}$ with angular grid allowances as in 89U. Seed 89022. Test the need for independence and for retaining the mean, including a product geometric law with no rejections and an entangled state centered perfectly.

Primary instrument calculation at $d=17$. Split a prospective study into independent rejection trials and one randomly selected arm per fresh trial measured in the frequency basis. Allocate 0.005 each to a one-sided rejection bound and a two-sided mean bound. With zero flags use 20 million trials, efficiency lower bound 0.8 and probability error allowance $10^{-8}$. With measured mean exactly central use 100 million trials and absolute systematic allowance 0.00005 in units of the uniform standard deviation. Calibrate the two instruments separately. Keep lost records by bounds. Report the cost even if unattractive. Other examples are diagnostic.

## Search log

~~~text
site:arxiv.org kinetic uniform redistribution process bounded interval truncated exponential stationarity KMP entropy dissipation spectral gap Hellinger Cercignani
site:arxiv.org quantitative stability kinetic exchange wealth uniform redistribution equilibrium exponential entropy production mean field KMP distribution convergence variance Maxwell
site:arxiv.org discrete uniform reshuffling model of money wealth exchange geometric equilibrium rate of convergence entropy dissipation functional inequality
site:arxiv.org Hellinger stability geometric random variables approximate uniform conditional on sum characterization exponential memoryless property independence estimates Renyi
site:arxiv.org stability uniform split characterization geometric distribution given sum of two iid random variables conditionally uniform fixed mean approximate Waring exponential distribution
site:arxiv.org truncated geometric law sum conditional distribution discrete flat iid characterization stability exponential family approximate finite support uniform given sum
site:arxiv.org uniform redistribution bounded wealth cap model restricted to unit interval kinetic Boltzmann exchange limiting uniform entropy gap constants
site:arxiv.org "uniform reshuffling" cap constrained wealth redistribution bounded symmetric upper bound geometric equilibrium
site:arxiv.org KMP "bounded" spectral gap microcanonical exchange dynamics truncated exponential uniform gap two sites heat bath lower bound
site:arxiv.org energy redistribution thermalization exponential fixed mean coercivity of entropy Hellinger spectral gap uniform 1D wealth Kac
site:arxiv.org quantitative stability "Hankel" near geometric sequences approximate exponential sequences conditional distribution Hellinger probability rank-one fixed mean
site:arxiv.org matrix near diagonal shift invariance rank-one approximated by exponential Hankel angular uniform stability Cadzow dimension independent centered energy
site:arxiv.org "Carleman" "mean" entropy probability distributions exponential geometric "Cercignani" approximate equation convolution
site:arxiv.org characterization geometric distribution conditional on sum uniform distribution Renyi discrete entropy stable geometric random variables fixed mean average
site:arxiv.org projection on fixed total energy uniform mixing equilibrium tensor powers sum local distribution unit interval Kac exchangeable marginals
"uniform reshuffling" model discrete geometric distribution bounded support convergence sampling Ma Cao entropy inequality fixed point
"reshuffling" uniform exchange saving particles discrete Markov dynamics geometric equilibrium uniform redistribution econophysics Cao entropy mathematics
"upper bound" wealth exchange geometric equilibrium cap measuring money asset transfer equal split uniform reshuffling discrete quasi linear
site:arxiv.org "uniform reshuffling" discrete kinetic model geometric fixed point contractive Wasserstein coupling
site:arxiv.org kinetic exchange models "uniform redistribution" "Wasserstein" equilibrium entropy convergence Cao coupling geometric
site:arxiv.org "uniform reshuffling" bounded law money random exchange convergence entropy production restricted sums mean wealth
"characterization" "geometric distribution" "conditional distribution" uniform given sum of two independent random variables Galambos stability
"geometric distribution" conditional on sum "stability" characterization independent random variables truncated geometric power series discrete uniform given sum two variables
"characterization" "exponential" uniform conditional distribution given sum stability Lukacs exponential quantitative theorem iid
"stability" "characterization" exponential geometric distribution conditional mean sum partial sums independence uniform split two independent independent identically distributed quantitative
"rank-one Hankel" dimension independent stability angle uniform near exponential fixed mean shift matrix projection Frobenius quantitative inverse
site:arxiv.org Cauchy Pexider quantitative stability L^2 exponential equation approximate exponential bounded interval L2 Olver
site:arxiv.org "exponential functions" "Cauchy-Pexider" approximate stability nonlinear L2 products constrained interval Christ
site:arxiv.org "Boltzmann" "Hellinger" equilibrium entropy production spectral gap restricted kinetic wealth exchange bounded income model redistribution
site:arxiv.org stability exponential equation restricted domain finite interval approximate additivity local Hyers Ulam Jensen truncated interval bounded errors
"exponential functional equation" stability "bounded interval" Hyers Ulam Cauchy Pexider local restricted domain exact
"conditional distribution" "geometric distribution" geometric conditional on sum uniform Lukacs discrete iid probability characterization Feller Regressions conditional uniform
site:arxiv.org optimal transport "uniform reshuffling" "discrete" wealth exchange Wasserstein bounded spectrum 2026
site:arxiv.org "reshuffling" discrete wealth distribution Boltzmann geometric equilibrium 2025 propagation chaos exchange
site:arxiv.org rank-1 Hankel phase amplitude exponential sequences stability uniform rank-one fixed mean power spectral leakage normalized shift invariance approximate ESPRIT
site:arxiv.org Hausdorff-Young interval extremizers "exponential" approximate multiplicative Cauchy functional equations Christ complex bounds Jensen Hellinger
site:arxiv.org "discrete" Hellinger distance "geometric" characterization stability discrete memoryless distribution geometric condition residual life
site:arxiv.org geometric distribution memoryless "stability" univariate Geometric law conditional survival function Renyi
stability of geometric characterization geometric distribution almost lack of memory property on nonnegative integers discrete exponential stability Kolmogorov metric
site:arxiv.org truncated memoryless property lack of memory geometric distribution interval equality conditional shift stationarity approximate equilibrium
site:arxiv.org "uniform reshuffling" contraction "Wasserstein" discrete bounded redistribution KMP coupling mean field cutoff stationary
"uniform reshuffling" "Cao" convergence rate entropy dissipation published DOI kinetic
site:arxiv.org "Doeblin" "Wasserstein" ergodicity transition kernel mean preserving Markov chain zero first moment second eigenvalue one dimensional contraction
site:arxiv.org "Wasserstein" "exchange" kinetic conservation uniform bounded random redistribution opinion kinetic entropy finite alphabet contraction Dobrushin
site:arxiv.org constrained wealth bounded interval redistribution "uniform" kinetic mean equilibrium truncated exponential random uniform crossover
site:arxiv.org wealth distribution discrete money "upper bound" maximum holdings bound geometric distribution random coins energy bounded market entropy
site:arxiv.org "uniform redistribution" KMP coupling finite capacity uniform conditional mass exchange mean field Dirichlet forms
site:arxiv.org interval quantum many body Bose Hubbard Motzkin chain pair redistribution local frustration free gap truncated geometric mean-field spectral gap
site:arxiv.org geometric conditioned sum uniform heat bath bounded compositions Markov chain spectral gap cap on number exclusion process log concave
site:arxiv.org "discrete uniform" "reshuffling" equilibrium geometric distribution Lanchier money coupling pooling redistribution stationary distribution
~~~
