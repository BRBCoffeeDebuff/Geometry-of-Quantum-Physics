# 77T · What can two timestamps exclude if surplus action may be discarded?

1 January 2027 UTC · [Source cffde3d3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cffde3d3b427e038c02874d021b7ed19c9ae5a91) · [Plan](../RESEARCH_PLAN.md)

## Smallest comparison

Keep [77S](paymentwindow.md) but allow a full initial store and unlimited spillage. For ordered equal-unit windows, nonnegative absolutely continuous input and a maximum payment rate at least as large as the incident rate, find the exact eligibility region. Then derive the full pair alarm in the flat two-unit pulse, including early and late windows, and compute its ideal and jitter-protected probabilities. Compare to the closed store and to using the gap alone.

## Precedent and scope

* [Moser et al., Theorems 3–5, especially Theorem 5 on PDF p. 16](https://tik-old.ee.ethz.ch/file//739258f48f3da19b2ef396f5388fdeda/rts07.pdf#page=16), [Real-Time Systems 37](https://doi.org/10.1007/s11241-007-9027-0). The minimum of available energy (including initial storage) and integrated processing capacity bounds interval demand. This central scheduling idea is established. Their admission test uses demand and source envelopes as functions of interval length. Here the calibrated arrival curve and actual report windows are fixed individually. Re-derive the precise event in measured coordinates, including the end of the light. [Later real-time scheduling paper](https://doi.org/10.1109/TETC.2013.2296537) on feasibility checked via indexed excerpts.
* [77S's earlier scheduling screen](paymentwindow-protocol.md) and [27G's Kuiper and detector comparison](../WaveHistory/wheel-protocol.md). Uniform spacings and triangle areas are elementary. The aim is an optical rejection region robust to unknown physical timing and dumping. No priority claim for the scheduling criterion or its application. Access limited to searchable and open material.

## Comparison before the new decision

Use the same flat profile, two photons, fixed gate and 1.25-unit capacity as 77S. Each mark can be funded anywhere within .12 microseconds either side of its recorded time. Maximum aggregate rate 10 units per microsecond. Verify whether the union of the following strict inequalities in microseconds exactly characterizes impossible pairs even with spillage. The second time is before .255, the first after .745, or the gap below .135. Seek a robust subregion allowing timing errors of .01 per mark, resolution at .04, efficiency .79 and an additive fault probability of .015 including preparation errors. Score a launch once only for exactly two reported times in the union. All others count as zero. Allow 240 attempts, .001 conditional upper-tail sampling risk and .001 joint calibration risk. Target .95 power. Other allowances including half-widths up to .4 are diagnostic. Account for both decisions in 77S–T if used.

Compare the criterion against a fresh flow optimization or schedule construction on arbitrary input curves, including a deliberately broken rate order. Independently integrate over time and simulate quantum arrival pairs without generating them from the alarm probability. Vary timing discretization separately from sampling. Target $10^{-8}$ on exact comparisons. Seed 77020.

## Search log

~~~text
fluid energy harvesting scheduling interval feasibility spill storage battery capped leakage finite energy capacity energy processing deadline necessary sufficient maximum cumulative demand no overflow lazy scheduling
deterministic energy harvesting task scheduling feasibility check battery size demand intervals maximum storage harvesting constant power scheduling power cap Moser Chettto
Kuiper distribution two samples discrete random time closed interval rank Kolmogorov Smirnov two events uncertain observations empirical cdf interval censored exact bound
site:arxiv.org "battery" scheduling feasibility "demand bound function" finite energy harvesting deadlines worst case overflows 2025 capacity
two photon arrival time difference jitter coincidence window exact detection gap occupancy Fock state optical absorber threshold energy photocounting timing 2025
polytopes order statistic probability joint spacings uniform empirical cdf boundary crossings Steck determinant two sided Smirnov statistic formula rank events 2026
"Real-time scheduling for energy harvesting sensor nodes" "Theorem" 37 233 DOI necessary sufficient deadline capacity Moser
"Real-time scheduling for energy harvesting" demand-bound "Theorem 3" battery capacity necessary sufficient Moser pd ≥ ph
empirical distribution uniform order statistics boundary crossing test Steck 1971 determinant two-sided rectangle arxiv generalization joint exact
~~~
