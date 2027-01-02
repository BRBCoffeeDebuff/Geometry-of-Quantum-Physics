# 87T · Can two different strict winners give identical readings at every port and the center?

2 January 2027 UTC · [Source 5ddf953e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5ddf953ef30658994528841992d5501f525e83f5) · [Plan](../RESEARCH_PLAN.md)

## Earlier results and the remaining question

[87S](resolveall.md) proves local recovery from all but one branch almost everywhere, and finds an apparent ambiguity resolved by the last meter. Test global winner identification **even with all meters**. Use fixed equal links, a central launch, first-turn intensities and calibrated positive gains. Set the first two gains equal. Swap two distinct input shares. Symmetry makes all other readings identical. Is there a nontied point where the two exchanged readings also coincide?

* [Vitanov, p. 1](https://arxiv.org/pdf/quant-ph/9906050), [PRA](https://doi.org/10.1103/PhysRevA.60.3308), uses chain symmetries for invariance of initial-state population under reordering pulses. Our swap preserves the center trivially. The issue is equality in **both labeled** exchanged readings as well.
* [Leghtas, Mirrahimi and Rouchon, Theorem 1](https://arxiv.org/pdf/0903.1011#page=2), [CDC](https://doi.org/10.1109/CDC.2009.5400060), use dynamical data under selected inputs. [Alberti et al., Theorem 2.6](https://arxiv.org/pdf/2608.14324#page=10), preprint v2, addresses analytic inverse problems and random measurements under separation hypotheses. Neither gives global separation for this fixed apparatus. See also [87S](resolveall-protocol.md) for local observability.
* Searches included neighboring pulse-order, weak-excitation, inverse and finite crossing problems and subsequent work. Selected text and abstracts. One empty search. No claim of priority. Ordinary unitary evolution and the prescribed analog meters are the comparators.

## Registered tests

Take $p=(.30,.30,.40)$ and $X=(.20,x,.80-x)$, $.35\le x\le .51$. First branch must win strictly throughout. Compare $q_1-q_2$ at both ends. Primary $T=4$. Hold out 1, 8, 16 and 32. Seek an analytic short-duration sign and a rigorous endpoint sign for a specific finite sweep. Preserve failed brackets. Use direct integration, a second numerical scheme with explicit error control and a swapped-input test, tolerance $10^{-8}$ for numerical agreement. Alter a gain as a broken symmetry control. Check a finite apparatus with $10^{-5}$ absolute error per fraction, including state preparation. For paired readings the separation threshold is twice this. A numerical near-match alone cannot establish equality. No extrapolation to positive probability or all durations.

## Search log

~~~text
site:arxiv.org quantum Hamiltonian identification nonuniqueness degeneracy single final measurements probabilities population interference time symmetry aliasing
site:arxiv.org star model multilevel transition probabilities Demkov Osherov finite duration counterintuitive transitions oscillating order near tie LZ branching ratios signs
site:arxiv.org chirped sweep three level V-type system selectivity final populations frequency chirp symmetry same transition probability unbalanced detunings
site:arxiv.org Hamiltonian tomography one time measurement eigenvalue ambiguity population single experiment diagonal energies reconstruction dynamic system
site:arxiv.org "population transfer" "chirped" three level V system forbidden degeneracy equal populations optimal quantum coherent pulses off resonant
site:arxiv.org Rosen-Zener pulse detuning transition probabilities zeros equal symmetric detunings pulse area complete population return
site:arxiv.org time symmetry three state bow tie multistate Landau Zener constraints transition probabilities inverse scattering symmetry
site:arxiv.org exact identifiability generic finite many intensity measurements inverse function compact critical values preimage Ambiguity analytic maps
site:arxiv.org 2026 "Hamiltonian identification" "population" observables indistinguishable continuous system quantum state transfer
"finite" "structured continuum" "Demkov-Osherov" three level transfer finite duration oscillation Vasilev Vitanov probability
site:arxiv.org quantum transition probability short time expansion off-resonant pulse even detuning symmetric chirp two state mirrored same probability
site:arxiv.org time dependent field symmetric pulse detuning reversal symmetry transition probability Vitanov anagram pulse excitation
site:arxiv.org weak field excitation probability Fourier transform power spectrum detuning first order perturbation pulse envelope variance
site:arxiv.org Hamiltonian identification "indistinguishable" permutation symmetries population observables quantum graph system identification
site:arxiv.org quantum measurement inverse populations spectroscopic ambiguity mirrored detuning indistinguishable different Hamiltonians symmetric pulse multilevel
site:arxiv.org quantum dynamics "interval arithmetic" rigorous numerical time evolution Schrodinger equation finite dimensional Hamiltonian time dependent Taylor model
site:arxiv.org "symmetry" detuning population inversion multi-state driven adiabatic passage transition probability symmetric pulse phase reversal
site:arxiv.org 2026 "indistinguishable" Hamiltonians identification population estimation finite measurement ambiguity symmetric
~~~
