# 90X · How close are the hidden answers to a single threshold?

2 January 2027 UTC · [Source df3843c8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/df3843c8db36d7c55fabd50ee2728672977600cb) · [Plan](../RESEARCH_PLAN.md)

## Claim and literature screen

Consider [90W](missingstep.md) on a continuous interval. Can one bound distance to a common threshold averaged over the two lists of local answers, using just the mean number of full-split clicks and the double rate for a randomly selected loss? Try to defeat any linear stability claim while keeping all full-split probabilities exact. Also test whether a strictly positive minimum nonzero loss destroys exact identification.

* [90W's literature screen](missingstep-protocol.md) covers countermonotonicity, common information and order testing. [Agarwal, manuscript, p. 3, definition of ranking error](https://arxiv.org/pdf/1207.0268#page=3) defines the pair inversion probability. In ROC language the area can be bounded by a supporting line from the best threshold. The elementary area argument is known in substance. The quantities here are unnormalized areas for each hidden instruction pair. Neither list can be observed twice. The experimental question is how two random optical choices can estimate the needed averages.
* Searches also covered the maximum Youden index, Gini bounds and distance to monotonicity. I found no exact optical stability example in the accessible indexed material. The exponent and geometric inequality are not claimed as original. The specific stress test must preserve the probabilities of a single photon for every lossless division and all losses above the stated floor.

## Fixed tests

Classical instructions can be arbitrary jointly measurable functions, with only the local fraction, identical repeated signals and prior randomness as in 90W. Standard comparator is the same one-photon network and background model. Independently draw either one uniform full split or the ordered pair of two uniform points and discard their gap. Keep all triggers. Use one predeclared certificate of at most .10 summed disagreement integrated over the two lists under their best common cutoff, 20000 independent trials per family, total one-sided risk .005, and .005 allowance on the final bound for independently calibrated systematic error. Separate the probability of violating any setting from average disagreement.

Numerically integrate exact piecewise binary examples with up to 64 cycles and an independent enumeration of short arbitrary lists. Reserve cell width 1/6 and irregular bits as controls. Check physical marginals by separate randomization. Tolerance $10^{-8}$ for identities and report sampling error separately, seed 90024. A null certificate only limits what can be inferred from this comparison.

## Search log

~~~text
number inversions distance to monotone binary strings sortedness binomial maximum matching triangular number sharp inversion distance zero one string property testing
site:arxiv.org testing monotonicity sorted list violations inversions minimum vertex cover distance line binary string
minimum classification error area under ROC curve sharp bound maximum Youden index AUC triangular inequality Mann Whitney arxiv
site:arxiv.org AUC bounds Kolmogorov Smirnov maximum Youden index balanced error rank loss threshold classification bipartite ranking regret
overlap area auct curve "Youden" maximum and minimum bounds inequality AUC (1+2J-J^2) Kolmogorov Smirnov maximum separation ROC unequal weights threshold optimal
"Youden" "upper bound" AUC 1 (1 J) squared sharp maximum Youden index ROC article weak classifiers Gini upper bound Kolmogorov Smirnov Gini coefficient
site:arxiv.org "Kolmogorov-Smirnov" ROC AUC bound Gini accuracy ratio KS score inequality diagnosis
site:arxiv.org ranking loss upper bound classification error best threshold AUC square root inequality ranking to classification error bipartite Rudin
~~~
