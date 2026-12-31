# 63R · Do independence and grouping fix the frequency weights without a quadratic detector law?

31 December 2026 UTC · [Source 8bef4523](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8bef4523115bbb03e2fd163da86200b484e29052) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior screen

Start from [63Q](closest.md). The incident amplitude has a normalized squared norm in each frequency interval. This is a property of the wave geometry. Its conversion into probabilities for mutually exclusive spectral records is the open step. Define a response on **compactly supported densities** on the positive frequency axis. Supply the same map for every multiplicity, including a meter of total frequency. Require preservation of spectral support, stability under small integrated changes of input power on a bounded band and consistency of independent preparations with grouping by their sum. Ask what this leaves free. Distinguish coarse graining of outcomes from assuming additivity directly in squared amplitude.

* **Exact discrete result found.** [Sandomirskiy and Tamuz, Theorems 1 and 2, Corollary 1.1 and p. 6](https://arxiv.org/pdf/2307.11372#page=3), [Mathematische Annalen, 2025](https://doi.org/10.1007/s00208-025-03263-x), classify all support-preserving convolution endomorphisms of finitely supported distributions on the nonnegative integers, integers and rationals. Their observation on p. 6 handles continuous maps on finitely supported real measures and explicitly discusses open variants. The residual normalized exponential tilt and its determination from one nontrivial input are prior. Do not present that as a discovery here. Their input in thermodynamics counts states. Ours is the incident wave's frequency norm.
* The prior result assumes ideal atoms on the input side. Here exact lines and an action meter can both be unavailable. Check an extension via convolution with a narrow **physical density**, requiring continuity only for inputs in the density class. Compare the earlier [36A](../OpticalStates/rays-proof.md) assumptions of independent calibrated number tests, a wave probability Gram kernel and circuit positivity. [Masanes, Galley and Müller](https://doi.org/10.1038/s41467-019-09348-x) impose finite state estimation and consistency of arbitrary composites. See [critique](https://doi.org/10.22331/q-2025-05-20-1749) and [reply](https://doi.org/10.22331/q-2025-01-14-1592). [Zhang, discussion of additivity](https://arxiv.org/pdf/2603.06211#page=3), [published](https://doi.org/10.1103/mqy7-s2db), concerns what is imported into probability derivations. This is a narrower problem of one marginal.
* Searches span functional equations, convolution, sufficiency, energy sectors and Born alternatives. Public citation search is incomplete. No priority claim for the extension. Do not infer a microscopic temperature from an exponential.

## Before calculating

Use two disjoint bands of identical internal shape separated by angular frequency $d$. Hold the wave power fraction in the low band at 0.7 and compare standard weights, an exponential with $\beta=\log2$ in inverse frequency units, and squaring the spectral density before normalization. Compare $d=1$ with held-out $d=0.5,2$, merge the middle two alternatives in a pair and vary the width. Check dissimilar preparations as well as identical copies. Try a response that passes repeated copies alone. Compare analytic two-band integrals with independent grid convolution, resolve within-band shapes separately, and require $10^{-8}$ on exact identities after refinement. Save any broken variants.

Use one-excitation product inputs with ideal frequency sorting and all trials counted. The conventional predictions use ordinary squared amplitudes, which also describe normalized wave powers. Use 10,000 independent trials per setting for the lower-band event at three separations and the lowest of three sum bands for two copies at $d=1$. Include all missing and extra detections in a 0.01 bias bound, score invalids as zero. Reject any of the four predicted means in a specified model if the absolute discrepancy exceeds 0.035. Alternative values are fixed before the test. Separate the cost of interpreting calibrated incident power from counting events.

## Search log

~~~text
site:arxiv.org Born rule energy superselection rule probabilities conservation product states frequency sectors noncontextuality composition derivation Born rule
site:arxiv.org Born rule noncontextuality probability assignment conserved sectors Gleason theorem direct sum superselection weights coherent states
site:arxiv.org derivation Born rule no signaling independent preparations coarse graining power law tensor product measurement Masanes Galley Mueller 2026
site:arxiv.org "Born rule" reweighting exponential tilt alternative probabilities conservation Hamiltonian energy eigenstates Gibbs
site:arxiv.org uniqueness exponential tilting natural exponential family sufficiency conditional on sum product measures Esscher transform additive statistics characterization
site:arxiv.org conditional distributions sum independent identical variables natural exponential family characterisation same bridges random walks exponential change measure
site:arxiv.org deriving Gibbs states from complete passivity functional equation energy conservation arbitrary Hamiltonian equilibrium uniform weights equal energies
site:arxiv.org "Born rule" axioms invariant effects superselection probabilities symmetry noncontextual sector weights conservation laws unitary fine graining 2026
site:arxiv.org compression of probability convolution support preserving maps distributions on real numbers homomorphism normalization Esscher transform
"convolution" "support preserving" endomorphisms probability measures discrete convolution multiplicative mapping probability generating functions transformations Esscher
"convolution homomorphisms" probability measures real line support preserving semigroup probability distributions exponential tilting
site:arxiv.org homomorphisms convolution probability distributions monotone support preservation measure endomorphisms asymptotic stochastic order additive statistics
site:arxiv.org "additive statistics" independent random variables certainty equivalents monotone additive statistics Mu Pomatto exponential
site:arxiv.org probability generating polynomials "support" transforms convolution homomorphism real zeros nonnegative coefficients additive endomorphism polynomial semiring
common conditional distribution of independent random variables given sum exponential family tilt uniqueness sufficiency likelihood ratio Fisher characterization
site:arxiv.org "measurement postulates" derivation Born rule critique 2026 Masanes Galley Muller noncontextuality product measurements
site:arxiv.org Born rule reconstruction Gleason theorem superselection centre von Neumann algebra central projections probabilities type II optical
site:arxiv.org quantum theory Born rule non-Born superselection energy selection rules probabilities Gleason weights derivation 2025 2026
"support-preserving" "convolution" semigroup homomorphism probability measures tilt distributions compactly supported Tamuz
"support preserving" "convolution" probability Tamuz stochastic tilt "semigroup" homomorphism
site:arxiv.org "support-preserving" probability measure homomorphism support preservation semigroup convolution Esscher tilt probability
site:arxiv.org "convolution" "endomorphisms" probability measures finitely supported polynomials semigroup additive statistics exponential tilting stochastic characterization 2026
site:arxiv.org "convolution" "Tamuz" probability measures "tilting" additive support preserving transformation
site:arxiv.org "support-preserving" probability "polynomial" endomorphism coefficients convolution distributions multiplicative maps
site:arxiv.org "support-preserving" "probability measures" convolution additive homomorphisms exponential tilting
site:arxiv.org reweighting probability distribution independent sums biased beliefs prediction exponential transformation tilting risk additive property updating non-bayesian distribution
"On the origin of the Boltzmann distribution" Tamuz convolution semigroup conjecture 2026 journal DOI
"support-preserving endomorphisms" convolution semigroup Boltzmann Tamuz "conjecture" real line 2026
"support-preserving" "Boltzmann distribution" endomorphisms arxiv finite measures Tamuz conjecture resolved distorted probabilities
"support-preserving" "Tamuz" polynomial convolution Esscher conjecture "compactly supported" 2026
"On the origin of the Boltzmann distribution" Born rule quantum probabilities Tamuz Chalopin
site:arxiv.org "support-preserving" "Boltzmann" probabilities convolution 2307.11372 polynomials endomorphism semigroup 2026
site:arxiv.org Sandomirskiy Tamuz probability distributions product Boltzmann independence energy convolution compactly supported continuous densities axiomatization extension
"On the origin of the Boltzmann distribution" independent systems density of states continuous real energies interpretation quantum mechanics 2026 criticism
"Sandomirskiy" "Tamuz" "Boltzmann" continuous probabilities weak continuity coarse graining independent axiomatic density of states 2026
extension convolution homomorphisms L1 probability densities multipliers ideal measure algebra approximation identity Wendel positive support endomorphism semigroup
"convolution" "endomorphisms" absolutely continuous probability density laws support tilt Cauchy weak continuity compact measures extension spectrum
site:arxiv.org Boltzmann distribution convolution exponential reweighting spectral probability energy conservation Born's rule quantum Gleason noncontextual external field 2026
~~~
