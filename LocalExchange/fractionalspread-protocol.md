# 75Y · How much must the action vary when two pulses overlap?

1 January 2027 UTC · [Source a64bde68](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a64bde6815187858f2bfbc0bbba8b93c4ac124d7) · [Plan](../RESEARCH_PLAN.md)

## Screen before calculation

Can the distance between two possible wave histories and the measured rates of marking force a **minimum fractional spread** of the energy divided by the nominal carrier frequency, without knowing an action scale? Seek a sharp bound for a common receiver. Retain every miss, allow unequal mark rates and unrestricted hidden outputs. Check the continuum limit. Distinguish nominal carrier frequency from a spectral component of one packet.

* [Chefles and Barnett, Eqs. (9)–(13)](https://arxiv.org/pdf/quant-ph/9808018#page=2), [J. Phys. A](https://doi.org/10.1088/0305-4470/31/50/007), bound the probability of separating two states. [Bagan et al., Eqs. (10)–(13)](https://arxiv.org/pdf/1206.4145#page=3), [PRA](https://doi.org/10.1103/PhysRevA.86.040303), minimize decision error at fixed inconclusive rate. The forbidden perfect-label region is standard. [29T](../LoopPhase/when-proof.md) treats many labels by the Gram criterion.
* [Katz, Samorodnitsky and Kochman, Proposition 3 and Theorem 2](https://arxiv.org/pdf/2311.02366#page=9), [IEEE TIT](https://doi.org/10.1109/TIT.2023.3333414), optimize convex functions of posterior binary affinity, including its square. This covers the relevant conditional quadratic loss after changing the prior. [Nishiyama, Theorem 1, Eq. (8)](https://arxiv.org/pdf/2010.13548#page=2), public manuscript, bounds differences of means by the sum of deviations for a **common observable**. [27R](../WaveHistory/gain-proof.md) already treats an unbiased family with no misses. [64B](colorcost.md) already distinguishes pricing by spectral band from using a global frequency. Here the ratio assigned to the same deposited energy depends on which carrier the investigator used, and the global mean is free to move.
* Search included the above and later work on discrimination with abstention, unknown scales, relative loss, fidelity, fractional spread and frequency estimation. Public indexes and papers only. No priority claim. The goal is a physical specialization of prior mathematics and a test of the proposed identification.

## Frozen comparisons

Use one instrument with no source label. Primary pure pulses have constant intensity over a duration 2 with angular frequencies 10 and 11 in reciprocal time units. Use equal priors, mark rates .9 and .8, compare no misses, many misses, orthogonal and identical inputs, unequal priors and a held-out smooth envelope. Numerically integrate the wave overlaps on successively refined time grids. Compare an explicit isometry with optimizing directly over a two-outcome receiver basis and its positive energy levels. Check the exact bound on random isometries with more than two reports. Tolerance $10^{-8}$ for algebra, $10^{-6}$ for refined quadrature. Try an instrument told the input label and check whole-history versus restricted-pulse overlap. Conventional pure-state instruments should obey the same limit. A classical noiseless meter with access to field samples need not obey the overlap premise.

For a prospective consistency check allow a bounded physical action per mark in units of a fixed reference, from 0 to 2. Require absolute systematic error below .0001 on normalized unconditional moment means and per-color mark probabilities, and an independent deterministic overlap allowance .001. Model 20,000 repeats using seed 75025 with $2^{20}$ launches per color and a one-sided risk budget .001. Include count uncertainty and all recorded misses. Compare a sharp unauthorized label, the attaining design and a design with noisy reports. Other examples are exploratory.

## Search log

~~~text
optimal mean squared error discrimination two pure states binary quadratic cost Personick Bayesian MMSE fidelity pure states binary prior quantum
quantum binary estimation squared loss posterior variance fidelity inconclusive abstention two pure states fixed failure error margin state discrimination
two pure quantum states fixed rate inconclusive outcomes minimum error probability Bagan 2012 filter symmetric success
"energy" "unambiguous discrimination" laser pulse optical frequency carrier center coherent quantum nonorthogonal photon histories overlap frequency resolution energy measurement
distance quantum states measurement statistical distance Bhattacharyya coefficient mean variance Hellinger inequality Nishiyama Fleming
quantum Ziv Zakai mean squared error prior frequency estimation abstention time bandwidth lower bound two hypotheses inconclusive
common action photon detection energy sharp variance at different frequencies Planck thermal overlap test carrier frequency pulse duration spectral bandwidth
site:arxiv.org binary estimation quadratic loss Personick two pure states "MMSE" optimal measurement
site:arxiv.org mean square error inconclusive abstention binary pure states discrimination FRIO minimum error
site:arxiv.org state discrimination continuous cost with rejection postselection minimum mean square error binary parameter estimation pure states
site:arxiv.org "Optimal discrimination of quantum states with a fixed rate of inconclusive outcomes" Bagan two
site:arxiv.org two pure states optimal measurement for "convex" costs decision theory Rényi posterior priors quadratic mean squared error binary Levitin
site:arxiv.org "binary" "minimum mean square error" two pure states quantum MMSE Renes BPQM
site:arxiv.org "Nishiyama" tight lower bound Hellinger distance means variances two point distribution
site:arxiv.org cost inconclusive optimal discrimination binary pure states arbitrary convex "Bhattacharyya" quantum probability of error quadratic
site:arxiv.org "state separation" two pure states optimal success Chefles Barnett
site:arxiv.org binary quantum parameter estimation two pure states Bayesian risk posterior variance quadratic 2025 2026
"Optimal Discrimination Between Two Pure States and Dolinar-Type" 2025 DOI posterior Bhattacharyya
"quadratic" "binary" quantum state discrimination minimum mean squared error Bhattacharyya posterior arxiv two pure states inconclusive decision cost 2026
quantum state filtering abstention probabilistic metrology parameter estimation conditional variance optimization two states estimation parameter purity
site:arxiv.org "quantum" "Hellinger" "variance" mean change Fleming inequality Nishiyama fidelity difference observable overlap two pure states
Bayesian quantum estimation relative quadratic risk optimal two pure states fractional error variable scaling minimum coefficient of variation
minimum coefficient of variation relative squared error Bayes estimation scale invariant two hypotheses binary posterior ratio shrinkage
quantum state discrimination relative error frequency scale invariant cost Bayesian quantum sensing abstention photon detection coefficient of variation
site:arxiv.org "scale" "relative quadratic" optimal measurement quantum relative error frequency Bayesian estimation
~~~
