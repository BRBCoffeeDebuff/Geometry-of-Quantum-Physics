# 76T · Can we drop the phase probes for more than two levels?

1 January 2027 UTC · [Source 5d398f3d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5d398f3dc85eb418337afd63f81ff1874f6e6e88) · [Plan](../RESEARCH_PLAN.md)

## What is being tested

For matching input and final memory spectra, and matching initial memory and return spectra, try to infer the stored energy error from the conditional **energy** distributions on the return alone. Compare [76S](readtheotherport.md), which generally used coherent references. Test whether independence of the returned populations from the incident energy suffices. Try nonthermal, singular and degenerate cases before adding temperature assumptions.

* [Lie and Jeong, Prop. 1 and proof](https://arxiv.org/pdf/2104.00300#page=2), [PR Research](https://doi.org/10.1103/PhysRevResearch.3.043089), already imply the unchanged spectrum in [76Q](roomforlabels.md) at equal dimensions on exchanging output roles. Their constant channel concerns all states and all observables. This further precedent supersedes any impression that the equality of the two spectra of density matrices needs a new theorem.
* [Scharlau and Müller, Thm. 10, Eqs. (15)–(16)](https://arxiv.org/pdf/1605.06092#page=10), [Quantum](https://doi.org/10.22331/q-2018-02-22-54), compare classical permutations and quantum transitions with finite thermal baths. [Elementary operations §2.2](https://arxiv.org/abs/1607.00394), [Quantum](https://doi.org/10.22331/q-2018-02-08-52), distinguish level swaps and partial thermalizations. Compare also [the two-level machine](readtheotherport-protocol.md).
* [Global passivity, discussion pp. 4–5](https://arxiv.org/abs/1805.00220), [PRX](https://doi.org/10.1103/PhysRevX.8.021064), and [deformation, Eq. (12), Fig. 3](https://arxiv.org/pdf/1912.07922#page=5), [PRX Quantum](https://doi.org/10.1103/PRXQuantum.2.010336), order populations to bound a second observable. Treat the sorting method as prior work. The remaining issue is how much one return port alone tells us about an inaccessible level error, including when the initial probabilities are unknown.
* Indexed and public sources. Query 26 had a service error. No claim of priority.

## Comparators and registered checks

Fixed energy preserving unitary and independent memory. Compare the quantum transition rule, sorting populations under reversible permutations, and ordinary exchange. Try a bound via the order of the initial occupations, eliminate knowledge of them with extremal inputs, and find an explicit failure if degeneracy hides information. For three equally spaced nondegenerate levels with nonincreasing memory populations seek a linear certificate using only the three returned means. Check sharpness by all 24 permutations of the joint energy shells and all three extreme passive preparations. Include arbitrary complex gates, inverted or coherent input, unresolved degeneracy and unchanged phase labels. Tolerance $10^{-9}$, seed 76020.

For one readable certificate test a mean square energy error at least .15 in spacing squared, against an ideal exchange with passive memory. 20,000 shots per input level, one-sided .001 sampling risk, .001 joint calibration risk, total allowance .01 in the final score. Seek power above .95 by a conservative bound or report failure. Other checks exploratory.

## Search log

~~~text
perfect thermalization population reset "swap" thermal operations equal finite bath dimension degeneracy quantum catalyst
arxiv thermal operations replacement channel fixed populations finite bath spectrum collision model exact thermalization unique SWAP multilevel
energy preserving unitary population transition matrix constant unique swap equal spectrum qutrit thermalization
thermal machine exact thermalization population dynamics equal dimension unitary nonresonant qutrit thermal swap uniqueness
erasure channel thermal operation extreme stochastic matrix partial thermalization finite bath degeneracy Gibbs preserving exact swap
energy conserving unitary on two identical ladders produces constant populations must be swap perfect thermalization minimal environment
unitary equal Hamiltonians copy classical basis energy reservoir independence perfect state transfer unitary catalytic no hiding
site:arxiv.org thermal operations finite baths "degeneracies" population transition matrix exact transformations bath dimension
site:arxiv.org heat bath algorithmic cooling thermalization energy-preserving swap "populations" qutrit repeated interaction equal systems
site:arxiv.org "thermalizing" "swap" thermal operations energy-preserving collision models finite ancilla unitary homologous bath
site:arxiv.org "quantum Horn" finite thermal baths thermal operations theorem cooling degeneracies
site:arxiv.org "Elementary Thermal Operations" complete thermalization beta-swap
site:arxiv.org unitary "thermal state" "swap" finite bath exact Landauer heat transfer identity thermalization entropy minimum
site:arxiv.org energy conserving collision model "full thermalization" swap nondegenerate equal spectra qudit
site:arxiv.org "Energy-preserving" "swap" arbitrary finite dimensional Hamiltonian collision models population rule swap
site:arxiv.org energy conserving unitary collision complete equilibration thermalizing quantum machines qudit thermal operations 2026
site:arxiv.org finite baths thermal operations Gibbs stochastic thermalization matrix general qutrit 2025 2026
site:arxiv.org "maximally incoherent" "thermalization" cooling maps nondegenerate energy preserving transitions
site:arxiv.org "sum rules" transition probabilities energy conservation local thermalization quantum doubly stochastic bath
"Quantum Horn" thermal operations Scharlau Muller arxiv 2016 heat bath
fixed point doubly stochastic matrix equality majorization quantum channels unital fixed point commutant Kribs theorem
arxiv thermal operation stationary state Landauer erasure minimal heat stationary fixed points commutation energy preserving thermal machine bath maximally mixed
arxiv conservation of energy thermal operation catalytic return "mutual information" marginal unchanged maximally mixed system equality
arxiv catalytic channels catalyst marginal fixed maximally mixed input implies no correlations theorem catalytic randomness unitary
arxiv global passivity inequality microbath unital fixed spectra catalyst energy exchange thermal machine finite
arxiv energy preserving exact swap steps finite bath reset channel "thermalization" quantum marginals population
"passivity deformation" hidden observables energy bound Uzdin Levy higher moments quantum thermodynamics
deformed passivity observable inequalities linear combination microscopic passivity rank cost finite heat baths detection
observable bounds unmeasured subsystem global passivity small quantum systems unital "passivity" deformation ancilla
"Correlational Resource Theory" catalytic randomness conservation law Lie Jeong journal revised
arxiv joint majorization quantum marginal doubly stochastic fixed point change in distribution robust Lorenz gap
~~~
