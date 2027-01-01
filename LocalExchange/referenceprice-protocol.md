# 82U · Can a finite optical reference support the exclusion test?

1 January 2027 UTC · [Source f7825747](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f782574763228e64b6ccc11820f83df44ce9f47a) · [Plan](../RESEARCH_PLAN.md)

## Originality check

Repeat the [82S](pulsecut.md) exclusion test with the same three signal phases, uniform labels and no absolute phase standard. Give the joint observer one coherent reference of mean $R$ at the same frequency as the signal of mean $\mu$. Its phase relative to the signal is controlled. Allow any effects commuting with total photon number and count every launch. Compare the best wrong-exclusion rate with the earlier classical-communication lower bound, even giving the latter an unlimited reference. Also score the best average pair affinity on a complete record, potentially using a different measurement.

* [Van Enk, Eqs. (18)–(19)](https://arxiv.org/pdf/quant-ph/0207142#page=4), [published](https://doi.org/10.1103/PhysRevA.66.042308), uses the same averaging of a signal and a reference, for binary minimum guessing error. [Bartlett, Rudolph and Spekkens, Eq. (2.14)](https://arxiv.org/pdf/quant-ph/0610030#page=6), [published](https://doi.org/10.1103/RevModPhys.79.555), give the more general group average. [69H](commonclock.md) previously used shared excitation sectors for binary route markers.
* [Johnston, Russo and Sikora, Theorem 5.1](https://arxiv.org/pdf/2311.17047#page=13), [published](https://doi.org/10.22331/q-2025-02-04-1622), give the necessary and sufficient perfect exclusion condition for circulant sets. [Diebra et al., Eq. (5)](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), give the optimal error for pure orbits. Apply those results within each total number. [82O](sharedtriple.md) treats the affinity, [82P](passivephase.md) restricts the receiver to linear optics. [82T](onequbit.md) allows arbitrary local operations. A single global number measurement can itself cross the cut, so there is no automatic finite-reference qubit implementation.

Searched relative phase, reference pulses, covariant measurements, total excitation, unambiguous elimination and ternary minimum-error exclusion. Some results were indexed only as snippets or abstracts. The sector method and the optimal pure-state measurements are prior results. The remaining question is their quantitative consequence for the proposed apparatus. No priority claim.

## Predictions to check before running

A nonzero vacuum weight must spoil exact exclusion. Check whether other low-number sectors dominate the error. Compare zero reference, matched powers, swapped powers, separate angle averaging, infinite reference, strong and dim pulses and the earlier passive bound. Seek a finite exact sum for the exclusion risk and its bright-reference decay rate at fixed signal above the ideal threshold. Identify the behavior at equal powers. Report separately any obstruction to exact zero with a general reference of nonnegative integer number.

Compute direct two-mode amplitudes by binomial splitting and compare their Gram matrices, residue weights and attainable measurements to a roots-of-unity calculation at $10^{-9}$. Bound truncation errors by Poisson tails. Hold out signal means 0.1, 0.25, 0.5, 1 and 2 and reference means through 256, then use a separate larger sweep to test any asymptotic. Retain failed controls. Use all sectors, no postselection.

Keep the earlier two equal portions at total signal mean 0.5, 2,992 independent launches, at most one wrong or missing exclusion and absolute systematic allowance 0.000020. Find the reference mean required by the ideal joint measurement for at least 99% power at the earlier cutoff and compare with the energy required merely to cross the separate-reading floor. Test one prechosen reference mean 64 by exact binomial calculation and 30,000 simulations. Grids and fitted thresholds are design calculations only.

## Search log

~~~text
discrimination coherent states unknown global phase reference "phase reference" 3 PSK common local oscillator finite quantum limit
"finite phase reference" coherent states discrimination photon number superselection coherent reference pulse 3 phase shift keyed
"state exclusion" coherent states reference beam relative phase minimum error laser photon-number total exclusion 3 PSK
"state exclusion" geometrically uniform coherent pulse phase states with phase diffusion global phase randomization reference
laser phase randomized coherent reference discrimination finite amplitude coherent states absolute phase reference frames van Enk Bartlett Rudolph
minimum error discrimination relative phase coherent states coherent reference binary optical phase estimation photon number unknown phase arxiv
"antidistinguishability" trine tensor power threshold coherent phase states three qubit equiangular optimal exclusion minimum error 2026
"state exclusion" 3 PSK coherent states finite reference power single photon shared phase twirling
"three coherent states" unambiguous discrimination relative phase matching ref pulses phase randomized decoy state discrimination coherent reference
quantum optical discrimination coherent states relative phase finite local oscillator photon number conserving POVM finite quantum reference frames
average pairwise fidelity finite phase reference common phase twirling coherent states optical Fuchs Caves product common detection
"photon number" "coherent states" phase-shift keying unknown phase reference measurement local oscillator energy unambiguous phase-randomized reference states
"phase measurements with weak reference pulses" M-ary discrimination finite quantum reference arbitrary phases generalization van Enk
"reference pulse" "coherent states" weak coherent discrimination reference pulse photon number blocks PSK van Enk 2025 2026 coherent reference
state discrimination optical phase reference total photon number block states "reference mode" relative phase coherent state reference frame
"coherent states" elimination quantum digital signatures phase reference state exclusion minimum cost PSK PRL Clarke Collins Dunjko
arxiv "Tight bounds for antidistinguishability" theorem eigenvalues three states
phase-randomized coherent states M-ary discrimination relative phase photon number coherent reference signal pulses optimal reference quantum detection generalized measurement Holevo
"finite reference" "coherent" "state discrimination" relative phase photon number conserved coherent state receiver Dolinar van Enk 2025
"reference frames" measurement finite coherent light reference quant-ph Bartlett Rudolph Spekkens twirling conditional photon number
PSK phase discrimination block diagonal two mode state relative phase coherent references twirl three-state B92
"Reference pulse" "state exclusion" unambiguous state elimination coherent alphabet phase elimination measurement
"phase randomized" "relative phase" optimal discrimination coherent states symmetric 3 levels weak source optical phase information bounds
"minimum-error" "states" "phase reference" coherent states quantum reference frames discrimination fixed energy symmetric measurements 2026 arxiv
~~~
