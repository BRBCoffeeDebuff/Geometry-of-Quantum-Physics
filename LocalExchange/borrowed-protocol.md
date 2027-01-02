# 76D · How long can a reused store hide correlations between deposits?

1 January 2027 UTC · [Source f873ba05](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f873ba051ec3c81146e8dde763eecb09fae3c51b) · [Plan](../RESEARCH_PLAN.md)

## Screen and smallest claim

[76C](samebath.md) explains borrowing with one thermal preparation. Try reusing the very same finite store for a train of sharp-energy inputs with no fresh reservoir or unmeasured output. Can individually variable deposits remain uncorrelated? Seek a sharp finite horizon, a saturating autonomous contact and one signed test that avoids selecting a lag after looking at the data. Ask separately what happens without sharp inputs.

* [Janson, Eqs. (1.1) and (1.5)](https://arxiv.org/pdf/1312.1563), [J. Appl. Prob. 52](https://doi.org/10.1239/jap/1450802758), treats stationary sequences with independence beyond a fixed range and degenerate asymptotic variance. The finite variance expansion and telescoping are elementary. A bounded reservoir supplies a direct bound on every block, even for periodic sequences with correlations at arbitrarily large lags. Our issue is the first nonzero lag at a known per-step variance and known store width.
* [Vaccaro et al., p. 2](https://arxiv.org/pdf/1804.05154#page=2), [J. Phys. A](https://doi.org/10.1088/1751-8121/aac112), explain correlations on reusing a coherence reservoir. [Barra, abstract](https://arxiv.org/abs/2205.09835), [Entropy](https://doi.org/10.3390/e24060820), studies efficiency fluctuations in a repeated-interaction battery. [65G](clockreuse.md) tracks clock degradation and [67D](paidpairs.md) tests overdraw on active sequences. None of those arguments is needed to assume a stochastic rule for the individual action.
* Search included stationary increments, variance growth, hyperuniformity, bounded discrepancy, noise shaping, charge counting, phase codes, reused batteries, later citations and classical analogues. Public abstracts, indexes and available papers. No priority claimed for the variance bound. The target is its finite interpretation with an explicit energy-conserving receiver and missed-event controls.

## Frozen comparisons

Take input 2 every time and a reused store with energy range 1. Target individual deposit variance 1/8. Try to conceal all pair correlations for the first seven lags, and seek the exact limit at general variance. Check the full stationary classical sequence and an implementation by the same energy-conserving unitary on a fresh signal and meter each time. Verify matrix evolution against direct histories and the finite variance expansion to $10^{-9}$. Try a reset between pulses, a fresh reservoir, ignored misses, timing information stored in degenerate states and variable input energy. Compare the two-state contact of [76C](samebath.md). Use no unobserved intervention in the reused experiment. Any implication for a universal action must address rescaling.

Primary test uses one uniformly random distinct pair in each independent train of length 16. At $2^{20}$ trains, use a single one-sided bounded mean at risk .001 with .0005 absolute bias allowance in units of the squared width to reject zero correlation. Include every pulse. Simulate 20,000 experiments with seed 76004. Other variants, including selected lags, are exploratory.

## Search log

~~~text
bounded stationary partial sums zero correlations finite lag variance coboundary m-dependent stationary sequences Janson
bounded discrepancy pairwise independent stationary variables bounded partial sums block variance autocovariance negative covariance telescoping constraints
site:arxiv.org hyperuniformity bounded variance partial sums anticorrelation structure factor conserved random increments sum rule hyperuniform process
site:arxiv.org finite battery repeated interactions time correlations repeated catalysts energy variance fluctuations work battery covariance individual cycles
site:arxiv.org quantum repeatable catalyst successive uses energy correlations no broadcasting asymmetry work fluctuations energy ledger catalytic coherence
bounded quantization error feedback sigma delta finite lag whiteness correlation quantization noise first order power autocorrelation bound
site:arxiv.org "pairwise independent" "partial sums" bounded discrepancy counterexample uncorrelated random variables
site:arxiv.org stationary sequence "bounded partial sums" coboundary variance telescoping correlated processes
finite block autocorrelation first zero lags window partial sum variance sharp bound triangular sequence hyperuniform stationary bounded reservoir
"On degenerate sums of m-dependent variables" DOI Janson 2015
"Is coherence catalytic" output correlations Vaccaro qubits repeated interactions correlations memory
site:arxiv.org autocovariance "zero correlation zone" periodic binary sequence first zero lags pulse difference sparse autocorrelation shift
site:arxiv.org temporal hyperuniform energy fluctuations shot noise zero frequency current correlation charge conservation electron finite dot bounded amount charge counting statistics
site:arxiv.org variance battery current fluctuations bounded storage negative correlations repeated interactions 2025 2026
~~~
