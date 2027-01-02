# 78W · Can a few sums of path delays replace all the time cells?

1 January 2027 UTC · [Source 3580ca91](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3580ca9178042c89df29198f4d40c1344fe93333) · [Plan](../RESEARCH_PLAN.md)

## Hypothesis and priority screen

Use [78T](countends.md) and [78U](uncutclock.md) exactly, including both perfectly repeated private paths. For each fixed private bit pattern except both on, one side of the settings graph has one more member than the other. Look at the largest sets attaining its Hall deficit as a time interval grows. Try to prove that on a long enough interval the maximizing sets are intervals, with independent left and right endpoint contributions. Seek a pair of ordinary weighted assignments on the original small graph, possibly expressible as the range of a finite list of signed sums. If successful, test whether the direct linear change bound suggested in [78V](clockerror.md) follows. The preliminary scans in 78V inform this hypothesis. They cannot validate it independently.

* [Topkis, Minimizing a Submodular Function on a Lattice](https://doi.org/10.1287/opre.26.2.305), Operations Research 1978. Monotonicity of extremal optimizers in nested domains is established methodology. [Levit and Mandrescu, Theorem 1.3(i)](https://arxiv.org/pdf/1102.1138#page=3) state supermodularity for bipartite deficiency. [78T's literature](countends-protocol.md) covers the other side of a simultaneous matching.
* Ford and Fulkerson, [Constructing Maximal Dynamic Flows from Static Flows](https://doi.org/10.1287/opre.6.3.419), Operations Research 1958, and [flows over time notes, §2](https://www.or.uni-bonn.de/lectures/ws11/flows_over_time/flows_over_time.pdf#page=8). Static optimization for a finite time horizon and repeated flows is prior. Here all transport is by equality at translated arrival times, the displacements can have either sign, an unmatched appearance can serve locally, and one receiver has independent time.
* [Assignment duality, §4.1, Eqs. 12–16](https://www.math.cmu.edu/~af1p/Teaching/OR2/Notes/OR_notes.pdf#page=22). We use only finite matching and linear program duality. Public texts and indexed results, with follow-up searches on interval transport, synchronization and dynamic flows. No novelty assertion about those tools. The issue is whether they give a formula for this optical experiment.

## Registered tests

Compute the candidate on the original vertices only. Check separately every fixed relevant private bit list. Require exact agreement with 78T's 256 signs and 128 other recorded profiles, including mixed and zero cases. Compare to a separately implemented finite matching on at least 100 fresh integer profiles, including negative, asymmetric and repeated shifts, and several widths below and above the first positive error. Test a missing end option, ignoring paths to an already occupied setting and a single permanently chosen private strategy as broken controls. Verify the range formula by a different optimization method and explicit extremal examples. Check real shifts using the radical profiles and 1 fs tolerances in 78U. Distinguish a guaranteed change bound from an attained calibration interval. Use seed 78023, exact integer checks and tolerance $10^{-8}$ on any floating linear programs. No additional statistical decision.

## Search log

~~~text
site:arxiv.org monotone comparative statics lattice supermodular largest maximizer nested parameter domains Topkis theorem Hall deficiency critical set
site:arxiv.org graph matching Hall deficiency maximal critical sets intersection supermodular nested adjacency neighborhoods vertex addition
site:arxiv.org bipartite matching minimum cost dual variables integral assignment LP node potentials maximum weight matching Kuhn Munkres strong duality
site:arxiv.org interval translation graph optimal cover supermodularity Hall movable windows decomposing left right dual assignment clock delays
site:arxiv.org dynamic matching time expansion temporally repeated flow minimum cut Ford Fulkerson earliest arrival edges delay length time horizon node potential min cost stationary solution
site:arxiv.org dynamic flows over time maximum value time horizon dual earliest cut threshold assignment compressed periodic structure Fleischer Skutella theorem
site:arxiv.org range of signed edge weights perfect matchings width maximum minus minimum sum graph flows perturbation Lipschitz optimal delay
site:arxiv.org bipartite matching finite interval repeated time slots delays Hall critical deficiency cut transit times time-expanded graph one per window shift
site:arxiv.org supports timing ambiguities cycle sums graph delay spread clock synchronization minimax tree matching universal timing threshold
site:arxiv.org measurement contexts time window graph transportation repeated assignment Kochen Specker real delays one sided capacity 2026
site:arxiv.org combinatorial matching delay flows over time threshold cut fastest increasing paths 2025 2026 timing networks
site:arxiv.org Birkhoff theorem degree 2 transportation integral dual matching covering cost maximum sparse bipartite assignment
"Maximal Flow Through a Network" Ford Fulkerson 1958 "Dynamic" DOI temporally repeated flows
"Minimizing a Submodular Function on a Lattice" Topkis comparative statics Theorem 6.1 1978 DOI
"minimum cost" "assignment problem" "dual" bipartite matching lecture notes integrality complementary slackness weighted matching PDF Princeton
"maximum flow over time" "temporally repeated" theorem lecture notes pdf graph min cut time horizon 2026
site:arxiv.org duality weighted bipartite matching Konig Egervary theorem dual potential sum vertices integrality
site:arxiv.org optimization over integer translations matching bipartite maximum cost timing synchronization assignment node potentials delays transport
site:arxiv.org dynamic flows over time priority maximum cost assignment temporal cuts intervals node delay matching earliest arrival 2026
~~~
