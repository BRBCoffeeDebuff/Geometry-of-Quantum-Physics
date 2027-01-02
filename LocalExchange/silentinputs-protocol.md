# 72M · Could any local protocol see the matched return gap?

1 January 2027 UTC · [Source 0559e44c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0559e44c2fe4bc0248e582a5ef7a4e9b393c508a) · [Plan](../RESEARCH_PLAN.md)

## Small claim and comparison

Test the [72K](matchedgain.md) and [72L](allpowers.md) gain preparations against the full apparatus assumptions of [71A](onemeter.md). First ask about one final event that respects the distant bracket. Then include products, adaptive records, missing events and a quantum reference. In the ambiguous case ask whether all local preparations from the invariant scale subspace give only a possible zero flag. Seek the exact subspace and a direct isometry for the states a meter can reach. Identify which assumption a nonzero programmed gap violates.

* [Knill and Laflamme, Theorem 3.2](https://arxiv.org/pdf/quant-ph/9604034#page=13), [PRA 55, 900](https://doi.org/10.1103/PhysRevA.55.900), give the scalar compression condition for all error products. [Crann, Kribs, Levene and Todorov, Definition 3.1](https://arxiv.org/pdf/1510.06672#page=5), [J. Math. Phys.](https://doi.org/10.1063/1.4935399), formulate privacy with operator algebras in infinite dimension. The tensor argument and insensitivity to a reference under scalar compression are known. We must show the field hypotheses imply that compression on a particular subspace.
* [Bartlett, Rudolph and Spekkens, Sec. II](https://arxiv.org/abs/quant-ph/0610030), [RMP](https://doi.org/10.1103/RevModPhys.79.555), discuss superselection and relational information. Distinguish a bypass reference from a new interaction with the gain. [Fewster and Verch, Thm. 3.2 and discussion of successive measurements](https://arxiv.org/pdf/1810.06512#page=11), [CMP](https://doi.org/10.1007/s00220-020-03800-6), consider probes and causal composition. No assertion that the specific 71A algebra follows for every probe in every field theory.
* [71B, steps 1–3](onebit.md) already split central projections by moment sequences, and [72C](largerscale.md) constructs a common extension. The difference to assess is a statement about **entire records** on a specified class of inputs. Searches included local unbounded fields, central decomposition, probe measurements, later notions of private algebras and information hidden by measurement restrictions. Access varied from abstracts to quoted theorem locations. No priority claim.

## Before testing

Compare the same localized experiment on both states. In the larger Gaussian space every measurement acting separately at each v must give zero for matched intensities. Test whether the abstract local condition already implies this on the smaller space and whether it goes further. A gain register with a permitted interaction directly on that register is a broken control. Check if restricting individual effects alone is enough and keep the exceptional zero flag. Account for an independent reference, preexisting correlations and availability of coherent control. No claim about arbitrary Kraus operators unless they belong to the specified algebra.

Finite check of the algebraic implication. Initialize a two-state memory and a separate two-state meter, preserve a possible extra zero flag, and use two turns with the second chosen from the first report. Initial positive memory labels 0 and 1. Meter starts at zero. First detection probability .25, second .8 following a first detection and .1 otherwise. Independently miss .1 of the true events per round and use the actual report to select the next setting. Reset the meter after each round. In the broken control only, increase the second conditional rate after a negative first report to .6 on label 1. Predict complete binary strings from effects and direct history probabilities. Invoke no postselection. Independently check all products on the memory, a reference and the coherent superpositions. Require $10^{-10}$ agreement. With seed 72013 simulate 500 and 5,000 records per input and variant. Require five theoretical standard errors plus two records agreement, including a zero signal. At the larger size only, compare the unconditional event 01 between labels in each variant. Reject equal rates for label 1 minus label 0 above .15. Budget .02 bias per label, target combined risks below .001. Independently calibrate report losses, reset, control leakage, memory integrity and both rotations. These simulations illustrate the implication, not relativistic localization.

## Search log

~~~text
algebraic quantum field theory superselection sectors relative phase inaccessible decomposable central observables coherent measurement ancilla references conservation laws
superselection sectors symmetry relative phases mean algebra center direct integral local control quantum instruments von Neumann center nonselective maps
Fewster Verch probe induced observable algebra same state restrictions system probe interaction center coupling equivalent preparations generalized free fields
no coherent superpositions between superselection sectors phase superselection reference frames Bartlett Rudolph Spekkens review decoherence twirling
decomposable operators commutant diagonal algebra direct integral Dixmier von Neumann central decomposition quantum field theory superselection
superselection sectorization identical states on observable algebra measurement statistical equivalence operational definition preparation measure noncontextual
Wightman fields weak commutant polynomial algebra unbounded field operators center sector decomposition indeterminate states indistinguishable by polynomial fields
superselection coherence quantum measurement recovery relative phases quantum reference ancillary forbidden operation quantitative operational trace distance phase witness
normal completely positive channels preservation center algebra module multiplicative domain Kraus operators direct integral nondemolition measurement central observable
Hankel form equal intensity positive measures extension positive contraction conditional expectation Hamburger moment problem effect representation matched mixtures local measurements
Knill Laflamme noiseless subsystem privacy correctability operator algebra private subspace scalar compression erasure of environment constant channel complement
quantum error correction algebraic quantum field theory superselection sectors local indistinguishability central decomposition orthogonal subspaces Reeh Schlieder
private quantum codes complementary channels Kretschmann Kribs Spekkens exact privacy completely depolarizing compression P A P scalar quantum anticlique
quantum code conditions infinite dimensional operator systems anticlique scalar compressions Weaver private channels normal von Neumann algebras 2025 2026
indistinguishability constant local measurements no code local quantum field vacuum degeneracy clustering translations invariant vacuum Wightman disjoint sectors
AQFT measurement scheme sequence local observable probe instrument adaptive operations FV product locality composition Jubb Fewster
Knill Laflamme quantum error correction infinite dimensional Hilbert spaces correctable observables quantum information without tensor factorization
superselection rules reference frame quantum information Bartlett Rudolph Spekkens arxiv section II twirling
"Private Algebras" quantum information Crann Kribs journal DOI arxiv complementary channel algebra
Fewster Verch combining measurement probes causal factorization joint observable product measurement instruments composition theorem quantum field measurements 2026
Knill Laflamme theory quantum error correcting codes 1997 Physical Review A 55 900 conditions exact theorem
quantum fields local measurements fewster verch theorem 3.5 3.6 sequential measurements causal factorisation theorem
~~~
