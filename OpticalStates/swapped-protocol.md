# 45J · Can swapping the two detectors protect an independent test of silence?

30 December 2026 UTC · [Source a297972](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a297972d2f3a7498171f65ba83d57232a194dcbc) · [Plan](../RESEARCH_PLAN.md)

## Originality and scope

A [two-output record](darkness-and-clicks.md) contains a blank, two singles and a double. Test a proposed replacement for the [45I](brightcover.md) joint path assumption. Keep the calibrated single-event rates and rotate an all-open real two-mode field to a dark reference output. Ask what it costs to transfer the probability of two silent detectors across that rotation. Do **not** condition on detection. Seek a calibration bound for unequal threshold efficiencies by swapping their inputs at random. Stay with optical statistics.

* [Moroder et al., New J. Phys., Eqs. (32)–(33)](https://doi.org/10.1088/1367-2630/11/4/045008) give the basis-independent no-click operator including independent dark events and arbitrary photon number. [Orsucci et al., Quantum, §§6.1–6.2 Eqs. (28)–(33), §7 Eq. (47)](https://doi.org/10.22331/q-2020-03-02-238) derive this property for matched counters and study imperfect sampling. [Causal formulation, Ref. 24](https://doi.org/10.22331/q-2023-01-13-897) cites this work. These are prior. We want an *unconditional* difference between two physical blank settings, including a random interchange and arbitrary photon number.
* Compare [unequal detectors and unbounded occupations](https://doi.org/10.1103/PhysRevA.95.042319), [calibration from coincidence measurements](https://doi.org/10.1364/OE.27.005297) and [Ye, preprint, Theorem (6)–(7)](https://arxiv.org/pdf/2612.26548#page=2) on setting a photon-number cutoff for a different ratio. Random interchanges and detection symmetrization already exist. Searches included polarization analyzers, passive mode mixing and multiplexed detector statistics. Only optical detector modeling is at issue. Some records were available only as abstracts or snippets.
* [Henson, Theorem 2](https://doi.org/10.1103/PhysRevLett.114.220403) concerns a joint quantum measure on a contextuality scenario. Here a common union rate between different instruments is a separate hypothesis. [45F](fourports.md) requires more general grouping, [44H](sameblank.md) concerns a different empty-port and phase comparison. No novelty claim.

## Frozen comparison

1. Start without a number law. Try to infer double counts at a balanced setting from the individual frequencies there and the blank at a fully aligned setting. Identify any algebraic equivalence. Test the ordinary two-photon input, a coherent source and independent binary decisions. Audit the necessity of a reference with no leak, calibration across bases and a matched pair.
2. Within ordinary optical counting, consider matched and mismatched repeating threshold detectors, stable independent dark flags and arbitrary two-mode input. Compare fixed assignment with a physical swap on a fair independent coin. Seek a sharp uniform difference in joint blank rates for mean efficiency .8 and half-difference .05, then vary the imbalance and efficiency. Separate the special case of a populated input and vacuum. Verify via independent bosonic mode transformations including two occupied inputs and a multi-photon stress test to tolerance $10^{-8}$. A finite truncation is no proof.
3. Proposed measurement is the unconditional blank contrast between aligned and balanced settings for one photon, against independent clicks with the same marginals. Use no swap when matched, efficiency .8, independent dark flags .002 per gate, absolute aggregate bias .005 per setting, one-sided size and miss below .01 under fixed alternatives. Retain all gates. Distinguish calibration of a detector assumption from derivation of a physical counting law.

## Queries

~~~text
1 site:arxiv.org passive linear optics simultaneous no click probability invariance unitary detectors total vacuum projector inefficiency multimode threshold
2 site:arxiv.org vacuum probability no click under mode basis change threshold detectors multiphoton anticorrelation invariant grouping null outcome
3 site:arxiv.org detection decoy detector efficiency attenuation no click probability photon number distribution vacuum probabilities independent calibration
4 site:arxiv.org optical single photon coincidence no click beamsplitter invariant detector dark mismatch losses Hanbury Brown Twiss bounds
5 site:arxiv.org operational reconstruction interference measurement coarse graining null event no higher order interference filters slit experiment exclusivity
6 Invariance no-click events beam splitter threshold detectors nonclassicality multiplexed clicks vacuum joint loss probability photon number detection anticorrelation
7 site:arxiv.org total click probability no click click detectors efficiencies subspace rotation vacuum gaussian visibility basis independent loss
8 site:arxiv.org fair sampling beam splitter detectors basis independent filter vacuum POVM detector efficiencies mismatch squashing model
9 site:arxiv.org strong fair sampling detector filter polarization basis independent inefficient threshold optical detectors Orsucci fair sampling
10 site:arxiv.org detector-decoy method Moroder threshold detectors variable attenuator no click probability Moroder 2009
11 site:arxiv.org click no-click events fair sampling equivalent no click probability identical efficiency optical rotation basis HBT 2026
12 site:arxiv.org fair sampling no-click outcome polarizing beam splitter Bell nonlocality fair sampling Orsucci filtered state 2025
13 site:arxiv.org detector scrambling random detector swap efficiency mismatch arbitrary number photons countermeasure average APD optical fair sampling clicks unequal efficiency no-click
14 site:arxiv.org random detector assignments active symmetrization efficiency mismatch optical detectors multiphoton signal average detection probability beamsplitter second order
15 site:arxiv.org detector scrambling multiphoton efficiency mismatch symmetric average no click measurement polarization peaks mismatch higher photon numbers random bit flip
16 "detector scrambling" "multiphoton" efficiency mismatch detectors swapping assignment double clicks symmetrization random interchange optical detection
17 site:arxiv.org mismatch random permutation detectors efficiency BB84 multi photon no click random swap dependence second order 2026
18 site:arxiv.org two photon number statistics rotate detectors symmetrization balanced loss coincidence probabilities mismatch unequal efficiency 2025 Hanbury
~~~
