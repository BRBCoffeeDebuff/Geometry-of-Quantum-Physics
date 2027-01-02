# 75V · Can a measured return of the input replace the inverse of a write?

1 January 2027 UTC · [Source 1219d4a0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1219d4a0fefa328d25eed5635618c87d5d54bb63) · [Plan](../RESEARCH_PLAN.md)

## Claim and overlap with prior work

Use the [four return rates](warmreturn.md), but let the same apparatus run forward throughout. For write duration $t$ and positive read duration $s$, test whether a measured return to the original full input at $t+s$ certifies the relevant inverse matrix elements. Allow imperfect closure, imperfect marking, arbitrary unobserved degeneracy, and a known upper bound on the total energy. Seek a stable one-sided rule excluding a fixed amount. Check exact time data, finite schedules and an example with direction-dependent transition probabilities.

* [Bocchieri and Loinger, Quantum Recurrence Theorem](https://doi.org/10.1103/PhysRev.107.337), Phys. Rev. 107, 337 (1957), is the standard background for discrete spectra. No useful universal short recurrence time is assumed. [Lu et al., §2, p. 2](https://arxiv.org/pdf/1405.6209#page=2), [PRA 93, 042302](https://doi.org/10.1103/PhysRevA.93.042302), distinguish amplitude and probability reversal symmetry and direction-dependent transfer. Equal elapsed times are insufficient in general.
* [75Q](twolags.md) used an independent complete inverse to test the group law. [75R](finiteclock.md) constructed a constant law on prescribed samples. [75T](sameflag.md) has a known exact recurrence. Here assume a time-independent group and a test of **one returning state**. Cauchy–Schwarz, spectral translations and conditioning on a marked sector are established methods. The possible contribution is an error budget for the thermal test that avoids a full inverse, including very low return rates.
* Searched quantum recurrence, autonomous substitution of inverse gates, chiral transport, calibration by survival probabilities, postselection and thermal reciprocity. Public papers, bibliographic records and abstracts. Incomplete access to finite-time estimates and forward citations. No priority claim.

## Comparison before computing

Keep the small thermal model, input total energy one, inverse temperatures .4 and 4.4 and reference deposits 1/2 or 1/4 and 3/4. Test a cyclic permutation through the blank, a fixed mark and a fluctuating mark using Hamiltonian exponentials, inverse and positive-time evolution. Try known and unknown phases, a return of only the visible part, reduced writing success, and partial overlap. Require $10^{-8}$ agreement on exact matrices and check a tight example or record any slack. Simulate independent controls and an adversarial mismatch.

Use 131,072 independent launches per temperature pair and 16,384 each for the forward success and input return tests. Fix one-sided family risk .001 with six equal tail allocations and retain the log-rate allowance .01 from 75U. Both extra measurements must certify actual probabilities to .0002 absolute systematic error. All launches enter the denominator. For 20,000 synthetic repetitions use seed 75022. Other delays or control choices are exploratory.

## Search log

~~~text
time reversal quantum recurrence one state calibrated inverse same Hamiltonian transition amplitudes backwards evolution Loschmidt echo return amplitude
quantum time reversal simulation inverse time evolution using recurrence same Hamiltonian unknown eigenvalues initial state fidelity projected observables
thermal return probabilities energy transfer using recurrence forward only recovery detailed balance transition probabilities nonreciprocal chiral Hamiltonian quantum walk
arxiv quantum walk time asymmetry no time reversal probability chiral perfect state transfer directed transport Hamiltonian phase triangle
positive time measurements analytic continuation negative time transition probabilities bounded below Hamiltonian recurrence all times time reversal invisibility
arxiv quantum measurement effect error mixed state trace distance amplifier conditioned outcomes projection bounds postselection fidelity
arxiv frequency antiunitary time reversal reciprocity probability time symmetric generator Hamiltonian transition exact reversal without inverse work statistics
"quantum recurrence" inverse unitary evolution Poincare gate transition probability state recurrence time independent Hamiltonian approximate reversal
"quantum recurrence theorem" Bocchieri Loinger norm estimate approximate revival spectrum discrete quantum mechanics
arxiv "chiral quantum walks" amplitude time symmetry phase probability transition reversed theorem
arxiv "probability" "quantum speed limit" "postselection" bound fidelity success orthogonal subspace projections states
"variance" "largest atom" upper bound product exponential moments cosh Kantorovich inequality probabilities bounded support
quantum stochastic thermodynamics "nonreciprocal" quantum heat exchange reverse protocols time reversal microreversibility chiral thermal circulator
~~~
