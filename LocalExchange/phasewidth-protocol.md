# 89D · Can a more elaborate coherent probe beat a straight phase rotation?

2 January 2027 UTC · [Source 012fe619](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/012fe61940f554bdfa62d4e7eea3d133c2cd79bf) · [Plan](../RESEARCH_PLAN.md)

## Narrow comparison

Keep a shift x fixed within each fresh launch. Allow any finite controlled probe from [85Q](numberturn.md), arbitrary ancillas counted in the joint generator, and any final measurement. Fix the integrated spectral width W per launch. Compare two known distributions over half-step spaced inputs. First randomize the sign of the [89C](shortangles.md) folded binomial example with one independent fair coin per launch. Then consider the nonnegative unfolded binomial of order 2M on the same interval. Ask for the largest absolute event probability difference. Test whether a single straight rotation is optimal and whether this makes its bit sufficient for **every** decision. Remove sign randomization on exactly the original 89C pair as a control.

## Priority screen

* **The extremal inequality is prior work.** [Aleksandrov and Peller, §5 Eqs. (5.2)–(5.3)](https://arxiv.org/pdf/1003.3982#page=17), [Indiana Univ. Math. J.](https://doi.org/10.1512/iumj.2010.59.4345), give Bernstein's sine bound and its sharp iteration for finite differences of entire functions of bounded type on the line. Their Theorem 5.17 applies it to unitary perturbations. Use the scalar version directly after the controlled-probe growth estimate in [85Q](numberturn.md). The physics comparison concerns realizing equality, signs and the limits of a single sufficient record.
* [Van Dam et al., Eqs. (5)–(6)](https://arxiv.org/pdf/quant-ph/0609160#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.98.090501), give the polynomial method for fixed phase calls under general processing. [Nair et al., Thms. 1–2](https://arxiv.org/pdf/1206.0673#page=5), [PRA](https://doi.org/10.1103/PhysRevA.86.022306), treat symmetric phase identification with a photon budget. [Zhu et al., Thm. 1](https://doi.org/10.1038/s41534-026-01182-6) treat recognition among axes, with an unknown evolution angle. Here the generator is controlled and the two hypotheses specify mixtures of scalar multipliers.
* [Quantum state filtering](https://doi.org/10.1103/PhysRevLett.90.257901) and [unambiguous mixed-state discrimination, Thm. 1](https://arxiv.org/pdf/quant-ph/0410073#page=3), [Phys. Lett. A](https://doi.org/10.1016/j.physleta.2005.12.097), motivate a one-sided zero test. Compare the exact processing in [89C](shortangles.md), which applies to cosine settings alone. Public text and preprints checked. No priority claim for this application or construction.

## Predeclared checks

Compare direct density matrices, their trace distance and an explicit two-port readout against the finite difference bound. Use M=1,2,3,7 at a half-cycle, shorter widths, held-out nonuniform segments and a full turn. Include zero coupling, persistent common sign vs known positive sign, input-dependent coupling outside the model and a dark test with a zero on every integer. Test a disordered multi-axis probe by two independent exponentiation methods including a three-level case. Require probability and norm errors below $10^{-10}$ absolute. List the sample budget for an operational contrast, allow bias, report residual failures and avoid extrapolating a single-launch optimum into an adaptive sampling theorem.

## Search log

~~~text
"Bernstein" "finite differences" entire functions exponential type sine Duffin Schaeffer Boas sup norm translations inequality
site:arxiv.org "entire functions" "finite differences" "Bernstein" type sine bounded differences sin operator
site:arxiv.org "Riesz" Boas Bernstein difference inequality entire functions sine sin Bernstein space
site:arxiv.org "Duffin" "Schaeffer" Bernstein stronger inequality entire functions exponential type real valued sin
site:arxiv.org "sin" "norm" "modulus of continuity" trigonometric polynomials Bernstein exact inequality stechkin
site:arxiv.org Bernstein inequality sharp entire functions translation bound derivative phase arcsin subspace bandlimited
site:arxiv.org "discrimination" quantum Hamiltonian continuous phase distributions estimation phase query algorithms distinguish distributions polynomial method trigonometric norm lower bounds
site:arxiv.org optimal phase discrimination between two probability distributions quantum strategy Bayesian unitary discrimination channels phase estimation multiple queries quantum signal processing
site:arxiv.org discrimination random phase noise phase averaging probe repeated fixed phase same channel data processing time control Hamiltonian bound Helstrom
site:arxiv.org binomial parity distinguish quantum algorithms continuous query polynomial method odd even mixtures Hamiltonian count Hamming weight lower bound adversary
site:arxiv.org phase shift channel discrimination prior distribution query complexity nonadaptive quantum algorithms phase estimation polynomial equivalence
site:arxiv.org quantum metrology parity signal finite differences superresolution Hamiltonian spectroscopy distinguish frequency distributions coherent spectroscopy quantum Fisher information adversary
"Functions of perturbed unbounded" "Operator Bernstein type" Aleksandrov Peller doi journal
"Bernstein" "sin" "Aleksandrov" exponential type entire finite differences Boas operator sine sharp theorem Szego
site:arxiv.org "phase estimation" optimal phase function prior discrimination Bayesian arbitrary quantum queries Fourier polynomial condition unknown phase value hypothesis testing control
site:arxiv.org "phase discrimination" testing channels random rotation probability distribution unknown parameter sequential parallel coherent qubit query complexity quantum phase estimation QSP
site:arxiv.org quantum signal processing optimal cost Bayesian discrimination single qubit gates hypotheses unknown angle distribution noncommuting controls lower bound phase oracle
site:arxiv.org binomial codes phase rotation discrimination alternative parity characteristic function logical state distinguishability bosonic modes
site:arxiv.org "parity" "phase estimation" even odd binomial oracle discrete number coherent measurement lower bound quantum counting
site:arxiv.org "discrimination" superresolution distinguishing prior distributions phase boson coded pulses difference open quantum systems engineered odd binomial
site:arxiv.org optimal Hamiltonian learning phase distribution distinguish K-L coherent control query model multivariate polynomials continuous evolution distinct phases unitary
site:arxiv.org Hamiltonian discrimination time limited unknown coupling parameter probability distributions interval exact minimum optimally distinguish superposition queries spin sensors
site:arxiv.org quantum sensing mixture Hamiltonian estimation timing sensing single spin ensemble coherent interrogation frequency distributions statistical discrimination random unitary signal strength
site:arxiv.org "phase" discrimination testing unknown frequency distributions qubit probe arbitrary control Bayesian hypothesis unitary detection trigonometric polynomials
site:arxiv.org "power" "parity" binomial alternate sign "quantum" adversary method Hamming weight Hamiltonian counting continuous query Bernstein inequality
site:arxiv.org quantum phase estimation optimal arbitrary cost function reduction to trigonometric polynomial quantum algorithms phase shifts numerical Fejer
site:arxiv.org "phase estimation" sinusoidal trigonometric polynomial optimal discrimination prior error finite bandwidth phase oracle sampling arbitrary angles
site:arxiv.org "Lipschitz" Bernstein inequality quantum metrology higher derivatives distinguish quantum hypotheses single input parameter bandlimited entire function quantum channels
site:arxiv.org signed or unsigned frequencies Hamiltonian identifiability signal real Ramsey oscillations absolute value controls quantum spectroscopy ensemble measurement distribution
site:arxiv.org unambiguous discrimination mixed states supports fidelity kernel signal state filtering multiple states unambiguous classification quantum
site:arxiv.org unambiguous state filtering group discrete phases unitary gates phase oracle unknown parameter unambiguous discrimination designed binary measurements QSP
site:arxiv.org Ramsey interference filter zero spectral lines coherent projection cascaded sin squared transfer integer rejection composite pulse frequency selectivity
site:arxiv.org sinc product zeros filters phase estimation quantum eigenstate filtering Gaussian spectral null sine kernel phase oracle quantum signal processing
site:arxiv.org quantum distinguish phase distributions power trigonometric polynomial binary measurement optimal Helstrom Chernoff Bayesian given prior moments
site:arxiv.org quantum signal processing single-shot phase distribution discrimination amplitude polynomial likelihood expectation randomized signal state
site:arxiv.org "finite differences" quantum sensing parity oscillations unitary channels Bernstein inequality trace distance
site:arxiv.org parity binomial prior distinguishability lattice phase coherence Hamiltonian parameter Bayesian discrimination minimax
~~~
