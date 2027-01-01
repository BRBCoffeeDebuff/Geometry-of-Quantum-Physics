# 78S · Does one physical clock allow every set of marginal firing rates?

1 January 2027 UTC · [Source 01f35673](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/01f35673657bc5dd71906cb059b980f12333958e) · [Plan](../RESEARCH_PLAN.md)

## Research gap

[78R](twotimes.md) replaces an optical waveform by a few conditional firing probabilities. Test whether that relaxation is sharp in its stated family. Compare actual translations with the same magnitudes and different signs on the eight paths outside A. Try to make all extra travel times differences of a clock reading assigned to each setting. Determine whether the loop sums alone predict the optimum. Test residual loops and the ends of a finite time window separately.

## Closest prior results

* Gao, Brodzki and Mukherjee, [Theorem 2.1 and §1.2.1](https://arxiv.org/pdf/1610.09051#page=8), [Discrete Comput. Geom.](https://doi.org/10.1007/s00454-019-00100-2), identify synchronization with trivial loop holonomy. [Contextual Fraction on Permutation Gain Graphs, Theorem 3.3](https://arxiv.org/pdf/2607.16037#page=4), July 2026 preprint, gets a noncontextual fraction from the mass of fixed points of the transport subgroup. Its transport is by permutations on a finite alphabet without open boundaries. Here only one flag is shared per edge, and information can leave through the endpoints.
* [Bläsius et al., p. 23](https://arxiv.org/pdf/2302.07657#page=23), CIAC 2023 manuscript, describe copying vertices at different times and connecting them with the required difference, citing the dynamic-flow literature. [Perfect matchings in hyperfinite graphings, Theorem 1.3](https://arxiv.org/pdf/2106.01988#page=2), 2022 preprint revision consulted, concerns regular measurable graphs of odd degree. The present question has finite commensurate shifts with continuous, finite-duration random inputs, private and common coordinates and a cost for both missing and excess records. Do not infer that an arbitrary real shift can be rounded.
* [78H](lostone-protocol.md), [78O](twoplates-protocol.md) and [78P](reroute-protocol.md) screen the measurement and matching background. Search followed synchronization, translated measurable matchings, lifts and contemporary work on contextuality. Indexed publications and open manuscripts only. No priority claim for the graph methods.

## Registered checks

Same seven settings and score as 78R. Allow a generic time-stamped classical field committed before the choices with arbitrary local time resolution. Assume pure translations in all modes. Choose $W=Nh$ and delays differing by integer multiples of a time unit $h$. The random times remain continuous. First keep A exactly repeated. Sweep all 256 sign patterns for one step on each of the eight other links for $N=8,16$. Use 31 as a held-out size. Determine the range at fixed magnitudes, retaining failure cases for the marginal approximation and for any loop-only prediction. Compare a fully aligned shift pattern, the zero profile and the most discrepant examples at 250. Then permit unequal private biases including the 4 ps bound of 78R and test its unequal rows where feasible.

Try decomposing the common time into a cell and an internal continuous coordinate. Check a combinatorial assignment against pointwise absolute error using direct enumeration on tiny instances and a distinct linear program with rational or integer upper and lower certificates on larger cases. Verify the physical reader construction on an independent input, random continuous times and multiple subcell resolutions. Seed 78019, 50,000 launches per setting for representatives, flag discrepancy tolerance .015. Check direct matched photon powers within $10^{-12}$. Erase a timing relation or wrap a finite window into a circle as a broken control. No new prospective decision. Use 78R's instrument and uncertainty budget, reporting how much a calibrated profile would change the floor and when that inference fails.

## Search log

~~~text
site:arxiv.org bipartite graph matching translation intervals delay edge shifts time copies covering double cover voltage graph maximum matching integer flows
site:arxiv.org bipartite graph lifts cyclic voltage graph gain switching cycles length graph fiber translation group matching edge assignments
site:arxiv.org graphing bipartite Borel matching translations finitely generated abelian group measurable matching almost perfect matching graphing hyperfinite
site:arxiv.org time expanded graph min cost flow bipartite matching time windows synchronization optical slot delays assignment translated intervals
site:arxiv.org constraint satisfaction marginal polytope graph covers integral optima pseudocodewords local distributions equivalence combinatorial optimization finite cover assignments
site:arxiv.org bipartite matching translated sets bounded displacement measurable Hall theorem intervals R measurable edge coloring decompositions
site:arxiv.org contextuality Kochen Specker voltage graphs measurement context cycles holonomy probability no-disturbance graph cover compatibility relation
site:arxiv.org discrete holonomy graph synchronization group edge potentials cycles angular synchronization delays network clocks loop error
site:arxiv.org translated interval binary functions optimal correlation classical optical time delay detector contextuality nonlocal shift anticorrelation time tags
site:arxiv.org timing offset graph lifting periodic frustration spin glass bipartite bounds maximum matching irregular edge coloring time
site:arxiv.org partial transport matching continuous measures finite translation delays optimal couplings marginals probability equality 2026
site:arxiv.org contextuality finite cover tree unrolling support distributions transportation fractional matching bipartite graph time measurement 2025 2026
site:arxiv.org matching graph signed vertex deficiency matching overload penalty edge cover b matching absolute deviations bipartite submodular matching cover convex costs flow minimum
site:arxiv.org time expansion constant integral transit times time-expanded network dynamic flows Ford Fulkerson theorem flows over time
site:arxiv.org time unfolding temporal graph node copies matching finite transits time layers delay minimum cut 2026
site:arxiv.org synchronization clocks holonomy balanced graph minimizing translation discrepancies time graph covers constraint satisfiability classical Kochen Specker 2026
site:arxiv.org measurable hyperfinite bipartite graphings matching translation flow approximate 2025 2026
site:arxiv.org conditional classical time correlations measurement random time shifts contextuality oscillator shifted response times discrete patterns interval graph lifts
site:arxiv.org graph timing attacks contextual fraction permutation gain graphs contextuality time delay holonomy transport 2026
"The Geometry of Synchronization Problems and Learning Group Actions" DOI official
"Perfect matchings in hyperfinite graphings" DOI
"Dynamic Flows with Time-Dependent Capacities" arxiv "time-expanded" copies vertices
site:arxiv.org exact graph lifting minimum weighted node covering penalty bipartite matching positive negative vertex weights edge cover
~~~
