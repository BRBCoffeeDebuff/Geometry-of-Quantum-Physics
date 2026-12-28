# 30S · Can the shortest transport between times and places choose the lamp?

28 December 2026 UTC · [Source d377f7d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d377f7df077e6a68afa4863ed9b0c58d0147b926) · [30R](histories.md) · [Earlier temporal minimum](../TemporalPaths/minimum.md)

## Screen and scope

Treat the two detector histories as lines of events. Give each event a supply determined by the wave fraction at the corresponding gate. Require one whole payment at one of the two events per gate. Minimize total energy times distance, allowing supply at any gate to pay at any other. Check if choosing the later splitter can influence an earlier **observed** destination. This is one explicit interpretation of the time-space hypothesis. The metric, energy fractions, one-unit requirement and optimization are all test premises.

* [Piccoli and Rossi, manuscript](https://arxiv.org/abs/1304.7014), Theorem 13, and [Heinemann, Klatt and Munk, manuscript](https://arxiv.org/abs/2112.03581), Eq. (2), Lemma 2.1 and Theorem 2.2, give generalized transport with a mass penalty, a distance cutoff and the flat metric connection. [Mari et al.](https://arxiv.org/abs/2210.07018), problem on p. 2 and the penalties variant, combine spatial matching and delay costs. [Minimum-weight perfect matchings on the line](https://www.mathnet.ru/links/b2f8fa0594dc756e853d08c0ea34a9c9/znsl4545.pdf#page=2), indexed extract on p. 53, discusses noncrossing line matchings. Use transport, matching and cost minimization as established tools.
* [Cooperation and Storage Tradeoffs in Power-Grids with Renewable Energy Resources, IEEE JSAC](https://doi.org/10.1109/JSAC.2014.2332093), [Theorems 1–2](https://arxiv.org/abs/1407.7889), combine time storage and spatial exchange in a causal supply problem. The optimization here can look at a complete history and chooses the **demand locations** too.
* [Wharton and Argaman, Rev. Mod. Phys.](https://doi.org/10.1103/RevModPhys.92.021002), [Eq. (11) and following paragraph](https://arxiv.org/abs/1906.04313), distinguish dependence on future inputs in hidden descriptions from dependence in observable marginals. [Clemente and Kofler, PRL](https://doi.org/10.1103/PhysRevLett.116.150401) concerns arrow-of-time restrictions. The latter PDF was inaccessible in this search. Use Eq. (11) of the former as the operational test. Delayed choice and conditional correlations are separate. No measurement conditioning allowed.
* The difference from [18](../TemporalPaths/minimum.md) is that the optimization can see **both** paths and all the settings, including later ones. The difference from [30Q](balance.md) is that time displacement itself costs distance and signed temporal shifts are initially allowed. Search by transport, matching, storage, causal symmetry, temporal marginals and delayed choice included later work. Only summaries were available for some hits. No priority claim.

## Fixed comparison

Two sites A,B, no hidden bank across the experiment boundaries. Normalize the distance across sites to one. Along either line the length is a positive constant times absolute separation on the laboratory clock. Add lengths if both coordinates change. Minimize over continuous nonnegative transports with full source and sink marginals and over a binary label per gate. The calibrated p at each time gives the A share. All frequencies equal. Compare to forbidding backward transport, to choosing labels before moving anything, to standard independent photons in successive single-input splitters and to randomly directed energy packets. Check ties, simultaneous sites or times, zero gains, arbitrary spacing, swapping names, and both orientations of time.

* Equal halves, trains of 1 through 8 with gaps .25, 1, 1.5. Also irregular spacings including ties in costs and a held-out seven-gate train. Compare a reduced calculation with direct linear programming over the full space and all label strings. Use independent integer or rational checks of the two-gate cases. Absolute cost target $10^{-8}$, exact minimizer sets off ties. No random sampling required.
* For two gates sweep later settings at first share .55 and gap .25. Primary later A shares are .10 and .90. Use .002 absolute tolerance on each share and .005 on the gap in distance units. Hold out first share .43 with gap .17 and later settings .18 and .82. Test conventional photon flags with the [30Q mixture and response](balance-protocol.md) at the actual settings. Choose a fresh fair later setting **after** the first raw record is closed. Score one if the first A bit equals the indicator of the low later setting, zero otherwise. Keep all records. Include both sites, timing, losses and missed gates.
* One planned comparison on 128 independent two-gate blocks. A sum below 96 challenges a rule predicting near-perfect agreement. A sum at least 96 challenges independence. Budget .02 adverse probability on each side for readout, input error outside tolerance and setting leakage combined. Require size below .005 and power above .95 in each direction if a robust separation actually follows. Otherwise withdraw. Conventional independence relies on fresh settings and a completed prior record. A simulation with boundary data cannot show physical backwards signalling.

## Search ledger


~~~text
m5613  optimal transport two parallel lines cost temporal displacement L1 highway graph two rails matching red blue random walk expected minimum truncated distance partial matching iid signs
m5614  1D flat metric signed atomic measures bounded Lipschitz norm algorithm dynamic program linear unbalanced Wasserstein total variation L1 generalized earth mover Krupski Piccoli Rossi
m5615  minimal average cost matching opposite iid signs on line truncated distance unmatched cost one dimensional bipartite matching penalty cancel adjacent opposite signs random support
m5616  flow energy balancing grid storage transmission spatial temporal absolute cost capacity random walk 1-D online optimal transport stochastic two buses wind energy stochastic linear cost
m5617  earth mover distance on ladder graph time path parallel copies flows rectangle Wasserstein graph two rails power law optimal matching random random iid
m5618  holography worldlines geometric cost through time retrocausal photons action transfer energy conservation delayed choice stationary histories predictions detectors light 2026
m5619  flat distance between atomic measures expected iid random signs discrete path bounded Lipschitz discrepancy gambler ruin wave two sides
m5620  optimal matching two colors Bernoulli infinite line bounded distance maximum cost penalties unmatched points 1d random matching expected cost nearest neighbor
m5621  path graph unbalanced optimal transport total variation l1 Kantorovich Rubinstein discrepancy Wasserstein bounded cost exact algorithm signed points 2026
m5622  minimum weight perfect matching points on line non-bipartite sorted consecutive points optimal partial unmatched penalty adjacent metric Monge assignment
m5623  minimum weight matching with penalties points line greedy algorithms price leaving point single minimum total costs match or unmatched one dimensional metric consecutive demand
m5624  optimal transport from half masses both sites to binary marginals label selection product metric L1 graph Wasserstein min location rounding independent observations time split assignment
m5625  economic dispatch minimum imbalance power balancing temporal load shift demand matching transportation across space and time renewable storage surplus assigned binary demand placement
m5626  perfect matching nearest neighbors line monomer dimer problem weighted matching unmatched price gap RNA folding line metric penalty arbitrary distances
m5627  discrete Wasserstein metric two copies locations product mapping bipartite partial match unmatched points capped cost kantorovich rubinstein distance matching persistence diagonal equal mass theorem
m5628  retrocausal histories matching advanced wave absorber energy transaction photon exchange Bell action minimum classical quantum time symmetric 2026
m5629  retrocausal model quantum mechanics no backwards in time signalling temporal Bell future settings affect earlier outcome conditional probabilities causal inference process matrices temporal signaling
m5630  Wasserstein projection rounding probabilities {0 1} balanced assignment temporal lamp detector split two sites transport where unequal intensities site selection energy optimal location quantum retrocausality
m5631  retrocausal quantum mechanics minimum action two-time boundary conditions Born rule restriction measurement independence no signalling fine tuning Leifer Price Wharton argaman 2026
m5632  physical advanced action minimizing histories photon path selection delayed choice future setting influence hidden variables outcome quantum no backwards in time signalling experimental test temporal quantum correlations
m5633  no signalling in time condition marginal probabilities past measurement later interventions temporal correlations arrow of time Clemente Kofler equations no signaling in time NSIT
m5634  Clemente Kofler no fine theorem arrow of time AoT conditions temporal correlations conditional probabilities earlier summing later outcomes arxiv equation
m5635  temporal correlation polytope arrow of time earlier marginal independent later settings Hoffmann Budroni 2018 signallability temporal quantum measurement
~~~
