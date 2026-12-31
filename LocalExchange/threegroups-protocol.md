# 64Q · Which phase masks force one quadratic response on many modes?

31 December 2026 UTC · [Source 498fda12](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/498fda1205b86d255f6d178c12f1570d48a7b3c2) · [Plan](../RESEARCH_PLAN.md)

## Question and screen

Apply [64P](fourphases.md) on either side of a cut of the modes into two groups, controlling the phase of one whole group. Are different binary labels per mode sufficient? Test the four corners of a square first. As an alternative use partitions into three groups separating every triple at least once. Count independently set masks separately from input preparations.

* [Sorkin, hierarchy lemma, pp. 5–6](https://arxiv.org/pdf/gr-qc/9401003#page=6), [published](https://doi.org/10.1142/S021773239400294X), gives pair additivity from vanishing third differences on all disjoint triples. [Namdar et al., Eqs. (2)–(3)](https://arxiv.org/pdf/2112.06965#page=2), [Physical Review A](https://doi.org/10.1103/PhysRevA.107.032211), illustrate the physical limitations in a nonlinear triple slit. See [45A](../OpticalStates/fourcopies.md) for why controlling path order alone does not control phases. The issue is to get both properties on many complex modes from a short list of physical mixing tests.
* [Kurz, §1](https://arxiv.org/pdf/2310.13563#page=1), [Examples and Counterexamples](https://doi.org/10.1016/j.exco.2024.100139), states the trifferent code property and studies short lengths. Use this established combinatorial object only as a schedule of optical groupings. Search included later examples, frame functions on products, polynomial restrictions, and phase-mask approaches. No priority or optimality claim.

## Before calculation

Test an alternative on four modes $a,b,c,d$ indexed by 00,01,10,11. Add $\Re(\bar a d)|bc|^2/(|ad|^2+|bc|^2)$ to half the total intensity. Use zero for the added term if the denominator vanishes. Test all six pairs, all four three-mode restrictions, both single-bit cuts and a new cut isolating the first mode. Compare positive quadratic forms propagated through the couplers. Require agreement to $10^{-10}$ where predicted. Construct a ternary schedule for 128 modes, check every triple and count distinct cuts. Try a held-out detector that passes all the single-bit tests.

Primary preparation uses equal magnitudes at unit norm and phase on the last mode chosen to cancel the transmitted midpoint phase on one traversal. Align the first mode, delay the other three. Compare 60,000 independent launches each open and recombined. Count all launches, assigning zero to ambiguous events. Reject balance for absolute difference above .017 if combined bias at most .003. Seed 64017. Additional partitions and sweeps are diagnostic.

## Search log

~~~text
site:arxiv.org optical linear coherence tomography binary phase masks higher order interference functional equation Born quadratic intensity many modes tests Sorkin
site:arxiv.org separating family subsets bits pair triple interference detector Born rule path groups marginal degree multi affine
site:arxiv.org affinely dependent monomials torus invariant interpolation convex polytope continuous homogeneous functions multigraded polynomial finite support Newton
site:arxiv.org Sidon sets binary cube uniquely decodable pair sums separating codes two frameproof hypercube neighborly 01 polytopes
site:arxiv.org pairwise separating codes binary addition B2 set 2-neighborly hypercube separating systems (2,1)-separating encoder
site:arxiv.org Born rule quantum measure grade 2 additivity binary partitions higher order interference phase masks nonlinear response 2026
site:arxiv.org Gleason theorem multiqubit product states unentangled frame functions separate quadraticity unentangled Gleason Wallach
site:arxiv.org perfect 3 hash codes trifferent ternary triples three distinct logarithmic separating probabilistic bound 2026
site:arxiv.org trifferent codes 6 3 length 3 maximum size 3-perfect hash triangle Frobenius sequences
site:arxiv.org Sorkin grade 2 sum rule interference all triples quantum measures higher Mobius transform Gudder
site:arxiv.org optical nonlinear triple slit Sorkin rules sum experimental path independence Born phase tests multi-path 2026
site:arxiv.org trifferent codes upper bound 3/2 Holzman Kurz 2025 2026 constructive finite sequences maximum
"Experimental Higher-Order Interference in a Nonlinear Triple Slit" Namdar DOI journal
"Experimental Higher-Order Interference in a Nonlinear Triple Slit" "doi.org/10."
~~~

Publication check after registration corrected the journal link for Namdar et al. The preprint and experimental design are unchanged.
