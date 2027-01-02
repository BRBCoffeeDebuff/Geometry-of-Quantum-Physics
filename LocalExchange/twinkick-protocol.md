# 69N · Can a single two-path comparison avoid an assumed maximum charge?

31 December 2026 UTC · [Source f46a4c01](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f46a4c01cfea2df1e286d0d383ecc5c3eccf75b7) · [Plan](../RESEARCH_PLAN.md)

## Target and simpler alternative

[69M](boundarykicks.md) fails for equal-step rotations on an unbounded spectrum. Screen a bounded **continuous** choice of kick strength. First ask for a high-branch test of D specified windows with random phase filters. Then challenge its necessity. If a selective rotation is available on a low excitation too, compare two independent low preparations directly, applying the same kick to one system or the other in the two arms. Can one dark-port count constrain concentration in a width-w interval about an unknown location? Assess all discrete menus, common reference offsets, independent timing noise, shared low charges, losses and clocks with finitely many settings.

## Screen

* [Durrett, Probability Theory and Examples §3.3, pp. 132–133](https://services.math.duke.edu/~rtd/PTE/PTE5_011119.pdf#page=141), book, uses the integral of one minus a characteristic function to control the tails of its law. Applied to the difference of independent copies, this already contains the key probability inequality. [Phase randomization §II, Lemma 2](https://arxiv.org/pdf/0903.1652#page=4), manuscript consulted, describes suppression using the characteristic function of random evolution times.
* [Rodeo algorithm, after Eq. (1)](https://arxiv.org/pdf/2009.04092#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.127.040505), gives the ancilla cosine-squared acceptance for an energy offset. The [2026 performance comparison, p. 4](https://arxiv.org/pdf/2602.05978#page=4), preprint consulted, analyzes random and engineered times. They filter relative to a target value. The difference operator on two systems is also a valid input for this earlier method. [Dorner et al., Eqs. (3)–(4)](https://arxiv.org/pdf/1301.7021#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.110.230601), give the probe overlap. Equivalent classical phases can produce the same fringe.
* [Sampling constraints, Theorems 1–2](https://arxiv.org/pdf/1004.4686#page=3), [IEEE TIT](https://doi.org/10.1109/TIT.2011.2146510), treat stochastic process spectra under minimum-spacing constraints. [Recurrence time, Theorems 1–2](https://arxiv.org/pdf/2604.14995#page=2), [published version](https://doi.org/10.1103/392k-bgpt), uses simultaneous recurrence for finite spectra. Here the roles of spectrum and settings are reversed. Keep the distinction between a finite number of draws and a finite menu of possible settings. Searched prior, related and subsequent work through accessible articles and indexed records. Treat the filter, tail method and recurrence as known. Assess only their utility for our inference.

## Test before implementation

Primary. Uniform kick t between 0 and 1/w in cycles per charge unit. The same t acts in both alternatives. Hold the prepared low law fixed independent of t. Reject the claim that every width-w interval has mass at most .8 for 13 or fewer failures out of 400 independent fresh pairs. All losses count as failures. Absolute bias budget .005, true alternative error .005 before bias. Require both one-sided risks below .001, retain a failed design. One primary comparison only. Use charge units w=1 in demonstrations. Include a broad mixture, a constant, small jitter, a widely spaced pair hidden by a finite menu and a deliberately correlated pair. Compare explicit controlled states to characteristic functions and independent quadrature. Tolerance $10^{-9}$ for algebra, five sampling standard errors. Seed 69014.

## Search log

~~~text
random sampling alias free spectrum arbitrarily high frequencies Shapiro Silverman Beutler point process nonuniform random sampling aliasing finite precision
quantum energy estimation random time filtering no upper bound spectral quantum phase estimation rodeo algorithm sinc filter continuous support eigenstate preparation
quantum eigenstate filtering random evolution times continuum unknown spectral norm multiple eigenvalues overlap quantum rodeo references
quantum spectral estimation time random continuous exponents random gaps return amplitudes incoherent averaging energy distribution spectral projector no norm bound
quantum clock tests controlled unitaries random time energy concentration interval survival probability certainty inverse characteristic function Levy concentration function
random Fourier features kernel hypothesis testing distribution tails phase estimation real line unbounded frequencies small ball Esséen concentration function
phase estimation finite precision aliasing uniform random sampling unbounded spectrum blind frequency estimation discrete times commensurable irrational
site:arxiv.org random phase estimation filter "Rodeo" spectroscopy algorithm Choi Lee eigenstate suppression time averaging 2026
site:arxiv.org quantum randomization phase estimation time evolution suppress coherence eigenpath traversal Boixo randomized time density characteristic function
site:arxiv.org interferometer quantum comparison "energy differences" identical copies characteristic function squared modulus reference free Ramsey spectroscopy survival probability diagonal purity distribution
site:arxiv.org two copies survival probability measuring "spectral form factor" controlled time evolution ancilla entropy energy distribution quantum simulator
site:arxiv.org "Loschmidt echo" quantum energy distribution characteristic function survival probability two copies time average inverse effective dimension
site:arxiv.org "concentration functions" Levy bounded integral modulus characteristic function probability lower bound inversion Esséen symmetrization
site:arxiv.org "alias-free" randomly sampled signals Shapiro Silverman arbitrary spectrum sampling nonuniform point processes
site:arxiv.org recurrence quantum finite times Dirichlet simultaneous approximation Poincare return finite precision incommensurate
site:arxiv.org "Rodeo" "several" eigenstates spectral filtering multiple target energy values measurement postselection 2026
"phase randomization" "Quantum state preparation" DOI Boixo Knill Somma 2009
"survival probability" "characteristic function" "energy distribution" integral squared Fourier transform time average quantum LDOS
"concentration function" "symmetrization" "characteristic function" upper tail probabilities Feller distribution inequality Fourier inversions
"two copies" "spectral form factor" measuring interferometer ancilla time reversal controlled experimental measurement SFF 2025 quantum
quantum physics dark port identical clocks difference total charge decoherence collective dephasing noise spectroscopy differential interferometry ancillary qubit
"two copies" "energy difference" quantum measuring characteristic function Ramsey energy variance quantum coherence energy gap estimating difference circuit
"randomized" "characteristic function" two sample tests normalized squared Fourier magnitude variance inverse problem large frequencies sampling distribution 2026
"Rodeo Algorithm Performance for Spectral Functions" 2026 DOI
"characteristic functions" "tail bound" 1 sin inequality probability X > 2/T lecture notes theorem tight convergence Fourier
"characteristic function" "tightness" sin integral bound probability 1 - characteristic function theorem Durrett |X| > 2
"characteristic function" difference iid "concentration function" lower bound L2 integral Levy spectral concentration probability inequality
~~~
