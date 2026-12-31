# 64A · Can a quiet bit and a continuous reading certify one payment per count?

31 December 2026 UTC · [Source 5345965d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5345965ddbe50b98d6130774c9c57bb7d7739dad) · [Plan](../RESEARCH_PLAN.md)

## Prior and smallest claim

Extend [63Z](clusters.md) to the joint law of a count $N$ already calibrated as Poisson with mean $\lambda A$ and a finite nonnegative total $Y$ in external action units. Test joint convolution at the same delay, time and boost invariance, and weak-field stability of individual bounded scores. No assumption that the continuous signal comes only with a count. Ask whether one needs to resolve $N$ on the launches measuring $Y$. Use only a quiet flag on those launches and separately calibrated count statistics.

* [Schilling, Theorem 9.12](https://arxiv.org/pdf/1603.00251#page=63), lecture notes, Lévy–Itô decomposition. Independent parts with and without count jumps are standard once one has a convolution semigroup. [Inouye et al., §2.1](https://arxiv.org/pdf/1609.00066#page=4), [WIREs](https://doi.org/10.1002/wics.1398), give the common Poisson component model. Derive the needed representation directly with small pulses rather than assuming sample paths.
* [Diwan, pp. 4–5](https://arxiv.org/pdf/1909.05373#page=5), [JINST](https://doi.org/10.1088/1748-0221/15/02/P02001), sets up the random sum for a photoelectron and its multiplication. [Angelino et al., §2.2.1](https://arxiv.org/pdf/2604.02826), [JINST](https://doi.org/10.1088/1748-0221/21/10/P10015), illustrate complexity of the single-electron gain. Actual electronic gain and received optical action are different calibrations.
* [37K](../OpticalStates/split-proof.md) and [37N](../OpticalStates/symbol-proof.md) constrain scalar response with different state assumptions. The specific comparison here uses an independent count calibration, a quiet event and bounded transformations of the retained total. No priority claim for marked sums, transform inversion or zero variance. Searches include backward and later references, with no exhaustive survey.

## Prospective comparison

Normalize units so $\lambda=1$, target action per report $d=1$ and $s=\log 2$ in inverse payment units. At $A=1$, compare fixed gain, gains 0 or 2 equally, a constant silent drift $A/4$ on top of unit payments, and Poisson payments with only half the events shared with the counter. Keep $A=0.2,2,4$ and uniform gain on $[0,2]$ as controls. Compute unconditional and quiet-weighted scores at $s,2s$ via independent conditioning, compare Poisson tail cutoffs to $10^{-9}$, and simulate with seed 64001.

Use 80,000 launches for the four primary bounded scores at unit action. Count all trials. For each specified model, reject any discrepancy above 0.015 if systematic error per score is at most 0.005. Require a separate calibration of response, dead time, zero and absolute launch scale. Do not identify electricity produced by a biased amplifier with an optical payment.

## Search log

~~~text
site:arxiv.org multivariate subordinators Levy process common jumps marked Poisson splitting jump independence nonnegative components compound Poisson count subordinator Levy Ito
site:arxiv.org subordinator process Bernstein functions theorem Laplace exponent killing drift infinite divisibility Levy measure unique
site:arxiv.org Poisson point process marking theorem converse marking Last Penrose independent thinning lecture theorem
site:arxiv.org photon number calibrated charge spectra gain pedestal compound Poisson parameter extraction conditional gain deconvolution Laplace transforms photomultiplier
site:arxiv.org photodetector single photoelectron charge gain model independent variance decompounding Poisson pedestal dark current calibration 2026
site:arxiv.org "bivariate" "Poisson" common shock Poisson marginals infinitely divisible Lancaster correlation representation theorem
site:arxiv.org "Model Independent Approach" single photoelectron calibration first second moment pedestal light photomultiplier
site:arxiv.org compound Poisson decompounding Laplace transform increments Poisson independent background conditioning no event unique jump distribution
site:arxiv.org "Lévy-Itô decomposition" independent Borel sets Poisson jumps theorem pdf Schilling Yang stochastic processes
"A review" "Multivariate Count Data" Inouye Yang Ravikumar Allen Poisson distributions DOI
"An Introduction to Lévy and Feller Processes" Schilling 1603.00251 lecture notes Springer theorem 9.12 published
~~~
