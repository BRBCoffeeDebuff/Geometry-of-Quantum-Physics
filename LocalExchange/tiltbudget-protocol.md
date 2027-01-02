# 67E · How much must the split vary to fund a record of full marks?

31 December 2026 UTC · [Source 34323687](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/34323687a2349b85da16f23e51756d32e4c0713f) · [Plan](../RESEARCH_PLAN.md)

## Scope and nearest work

Relax [67D](paidpairs.md) to **one total energy unit per launch**, divided arbitrarily between the two selected arms. Require equal ensemble means in each pair but allow the split to depend on the whole record, including future settings. Start each lamp full, capacity $K$, allow local loss and forbid outside energy. A reported event removes one unit by the end of the gate. Minimize the sum over gates of the absolute change in the first active share from one half. This is energy diverted from the equal split, charged once. Look for a lower bound based only on pair choices and reports, and test whether it is sharp in this deliberately generous class. Do not interpret a hindsight schedule as a local source.

* [30Q's exact path argument](../Absorption/balance-proof.md) covers transfers between two complementary stores with fixed total, one payment on each gate and unrestricted transfers. [67D](paidpairs.md) allows blanks and changing pairs but a deficit is paid from outside. Here a gain for one store simultaneously removes income from another. The earlier minimum is a lower bound to check.
* [Tutuncuoglu and Yener, §VII, Definition 2 and Lemma 4](https://arxiv.org/pdf/1508.05084#page=9), [IEEE Trans. Commun.](https://doi.org/10.1109/TCOMM.2015.2469692), optimize throughput for finite cooperating batteries. [Padakandla et al., Eq. (11) and §III](https://arxiv.org/pdf/1503.04964), [IEEE Trans. Commun.](https://doi.org/10.1109/TCOMM.2015.2415777), optimize a sensor backlog cost. [Renewable Energy Sharing, p. 6, Fig. 3](https://eprints.whiterose.ac.uk/id/eprint/139707/1/Doris_IEEE%20TGCN%20final.pdf#page=6), [IEEE TGCN](https://doi.org/10.1109/TGCN.2018.2876005), uses minimum-cost flow to move power between stations. Count the network method and [Rockafellar, §4A, integrality theorem](https://sites.math.washington.edu/~rtr/papers/rtr102-NetworkFlows.pdf#page=115) as prior. The present objective is to fund a specified history with a limited variable split and no grid supply.
* [Banerjee, p. 33](https://arxiv.org/pdf/2612.03429#page=33), December 2026 preprint, discusses anticorrelation and which elements of the light–matter description need quantization. [Cameron et al., abstract](https://arxiv.org/abs/2608.09205), August 2026 preprint, test a counterfactual angular-momentum constraint. Those address different records. See also [67D's threshold and storage screen](paidpairs-protocol.md). Used accessible articles, citations and indexed later results. This is a comparison within the model, with no assertion of priority.

## Test fixed before computing

Independent random pairs AB, AC, BC, uniform. One photon, ideal equal mode input, absorption efficiency $\eta$, full recovery, zero dark counts. The law per gate is $(1-\eta,\eta/2,\eta/2)$ for blank and either named active mark. The powered simulation of 67D can imitate it for $\eta\le2/3$. A randomly directed whole particle can pay any single mark. Fixed equal classical halves are the other endpoint. Compare total adjustments with immediate correction only at shortfall, independent external payments and global fractional linear programming. Keep counterexamples. Check enumeration on short words and the first 18 [saved records](paidpairs-records.csv) to $10^{-8}$, and compare the saved sample to fresh simulation. Use $\eta=0,.25,.5,1$, $K=0,.5,1,2$, hold out $.6$ and $1.5$. Include a record that rescales the action unit as a control.

Use 20,000 independent 64-launch blocks at $\eta=.5,K=1$, seed 67005. Primary score is minimum total diversion per launch, range $[0,.5]$. Reject mean absolute diversion at most .004 if average score exceeds .012, with total adverse score bias at most .002. Test size and misses with bounded-variable inequalities. Include all blocks. Treat malformed records conservatively and distinguish a separately justified fluctuation calibration from a mean split measurement. All secondary variants are exploratory.

## Search log

~~~text
energy harvesting network finite batteries optimal energy cooperation storage losses energy transfer minimum cost flow time expanded graph two users max flow min cut sharing resources
site:arxiv.org energy cooperation multiple users batteries finite capacity transfer optimal offline energy harvesting energy sharing temporal networks
"minimum" "energy sharing" microgrids max flow min cut batteries storage time expanded energy allocation offline network flows
site:arxiv.org beam splitter photon quantum optics energy conservation classical wave detector memory imbalance arrival records finite battery local threshold
site:arxiv.org fluctuations incident energy beam splitter single photon energy detection hidden variables anticorrelation energy imbalance single photons trial variation memory
site:arxiv.org minimum cumulative absolute imbalances reflection interval total variation constrained storage sharing two stochastic reservoirs energy dispatch duality
site:arxiv.org "Energy Harvesting Networks with Energy Cooperation" finite batteries postponing transfers greedy offline Tutuncuoglu
energy storage energy sharing renewable minimization online offline performance upper bound two storage nodes greedy optimal transmission finite battery "Energy sharing" "greedy"
time expanded network energy storage "minimum cost flow" capacity offline electricity sharing multiple locations battery arxiv integral flows
site:arxiv.org finite horizon expected offline optimum dynamic programming state compression online problems metrical task system work function distribution exact ratio stochastic
site:arxiv.org single photon energy conservation local wave detection continuous field threshold classical photoelectric experiment correlations 2026
"Energy Harvesting Networks with Energy Cooperation: Procrastinating Policies" doi 2015 2016 IEEE
"Integrality Theorem" minimum cost flow network integral capacities supply demand theorem notes
"Renewable energy sharing among base stations" DOI min cost max flow
"Energy Harvesting Networks with Energy Cooperation" "online" 2025 2026 batteries performance greedy
"Where does the quantum step sit" Banerjee quantum coherence beam splitter detector loophole 2026
~~~
