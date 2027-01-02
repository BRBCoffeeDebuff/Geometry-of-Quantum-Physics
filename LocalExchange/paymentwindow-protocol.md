# 77S · How small can the store be when each mark can take time to pay for?

1 January 2027 UTC · [Source 000dffd1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/000dffd160a50ca8c01930e014973f5d1ee875ad) · [Plan](../RESEARCH_PLAN.md)

## Starting point and scope

[27G](../WaveHistory/wheel.md) solves the instantaneous lossless ledger, with arbitrary initial fill, by the range of incoming action minus cumulative count. [27H](../WaveHistory/gaps-proof.md) notes that finite payments require including the full transfer intervals. [27I](../WaveHistory/clusters.md) uses many windows and permits dumping. Do not repeat these results. Instead seek an exact **minimum capacity** for a closed store with continuous deposits. Each of the $n$ reports receives one unit during a known window. Windows can overlap. Both their starting times and their deadlines preserve the record order. Bound the **sum** of all delivery rates. Allow the device to know the entire pulse and register and to choose its initial fill accordingly. Look for a short comparison with continuous as well as sharp physical transfer, and break the instantaneous inference.

## Nearest results

* [Moser et al., Algorithm 2 and Theorem 1, p. 7](https://dl.ifip.org/db/conf/ifip10-3/dipes2006/MoserBTB06.pdf#page=7), IFIP DIPES 2006, consider feasibility for tasks using harvested energy with a store and deadline constraints. Access to indexed excerpts for this paper. [Gregori and Payaró, Definition 3](https://arxiv.org/pdf/1212.1115#page=6), [IEEE TWC](https://doi.org/10.1109/TWC.2013.011713.120621), include battery overflow and a different transmission objective. Here storage is lossless and the starting level is free.
* [Le Boudec and Thiran, Theorem 1.5.1, Eq. (1.12)](https://leboudec.github.io/netcal/latex/netCalBook.pdf#page=49), Network Calculus, Springer online edition. The largest departure function under an input and rate bound is a standard min-plus construction. [McShane extension, original 1934 paper](https://doi.org/10.1090/S0002-9904-1934-05978-0) is a related Lipschitz envelope precedent. Standard earliest-deadline scheduling and interval constraints are prior work. The intended contribution is eliminating unknown initial fill and the payment profiles for this optical comparison, then testing the simpler consequence.
* [27G literature](../WaveHistory/wheel-protocol.md) includes the Kuiper statistic, storage and previous photon comparisons. Screened scheduling, batteries, curves and subsequent indexed applications. The formula could already be in the scheduling literature. No priority assertion.

## Frozen tests

Check the resulting capacity and infeasibility conditions against independent linear optimization of individual payments on each time segment for small rational examples, a rate-infeasible cluster, a pulse with a large short burst, zero light, singleton, coincident reports and at least one change of premise. Refine temporal meshing separately from sampling. Target agreement $10^{-8}$. Seed 77019.

Proposed experiment uses the [27G gate model](../WaveHistory/wheel-test.md). Flat one-microsecond pulse, two units of action, only two physical payments on a good launch, capacity at most 1.25, rate cap 10 units per microsecond. Pad both ends. Allow every payment to occur anywhere within 120 ns either side of its **recorded** time, inclusive of timing error. Score each launch once if exactly two reports and measured absolute separation between 50 and 130 ns or above 870 ns. This is one combined decision, keep every other launch as zero. Compare a two-photon common temporal mode, independent efficient detection at least .79 when resolved, 40 ns recovery and errors of at most 10 ns per time on good launches. Use at most .015 total probability of unmodeled events including source contamination, extras and faults, independent joint calibration risk .001. Use 1,000 scheduled attempts, one-sided sampling risk .001. Seek power .95. Hold out delays outside the claimed windows, dumping and auxiliary power. No experimental data.

## Search log

~~~text
minimum storage capacity cumulative curves fluid arrivals deadlines release windows constant service rate battery arbitrary initial level network calculus energy harvesting exact storage capacity bound
preemptive flow scheduling cumulative demand request intervals earliest latest execution minimum buffer finite power energy harvesting overflow Yao Demers Shenker
energy disaggregation aggregate demand flexibility deferrable loads arbitrary duration deadlines minimum battery capacity deterministic cumulative curves rate limits
max plus network calculus min buffer release time due dates Lipschitz selection cumulative energy rate limitation energy band trajectory tunnels storage
Kuiper statistic jitter photon arrival counting energy quantum action storage continuous bounded payments random window Poisson detection point process
"minimum buffer" energy storage "cumulative" scheduling fluid release time deadlines initial charge bounded rates feasibility taut string battery dimensioning
"Lazy Scheduling" "energy harvesting" theorem lazy scheduling algorithm necessary sufficient burst energy storage capacity time requirements demand
energy harvesting data arrivals deadlines finite battery channel cumulative departure curves feasibility transmission tunnel packets directional water filling constraints arxiv
Lipschitz selection interval obstacles constraints upper lower functions least majorant McShane Whitney approximation monotone Lipschitz extension order
Le Boudec network calculus greedy shaper maximal output cumulative function arrival curves theorem min plus deconvolution release deadline curves data lossless
real time scheduling preemptive earliest deadline demand bound function processor feasibility release times Horn theorem energy harvesting finite battery scheduling 2025
energy storage size arbitrary deadlines cumulative production demand renewable scheduling buffer min capacity service curves maximum drawdown storage sequent peak algorithm Rippl 2026
site:arxiv.org energy harvesting cumulative curves deadlines energy packet transmissions finite battery min departure curves action scheduling deterministic delay constraints
"Lazy Scheduling for Energy Harvesting Sensor Nodes" 2006 DOI Algorithm 2
"Energy-efficient transmission for wireless energy harvesting nodes" doi Tutuncuoglu Gregori
~~~
