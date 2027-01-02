# 87L · Can a one-step calibration rule out twelve fresh clicks?

2 January 2027 UTC · [Source f16aa02b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f16aa02b5c8b73d46c4c1a39eebeed13a6dd14f9) · [Plan](../RESEARCH_PLAN.md)

## Target

[87K](yearafteryear.md) has no uniform horizon without more information. Compare two independent copies of a stationary run. At a fixed cut record whether their monitored states are close, whether labels agree and whether one step keeps the states close. Seek a bound on the chance that two entire binary records match. Include stochastic control, hidden memory and discontinuous switches. Compare with independent quantum or classical binary preparations and a deliberately incorrect shared random control.

[Grendár, Majerová and Špitalský, Eq. (1), Eq. (2) and Proposition 1](https://arxiv.org/pdf/1302.1734#page=1), [published](https://doi.org/10.1142/S0218127413501472), identify closeness probabilities in recurrence analysis. [Thiel et al.](https://arxiv.org/abs/nlin/0301027), manuscript, study diagonal lines and correlation entropy. [Levin and Peres with Wilmer, §7.2, Eqs. (7.5–7.6) and proof of Theorem 7.4](https://pages.uoregon.edu/dlevin/MARKOV/mcmt2e.pdf), Markov Chains and Mixing Times, 2nd ed., use the stationary one-step exit flow for a mixing-time bound. Direct PDF access limited, chapter verified through indexed excerpts. Use that union bound as prior work. Here the exit includes a mismatch of outputs. Seek a finite falsification with a directly prepared optical neighborhood. Searches included later recurrence and testing studies, selected passages only. No priority claim.

## Registered checks

Fix balanced gain. Uniform initial sphere, proximity fraction $1/256$ under independent starts. Primary horizon 12. Compare the one-step union of mismatch and lost proximity on independent pairs prepared with the conditional close-pair distribution. Use 7,000 independent pairs, .005 total systematic budget and one-sided .01 Hoeffding test. Derive power for a fixed rotation. Independently measure the twelve-word collision by simulation on ordinary unrestricted pairs. Controls include independent fair interchanges, incorrectly shared interchanges, repeated quarter and irrational turns, and an expanding square baker. Hold out 6, 10 and 16 readings. Seed 8712, 200,000 pairs per comparison, 99% simultaneous Hoeffding checks, $10^{-9}$ analytic tolerance. Include a realistic error route for the proximity readout at the threshold.

## Search log

~~~text
site:arxiv.org "correlation entropy" "recurrence" recurrence plots probability same distance threshold continuation predictions recurrence rate diagonal lines lower bound stationarity union bound
site:arxiv.org "recurrence rate" conditional probability "determinism" neighbor one step Kolmogorov entropy recurrence network threshold line length estimation Grassberger Procaccia
site:arxiv.org repeated labels independent collision probability known input states close pairs symbolic entropy rate recurrence test evolving distance one-step mismatch dynamics stationarity
"correlation entropy" "recurrence" "one step" close pairs iid symbols dynamical systems entropy collision reference recurrence plot points
site:arxiv.org "recurrence plots" formulas diagonal lines recurrence C1 C2 probability exact recurrence rate Korecky determinism 2025
site:arxiv.org "conductance" Markov chain bottleneck ratio union bound stay set rare events stationary starting distribution equals escape times
site:arxiv.org "entropy" "conditional" "correlation sum" collision probabilities output entropy dynamical systems symbolic matching criterion
site:arxiv.org "probability of a match" empirical test uniform discrete distribution collisions Paninski nonasymptotic concentration
site:arxiv.org "recurrence" "correlation entropy" deterministic observations symbolic dynamics Grassberger long matches probability 2026
"bottleneck ratio" "stationary distribution conditioned" Levin Peres Wilmer theorem 7.3 Markov chain
"conditional" "recurrence rate" "determinism" recurrence plots exact formula correlation integral Grendar Majerova Spitalsky
"recurrence" "recurrence plots" "correlation sums" exact formula recurrence quantification Spitalsky site:arxiv.org
site:arxiv.org collision probability iid testing uniform distribution collision statistic variance sample size discrete distribution uniformity test
"Analytical description of Recurrence Plots" diagonal lines recurrence probability entropy Thiel theorem formula DOI
site:arxiv.org collision entropy dynamical systems probability "matching" symbolic observations entropy Grassberger Procaccia 2025
"Bottleneck ratio" "Theorem 7.4" "Levin" mixing time "stationary" pdf Markov chains mixing times chapter 7 7.3 probability exit
"bottleneck ratio" "7.3" "Markov chains and mixing times" "proof" bottleneck set πS start chain condition exit probability
site:arxiv.org "bottleneck ratio" "escape" "stationary distribution" union bound conditional first exit Markov chain conductance discrete time
~~~
