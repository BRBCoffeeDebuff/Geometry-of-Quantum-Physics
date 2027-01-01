# 76H · Can two totals locate a delay?

1 January 2027 UTC · [Source e5a1e096](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e5a1e0965b6800f1429757f7cff598a97c1074a2) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

[76G](launchlog.md) has an exact ambiguity between a mispaired source and storage after arrival. Choose a fresh fair route for each entire pulse after it leaves an isolated source. The two receivers have separate finite energy inventories. Compare their final cumulative gains with their logged sums of angular frequencies. Seek a slope-free test for energy errors, including arbitrary dependence among pulses, and a lower bound on its power. Require a quantum version that avoids measuring the incoming individual energies. Test the distinction between delays before and after the switch.

## Related work

* [Meyer et al., Eq. (1)](https://arxiv.org/pdf/2010.09649#page=2), [SOSA 2021](https://doi.org/10.1137/1.9781611976496.16), review the Hutchinson and Girard trace estimators. Applied to a rank-one matrix, one random sign measurement recovers a squared length in expectation. The same identity underlies streaming second moments. It is established probability theory.
* [Hollom and Portier, Thm. 1.1](https://arxiv.org/pdf/2306.07811#page=2), [Random Structures & Algorithms](https://doi.org/10.1002/rsa.70024), settle the Hitczenko–Kwapień problem and give the sharp lower tail function for arbitrary finite sign sums. Use its exact constants. [Subsequent work with Souza](https://arxiv.org/abs/2503.24202) considers reverse Littlewood–Offord bounds. These theorems require independent fair signs.
* [Lieu et al., introduction and differential detection setup](https://arxiv.org/abs/1602.02335), [ApJ](https://doi.org/10.3847/1538-4357/aac330), concern photon flux and bunching in divided stationary light. Our switch sends a whole labelled system to one receiver, including any internal mode, with a classical record of the route. This distinction matters for coherent waves. See [76F](bandspread-protocol.md) on aggregate responses. What needs checking here is the cancellation of the unknown energy scale, including what can hide in the apparatus.
* Public articles and indexed excerpts only. No exhaustive search or priority claim.

## Predeclared controls

Use sharp frequency labels 1 and 2 and independent equiprobable routing for 128 launches. Each receiver has an unobserved range of one energy unit and a simultaneous net reading allowance .05. The primary statistic is the absolute difference of left energy and its predicted fraction of total energy. Reject above the maximum inventory and reading allowance propagated through that difference. Require joint error probability below .001 over the campaign. Keep empty arms. Power target 95% against large departures, with the number of fresh random schedules fixed from the theoretical bound. Compare one delay on input, separate delays on output, neighbor swaps, perfect transfer, source errors of either sign, errors informed by the routes, scale drift, loss and switch mistakes. Compare the same balances on quantum registers and classical pulses. Test the extremal constant with exact sign enumeration. Check conservation and the identity by independent calculation to $10^{-10}$. Simulate 20,000 trains per primary control with seed 76008. Extra lengths are exploratory. An in-budget rejection of a proportional input, an invalid power bound or an upstream model exactly hidden for every routing despite large errors breaks the claim.

## Search log

~~~text
random partition aggregate labels test regression residual norm Rademacher sketch energy beam splitting two detectors after emission calorimetry
Hollom Portier Rademacher sum 7/32 standard deviation optimal bound arxiv later proof
Hutchinson Rademacher random trace estimator second moment theorem arxiv Hutch++
optical random switch route light pulses one of two detectors energy measurement after emission pulse energy correlations shot noise difference balanced detection
quantum calorimeter photon frequency energy switch random routing pulse by pulse conservation unknown action factor photodetection test
Allon Matias Szegedy second moments streaming random signs unbiased estimator AMS norm sketch equations survey
split sample groups aggregate response estimation group testing signed projection L2 testing label proportions regression
photon pulse energy delay two detector randomized switched routing differential calorimetry action common slope falsification
site:arxiv.org shot noise variance photon flux Zmuidzinas difference balanced measurement energy
site:arxiv.org Alon Matias Szegedy F2 second moment random signs AMS unbiased estimator lemma theorem
site:arxiv.org Hollom Portier Rademacher anti-concentration cited by tight 7/32 2026
"energy" "single-photon" test Planck law calorimetric photon detector measurement pulse energy frequency energy quantization e=hν
Hutch++ optimal stochastic trace estimation SOSA DOI 2021 Meyer
site:arxiv.org Hutchinson trace estimation algorithm estimator weighted quadratic rank one trace 2025
~~~
