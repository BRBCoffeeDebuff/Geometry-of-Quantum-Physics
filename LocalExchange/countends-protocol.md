# 78T · Can a count of connected groups replace the whole timing optimization?

1 January 2027 UTC · [Source 12bc14c6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/12bc14c6043105cdc040ce5d063992e195243673) · [Plan](../RESEARCH_PLAN.md)

## Question and literature

Keep [78S](clockgraph.md) with exactly repeated private paths and integer differences in units of $h$ elsewhere. The random times are still continuous. Every setting on the four-vertex side of the signed sum has only **two** public paths. Replace such a setting-time point by an edge between the two points it can reach. Treat ends, private bits and possible collisions explicitly. Is there a direct formula for the deficit? In particular test whether increasing the timing range changes the number of slots saved by timing errors once the ends are separated.

* Kanizo, Hay and Keslassy, [technical report TR11-02, Lemmas 1–3 and proof of Theorem 1](https://arxiv.org/pdf/1007.1946#page=4), obtain maximum matching sizes for a side of degree two by counting tree components. The deterministic argument is prior work, including its connection to orienting edges. Here some demands and endpoints can be satisfied from the boundary, and privately preassigned marks can remove demands.
* Friedman, Izsák and Silberman, [Abelian Girth and Girth, §2 and Lemma 2.6](https://arxiv.org/pdf/1511.03678#page=6), 2015 preprint consulted, use closed nonbacktracking walks traversing each edge equally often in either direction. The graph made of three paths joining two vertices is one of their basic shapes. This matters because an edge-balanced walk returns a clock to its starting time for every set of signed delays. The physical interval can truncate the walk.
* [78S](clockgraph-protocol.md) screens graph lifts, finite schedules and synchronization. Searches included related allocation results, periodic graph growth and later work. Access limited to indexed results and public texts. No priority inference for any graph lemma. Test the detector application, the precise treatment of endpoints and the onset of stable behavior.

## Planned test

Derive an elementary formula component by component under the stated preparation, score, two independent time draws and exactly repeated private links. Include all four fixed private bit lists. Try to prove eventual linearity in the number $N$ of time cells for each fixed integer delay profile and give a constructive threshold in terms of maximum displacement. Test the tempting guess that the value is just the maximum of zero and $N$ minus the long-window saving for **all** $N$. Preserve the smallest exception. Test a setting-independent boundary delay as a control. Extend to a width that is not a whole number of cells only with an explicit measure argument.

Use the saved 256 sign patterns in 78S as external regression values, without importing its solver. Sweep integer widths through at least 24, and compare against an independently built bipartite assignment on all small widths and selected signed profiles. Check at least 100 further integer profiles with shifts up to three cells and zero, testing stability beyond the claimed threshold and holding a substantially larger width out. Exact integer agreement is required. Include a noninteger width and Monte Carlo over the continuous within-cell coordinate (seed 78020, tolerance .005 on average cost for 100,000 draws). Remove an endpoint rule as a broken control. No extra experimental decision, use 78R for the calibration comparison.

## Follow-up prior work during the proof

The first finite scans suggested a shorter approach than controlling the size of a boundary layer by an edge-balanced walk. [Levit and Mandrescu, Theorem 1.3(i)](https://arxiv.org/pdf/1102.1138#page=3), 2011 preprint, record supermodularity of Hall deficiency. [The Mendelsohn–Dulmage matching result, §1](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1971/Archive/ERL-m-328.pdf#page=4) combines two matchings to cover required vertices on both sides. Use these established results for moving finite windows. Queries 24–30 below were added after preliminary scans of short windows. The original test criteria are unchanged.

## Search log

~~~text
site:arxiv.org incidence maximum matching pseudoforest orient vertex indegree one number of excess edges connected component graph bicircular matroid
site:arxiv.org cuckoo hashing graph two choices stash number of edges excess vertices component deficit orientation matching
site:arxiv.org matching bipartite one part degree two deficiency graph cycles forests vertex cover k orientable
site:arxiv.org bicircular matroid rank pseudoforest Tutte transversal representation matching graph formula rank number acyclic components
site:arxiv.org gain graphs derived cover Z periodic graphs maximum matching deficiency translation boundaries loop counting lift stabilization linear recurrence
site:arxiv.org parametric bipartite matching strip periodic graph ground state transfer exact linear stabilization determinant translation finite strips minimum edge covering
site:arxiv.org combinatorial discrete time shifts orientations pseudoforest excess of edges max cuts matching rank per connected component 2026
site:arxiv.org 2025 2026 orientability graph matching number deficiency pseudoforest bicircular rank optical contextuality parity proof
site:arxiv.org graphing measurable matching tree components orientations cost graph translates perfect matching classification
"Maximum Bipartite Matching Size" Cuckoo Yishay Arbitman DOI journal journal publication application
site:arxiv.org indegree orient graph prescribed degree excess component pseudoforest absorbing vertices linear arboricity irregular graph deficiency edges
site:arxiv.org periodic quasi-linear Presburger matching strip graphs bounded pathwidth min plus matrix eventually linear periodic sequences 2026
site:arxiv.org periodic covers subshifts graph lifts line graph fixed finite graph strips finite-state dynamic programming minimum ground energy saturation thresholds
site:arxiv.org 1 dimensional periodic graph covers components cycles counting asymptotics boundaries additive gains spanning cycle graphs
site:arxiv.org temporal contextuality partial marginal constraints repeated clocks shifted links hidden motion coverage rank failures optical parity
site:arxiv.org abelian girth graph edge neutral nonbacktracking walk theta graph fundamental group commutator abelian cover length independent
site:arxiv.org abelian lift inevitable cycles theta graph edge neutral walk universal abelian cover graph girth 2026
site:arxiv.org bipartite graph matching temporal translation deficiency boundary effects periodic matching combinatorial application signal
site:arxiv.org local limit abelian graph lift components translation loops unimodular integer images rank two commutator cycles
"Abelian girth" Friedman Izsak Silberman arxiv edge neutral
"Abelian girth" theta graph neutral shortest walk lemma arxiv DOI
site:arxiv.org "edge-neutral" theta Abelian girth minimum non-backtracking length
"Maximum Bipartite Matching Size" Kanizo Keslassy 2013 "IEEE" DOI Cuckoo Hashing
site:arxiv.org Hall deficiency function interval translation supermodular maximal matching neighborhood set sizes convexity deficiency graph windows
site:arxiv.org matching deficiency supermodular function critical set union intersection Hall theorem bipartite critical independent sets maximum
site:arxiv.org transversal matroid rank submodular matching prescribed covered vertices two matchings cover both bipartite Dulmage Mendelsohn
site:arxiv.org supermodularity max flow matching Hall's marriage convex interval length translated windows
site:arxiv.org interval graph matching boundary shift translation convex sequence Hall deficiency sum maximal matching expected matching time expanding windows
site:arxiv.org max matching convex deficiency increasing interval periodic graph finite strip optical timing placements 2026
"matching" "both" bipartite graph saturates subsets two sides theorem Dulmage Mendelsohn simple proof union matchings
~~~
