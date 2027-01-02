# 77H · For one unit of action, which group best exposes a split?

1 January 2027 UTC · [Source 31baea50](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/31baea507c32dabb9970452ef4ff25d487f883f4) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

[77G](randomgroup.md) concerns arbitrary totals. Now assume one independently calibrated total with nonnegative shares across $m\ge2$ locations. Choose one group without knowing the shares. Study the worst conditional mean score given that no location exceeds 75%. Compare a uniform group of fixed size, arbitrary random design and a fully informed adversary choosing the share vector before the sample. Compare both $\sin^2(\pi y)$ and $4y(1-y)$ for a group total $y$. Ask whether one design is optimal for both scores. Keep the [original finite-time question](../PhaseRouting/FollowUp/deposits.md) in view. Here the center is included, so a single site could be the center.

## Nearest work

* [Simple random sampling, Penn State STAT 506, Lesson 1, Definition 1.5](https://online.stat.psu.edu/stat506/Lesson01) and the pair inclusion probabilities in [SRS, page 2](https://teaching.slmc.fr/elstat/handout_15.pdf#page=2). The quadratic response is a sample variance or probability of separating two independent draws. Averaging cuts over pairs is the usual random partition comparison. [77G screen](randomgroup-protocol.md) gives the independent-inclusion interference calculation. Here ask for a sharp constrained worst case for fixed-size, correlated inclusions.
* [Grangier, Roger and Aspect](https://doi.org/10.1209/0295-5075/1/4/004), EPL, 1986, anticorrelation of detector events after a splitter. [Single-photon path entanglement](https://arxiv.org/pdf/2104.08216#page=2), [Quantum 6, 671](https://doi.org/10.22331/q-2022-03-22-671), studies an entanglement witness. The present comparison is of classical analog fractions of the same stored whole. Neither coincidence counts nor an entanglement witness can be read off from those amounts. Indexed and open sources, no priority claim.

## Decision before computing

First ask for the maximin value at the .75 cap and extend only with proof. Search for distinct least favorable allocations and odd-size exceptions. Enumerate all subsets on small arrays, compare with a linear program over arbitrary group laws and a separate share grid. Refine share resolution and sampling separately. Try mass distributed across many cells, two large entries, unknown total and a group chosen too early. Target $10^{-8}$ agreement for exact adversary supports and .005 in large random samples. Seed 77008.

One illustrative design uses nine sites, one total, and the quadratic score with the best worst-case lower bound. Use 4,000 independent trials, independent .003 mean score uncertainty at joint calibration failure risk .001 and one-sided .001 sampling risk. Test all-in-one against a 20% mixture of capped trials, seeking .95 power even for the least favorable allocation. Keep losses. Compare with [Note 13's independent certified fractions](../PhaseRouting/FollowUp/certified.csv) at the 70/30 setting and refer to the existing turn experiment. Develop a separate test for genuine sharing if the center is a loophole.

## Search log

~~~text
weighted random subset sums minimum expected sin squared total weights one maximum weight bounded split shares convex order random sample size
weighted Bernoulli average expectation concave Jensen uniform mixing beta distribution majorization convex order Schur
energy partition inverse participation ratio random binary grouping optical detector intensity variance participation ratio speckle random masks
beam splitter partial energy sharing one photon anticorrelation classical split square phase detection moving interferometer intensity antibunching 1986
distribution free lower bound maximum atom concentration function random subset sum Shapley weighted voting cumulative weights
optimal binary hashing single random measurement maximum weight probability vector collision probability balanced partition worst case quantum measurement testing heavy hitter
balanced random cuts complete graph maximum separation probability minimax pair distances bipartitions code Plotkin bound equidistant random cuts
site:arxiv.org two-bin independent random hashing test largest atom probability single photon threshold detector splitting balanced energy
site:arxiv.org sinusoidal phase concentration subset sum bounded weights Bernoulli partition Jensen convex order
site:arxiv.org two-photon anticorrelation Grangier Roger Aspect click probabilities single photons heralded beam splitter anticorrelation alpha
site:arxiv.org Neyman randomization finite population variance hypergeometric simple random sampling without replacement formula
without replacement finite population sample mean variance formula simple random sampling finite population Libretexts variance equation
pair collision probability randomized balanced partition hashing Gini Simpson concentration index sampling without replacement
site:arxiv.org probability vector maximum entry fixed index of coincidence collision entropy sharp Harremoes Topsøe
site:arxiv.org multipartite single photon measurement witness single excitation detection mode partitions entanglement photon number
site:arxiv.org detector analog full counting statistics energy sharing Fano factor partition shot noise optics
~~~
