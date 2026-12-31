# 42R · Can the paired law be a quantum current readout?

29 December 2026 UTC · [Source d39a1cc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d39a1cca56f44f1de117c59c3e337def2e3a10e9) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[42P](chords-proof.md) passed Euclidean reflection and all tests using mutually distinct times. Ask for one quantum state whose **linear** current readings have those full characteristic functions for every real smearing. Require a nonzero, independently calibrated commutator proportional to $\int h g'$. Compare the calibrated vacuum and a commuting random signal. Is a different nonzero calibration enough to save the law?

* [The quantum Bochner theorem, item 5, p. 15](https://arxiv.org/pdf/1911.06555#page=15) requires positivity with a phase factor. [30W](../Absorption/bracket-proof.md) and [30X](../Absorption/grid-proof.md) already use homodyne statistics to bracket compatible symplectic scales. They use another law, a one-particle mixture and many angular settings.
* [Massar and Spindel, Phys. Rev. Lett. 100, 190401, Theorem 1, Eqs. (16)–(19)](https://arxiv.org/pdf/0710.0723#page=4) give a unitary uncertainty relation including the phase $\pi$ limit. [Complementarity for anticommuting observables, p. 2](https://arxiv.org/pdf/1010.2012#page=2) uses positivity of a squared linear combination. Take this inequality as prior and specialize to bounded cosine scores with phase error. Ordinary minimum-uncertainty Gaussian uniqueness at the known vacuum scale is also prior work.
* [Ivanov and Levkivskyi, Fig. 1 and surrounding discussion](https://arxiv.org/pdf/1507.07896#page=1) treat the change from integer counting to bosonization with physical smearing. [42P's screen](chords-protocol.md) includes the reciprocal-square compact phase action. [40T §2](lightline-proof.md#2-the-geometric-step-needed-to-recover-intervals) already uses a logarithmic cutoff to remove one boundary point. Test whether two opposite phase turns, together with small-cost conjugate probes, exclude the entire positive scale range.
* Checked indexed open texts and references on Weyl inequalities, oscillator states, current algebra, counting windows and infinite divisibility. The exact intersection for this paired law remains the project question. Coverage incomplete. No priority claim.

## Fixed comparison

1. Use the noise normalization of 42P and commutator $2i\kappa\int h g'$. Try to exclude all $\kappa>0$ for every fixed jump size $a>0$ by a two-probe test. Give a quantitative bound on the size of its time supports. Test separately the limits $a=0$ and $\kappa=0$ and do not infer practical resolving power from a singular limit.
2. For a finite illustration choose one period and the sine and cosine profiles of height $1/\sqrt2$ in the corresponding compact coordinate. Unit $\kappa$, $a=6$, efficiency .96 via independent vacuum loss. Use the observed cosine of just one randomly selected reading per launch. Allow .01 radian error in the calibrated half Weyl phase and .005 total bias in the mean score. Set the decision midpoint after bias allowances, with one-sided error .01. Compare with a true quantum vacuum, a classical commuting signal, split copies, and loss. Other settings are diagnostic.
3. Compute the endpoint integral and Fourier series independently, including $a=1,2,4,6$ and held-out 8 and 12. Target absolute $10^{-6}$ at the finest resolution. Run independent sampling at the primary point with seed 4213, flag discrepancies over four standard errors, record unresolved cases. Distinguish true periodic modes from truncating an open time axis.

## Queries

~~~text
1 site:arxiv.org quantum Bochner theorem characteristic functions finite conditions quantum state witness homodyne optical quadrature measured characteristic KLM positive definite twisted phase
1 site:arxiv.org finite positive type quantum Bochner test homodyne physicality incompatible Wigner functions Narcowich O'Connell Kastler Loupias Miracle Sole
2 site:arxiv.org verification vacuum fidelity mean photon number homodyne two quadratures non-Gaussian state trace distance vacuum energy witness bound
2 site:arxiv.org bosonic bounds trace distance vacuum energy photon number fidelity Gaussian target witness homodyne
3 site:arxiv.org uncertainty relations unitary operators Weyl displacement characteristic function position momentum Weyl commuting products compact observables cos bounded inequalities certainty
3 site:arxiv.org stronger uncertainty relation variance of momentum cosine characteristic function position unitary parameter Hermitian operator variance sine Robertson Judge Jackiw periodic
4 site:arxiv.org minimum uncertainty saturating Heisenberg Gaussian uniqueness quantum covariance pure gaussian minimum uncertainty stability hermite functions near vacuum
4 site:arxiv.org uncertainty inequalities non-gaussianity non Gaussian states uncertainty area purity exact lower bound quadrature Weyl
5 site:arxiv.org chiral local current covariance quantum Bochner algebra vacuum quasi-free state dominating gaussian functional CCR Lévy-Khintchine jump exponent quantum covariance non gaussian infinite divisible
5 site:arxiv.org quantum infinitely divisible states Weyl canonical commutation relations Gaussian component satisfies uncertainty non-Gaussian KLM algebra
6 site:arxiv.org anticommuting Weyl operators uncertainty relations characteristic function sums squared displacement operator cos commensurate phase Massar Spindel modular variables
6 site:arxiv.org anticommuting unitary operators unitary uncertainty inequality Weyl unitaries characteristic function bound two pi phase
7 site:arxiv.org positive characteristic functions phase Weyl algebra current bosonization U(1) Kac Moody central extension compactified loop characteristic functional non normal state thermal algebra
7 site:arxiv.org quantum positive type characteristic function symmetric Levy jump activity CCR Weyl state Gaussian part sufficient quantum stochastic positivity
8 site:arxiv.org U(1) current algebra infrared logarithmic cutoff capacity Weyl implementability nonregular Bose fields loop group current charged soliton point interactions H1/2 energy winding
8 site:arxiv.org Schwinger term quantization current algebra infinite divisibility CCR vacuum chiral current full counting electron phase action
9 site:arxiv.org charge vacuum fluctuations smoothed counting window Fermi sea full counting non gaussian determinants sharp switching chiral current Levitov integer periodicity zero poisson phase differences short time bosonization cutoff
9 site:arxiv.org bosonization failure fermion number operator characteristic function Fermi edge 2pi periodicity smearing interval full counting chiral
10 site:arxiv.org winding number energy fractional Sobolev H1/2 Blaschke factor energy half harmonic maps lower bound integers degree 1 Ginzburg Landau
10 site:arxiv.org conditional positivity coherent states Schoenberg twisted positive definite kernel Weyl CCR canonical commutation relation coboundary
11 site:arxiv.org "quantum Bochner" central limit theorem Becker Cushen lemma bosonic characteristic function
11 site:arxiv.org anticommuting operators squared expectation sum complementarity Weyl unitaries U V massar relation convex Bloch unitary states
12 site:arxiv.org full counting statistics smooth boundaries counting phases bosonization Ivanov Levkivskyi integer charge sharp smeared crossover Fisher Hartwig
12 site:arxiv.org chiral counting fermion full statistics bosons smooth chiral edges interval smearing boundary integer spectrum exact exponential
~~~
