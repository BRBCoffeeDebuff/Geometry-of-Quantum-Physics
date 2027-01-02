# 76M · What can a late change of basis on a stored label tell us?

1 January 2027 UTC · [Source 2ae90f46](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2ae90f466df544a151a50be709d448c15220e43b) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and related methods

[76L](repeatrange.md) translated two separate operations into a comparison of alternative histories using sharp projectors. Instead keep both label registers coherent after the sequence, choose late whether to rotate the first one by the reflection of [76K](reflectedbins.md), and compare the two labels. Seek the full range of the original repetition probability given the rotated agreement rate. Bound how accurately another system can already know the original first label. Test arbitrary updates and copied records. Do not assume a temporal projection rule.

* [Temporal Observables and Entangled Histories, Monitor Bits section](https://arxiv.org/pdf/1702.05838#page=1), preprint, uses coherent monitor systems to read correlations in other bases. [Landau–Pollak form, Eq. (4)](https://arxiv.org/pdf/quant-ph/0502062#page=4), [PRA](https://doi.org/10.1103/PhysRevA.71.052325), gives the basic angle inequality. [Generalized Landau–Pollak, §2](https://arxiv.org/abs/0707.4450), [PRA](https://doi.org/10.1103/PhysRevA.76.062108), covers pairs of effects. These are known projection comparisons.
* [Bagan et al., Thm. 2](https://arxiv.org/pdf/1708.03968#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.120.050402), and [76A](phasedates.md) cover multipath guessing and projection bounds. See [64Y](datepairs.md) for the symmetric case. [Recent predictability work](https://arxiv.org/abs/2607.18732), preprint, considers multipath coherence. Here the reference vector has two different moduli and the last label is public. Check both small and large agreement.
* [Verification of maximally entangled states](https://doi.org/10.1103/PhysRevA.99.052346) and [arbitrary basis tests, Thm. 1](https://arxiv.org/pdf/2406.04395#page=2), [npj Quantum Information](https://doi.org/10.1038/s41534-025-00990-6), involve the stronger task of certifying a joint quantum state. Retain only implications of the comparison actually made. Searched temporal monitors, erasers, pairs of projections, path duality, recorded information and later work. Public sources and indexed excerpts, no priority claim.

## Before calculation

Assume two retained d-level quantum registers, common state before the random choice of basis, and an arbitrary unobserved system. Compare any external guess formed before access to the original first readout. The guesser may see the second answer. Include a product state with a biased final label, uniform reflection, surviving external copy, wrong register rotation, arbitrary unsharp operations and a setting-dependent preparation. Test d=2,3,4,7, pure and mixed preparations, exact endpoints, direct matrix operations and independent probability sums within $10^{-9}$. Any valid state outside the range refutes the bound.

Primary test uses three labels, 3,000 fresh attempts per setting with absolute probability bias allowance .005 each. Two independent one-sided sampling budgets .001 each and .001 jointly for calibration. Use a high rotated agreement of .98, and an external classical copy claimed to guess with .95 accuracy. Reject incompatible joint claims, recording all misses. Seed 76013, 20,000 simulated campaigns. Aim at 95% power. Other comparisons are diagnostic. Check whether the experiment still tests the original temporal or energy interpretation.

## Search log

~~~text
quantum erasure coherent records history states measuring temporal correlations multi-time observables interference histories entangled history formalism monitor spins
quantum eraser matching outcomes sequential measurements Lüders generalized weak values postselect ancilla projecting register coherent superposition alternatives quantum histories
temporal quantum correlations arbitrary measurement instrument pointer postselect coherent summation histories probability equality sequential Kraus interferometry
site:arxiv.org "entangled histories" sequential measurements monitor qubits amplitudes probability measurement tensor product history state
interference of histories consistent histories quantum eraser can erase outcome first spin measurement sum over alternatives offdiagonal loss
site:arxiv.org two projectors expectation values allowed region principal angles inequalities Landau Pollak quantum uncertainty probabilities
site:arxiv.org quantum wave particle duality guessing path probability one designated path visibility many paths inequality unbalanced interferometer
site:arxiv.org measurement of overlapping paths how much which way information duality multi-path coherence one fringe output probability reference state
site:arxiv.org quantum uncertainty relations probabilities given two rank one projections joint numerical range ellipse projectors principal angles
site:arxiv.org entanglement verification maximally entangled states local projective measurements mutually unbiased bases two settings spectral gap second singular value Zhu Hayashi
site:arxiv.org two arbitrary bases entanglement certification fidelity agreement non mutually unbiased measurements bipartite second singular value
site:arxiv.org maximally entangled state witness fidelity two measurement bases overlap matrix non mutually unbiased arbitrary orthonormal two bases tight second singular value
site:arxiv.org joint numerical range two projections principal angles ellipse isoclinic quantum measurement probabilities
site:arxiv.org history states measurement memory entangled labels two successive measurements coherent record tensor networks premeasurement entanglement
site:arxiv.org entanglement dimensionality certification non mutually unbiased bases fidelity lower bound center arbitrary unistochastic overlap 2025 2026
site:arxiv.org quantum process fidelity Hofmann bound two complementary bases non mutually unbiased Maassen entanglement witnesses two measurement correlations
sharp allowed region Landau Pollak two projection probabilities triangle inequality based angle maximum overlap probability distributions qubit
"joint numerical range" "two projections" ellipse convex hull principal angles two orthogonal projections arxiv
site:arxiv.org quantum eraser Englert distinguishability predictability path outcomes arbitrary priors relation quantum memory multipath
site:arxiv.org path distinguishability predictability min entropy quantum eraser nonuniform projective measurements entanglement visibility duality
site:arxiv.org "uncertainty" "projectors" Landau Pollak triangle angle relation subspace arccos probability tight saturation
"Temporal Observables and Entangled Histories" DOI temporal monitors
site:arxiv.org "guessing probability" "complementary" quantum memory visibility uncertainty relation Coles min entropy predictability multi path overlap probabilities guessing
site:arxiv.org "guessing probability" measurement statistics coherence basis quantum side information source independent quantum randomness fidelity rank-one POVM tight bound non mutually unbiased
site:arxiv.org quantum random number generator semi device independent projective measurement two bases observed complementary fidelity maximally coherent state adversary side information overlap unequal
site:arxiv.org "guessing probability" coherence source independent two measurements non mutually unbiased fidelity quantum memory convex roof coherence geometric coherence
multipath wave particle duality guessing probability fine grained uncertainty equality tight prescribed fringe visibility arbitrary pure reference state quantum memory
~~~
