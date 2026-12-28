# 29J · Can the detector start blank both ways?

28 December 2026 UTC · [Source bbc43f7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bbc43f75861f7c9870bbe9740ae268f5b2c71475) · [Previous test and hypotheses](exchange-proof.md)

**Small claim.** Put a finite writable record inside the apparatus. While measuring only ensemble endpoint energies and record frequencies, can exact equality in the exchange test certify the actual transfer vector? Challenge the assumption that a fresh blank memory at the start of each direction suffices. Seek a correction with finite range that counts unsuccessful reversals. Treat the cost of preparing and clearing the record separately.

## What is already known

* [Murashita, Funo and Ueda, PRE 2014](https://doi.org/10.1103/PhysRevE.90.042110), [Eqs. (11)–(13)](https://arxiv.org/abs/1401.4494), already give the identity for an arbitrary weighted observable after subtracting the singular part of the reference law. [Funo, Murashita and Ueda, NJP 2015](https://doi.org/10.1088/1367-2630/17/7/075005), [Eqs. (33)–(36), (81), (96)–(99)](https://arxiv.org/abs/1412.5891), identify the backward probability outside the initial support in a quantum model including a memory. This covers the essential support correction.
* [Murashita et al., PRA 2017](https://doi.org/10.1103/PhysRevA.96.043840), [Sec. III B, Eq. (19) and following paragraphs](https://arxiv.org/abs/1705.06513), implement an adjoint measurement by selecting one outcome. [Prech and Potts, PRL 2024](https://doi.org/10.1103/PhysRevLett.133.140401), [Eqs. (6)–(9), refs. 39 and 41](https://arxiv.org/abs/2306.12281), give the ratio for the selected path and an explicit protocol to repeat until success conditional on a forward record. We need the unconditioned cost of a different experiment with freely chosen reverse preparations, a specified payment per label and several thermal settings. The [variational gap and multireservoir exchange theorem](exchange-protocol.md) are also prior results.
* [Reeb and Wolf, NJP 2014](https://doi.org/10.1088/1367-2630/16/10/103011), [Theorems 3 and 6 and Appendix D](https://arxiv.org/abs/1306.4352), specify the reservoir assumptions, finite-size penalties and pure-erasure issue. [Boyd and Riechers, preprint version inspected](https://arxiv.org/abs/2501.04865), Eqs. (15)–(16), discuss which memory basis is reversed.

Followed the 2014–15 support result into later feedback work and checked the cited antecedents. Web and scholarly search, open manuscripts and indexed abstracts only. No exhaustive citation graph or priority claim. The project question is an application and a counterexample, even if the full combination is absent from this sample.

## Tests fixed in advance

1. Compare a spinless joint unitary with a finite, energetically degenerate pointer to the classical transition matrix of squared moduli. Use a product Gibbs state of all energy endpoints. Test a fresh reverse blank and an independent mixture over the pointer basis. Read the initial and final pointer in that basis. Keep the entire launch count. Check the sign, trace, limits, incomplete support, unobserved reservoir and phases. Bound the maximum reverse weight.
2. First try a false pass that conserves total energy. Use two three-level devices with energies 0,1,2. Allow one state to send a unit either way with the same flag and a reported net change of zero. Compare a flag with no actual movement. Test inverse temperatures (.2,2.2) in reciprocal energy units, the interchanged row, equal temperatures and held-out (.7,1.4). Check the stronger mimicry of all forward and blank-reverse flag probabilities and all separate **means**. Expose any distinction by full endpoint histograms too.
3. Then attach a five-state counter to the [whole and quarter devices](exchange-proof.md). Check each previous temperature setting and partial rotations. Include independent complex unitaries with a different number of labels. Verify using direct endpoint summation, matrix evolution and analytic limits to $10^{-9}$. Vary the memory distribution and deliberately omit an initial code. Exact enumeration has no sampling uncertainty. Record random seeds and batch noise separately.
4. Primary design compares the two fully specified three-level devices by the fraction of returns to blank, a uniform reverse bit and full rotations at (.2,2.2). One-sided size .01, power .95, systematic probability error .001 in each hypothesis. Count all reverse trials, require an independent bound on preparation, reversal and readout error. All other settings and alternative readouts are diagnostic. No claim of a microscopic process selecting a record without a probability law.

## Search ledger

~~~text
m4619  reverse measurement memory initial state backward blank measurement absolute irreversibility entropy production measurement Funo Watanabe memory
m4620  fluctuation theorem quantum measurement measurement apparatus reverse memory random state blank singular transition extractable information Funo
m4621  detector memory erasure reverse measurement controlled projectors fluctuation relation record arrow of time retrodiction reversibility
m4622  absolute irreversibility memory measurement noise Landauer reverse trajectory sampled measurement backward protocol Sagawa Ueda efficacy
m4623  multivariate fluctuation relations measurements finite memory heat exchange relative entropy equality coarse grained dissipation observed records
m4624  experimentally accessible dissipation bound coarse graining forward reverse labels variational relative entropy energy change thermal transitions
m4625  reverse quantum operation heralded time reversal instrument measurement memory fluctuation relation reverse information gain postselection Jarzynski protocol
m4626  quantum fluctuation theorem initial pure memory tracial reverse measurement observables unital Funo Murashita Jarzynski 2025 2026
m4627  Landauer finite size erasure classical memory reset side information lower bound entropy Reeb Wolf
m4628  reverse trajectories importance sampling optimal reverse ensemble Jarzynski Miyazaki Bennett trajectory fluctuation theorems bounded estimator
m4629  Funo Ueda absolute irreversibility measurements feedback cited by experimental measurement absolute irreversibility quantum measurement arrow backward measurement 2026
m4630  "absolute irreversibility" "memory" measurement singular probability retrodiction backwards measurement quantum fluctuation theorem 2026
m4631  Murashita Funo Ueda nonequilibrium equalities absolutely irreversible processes initial subspace probability 2014 arXiv
m4632  fluctuation theorems memory backward probability record error hidden transition equality heat measurement conditional entropy production coarse variable reverse calibration finite system detector
m4633  reverse simulation given forward quantum instrument using adjoint trace nonincreasing memory blank failed postselection Crooks experimental fluctuation theorem Jarzynski efficacy Kraus normalized
m4634  importance sampling exponential tilt quantum work distribution Jarzynski fluctuation theorems reverse probabilities trajectory biased sampling optimal variance weighted free energy
m4635  time reversal of quantum channels adjoint probabilistic operations nonunital fluctuation relation using ancilla postselection 2026
m4636  experimental demonstration absolute irreversibility quantum feedback qubit backward return initial support verification detector memory
m4637  measurement efficacy quantum fluctuation theorem arbitrary measurements open quantum systems nonunital Jarzynski absolute irreversibility memory backwards energy change equality 2026
~~~
