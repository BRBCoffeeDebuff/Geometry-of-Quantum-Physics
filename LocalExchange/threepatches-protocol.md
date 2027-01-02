# 87H · Can the unknown motion switch among three possibilities?

2 January 2027 UTC · [Source 56d2502e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/56d2502eb1b082ee0d4deca073ed7d6835765bed) · [Plan](../RESEARCH_PLAN.md)

## Claim to screen

The [three-rotation counterexample](firstcap.md) makes the two binary programs pass. Keep the same power memory and permit up to three repeatable maps with unknown, even seed-dependent switching at a fixed first setting. Compare a calibrated analog read of the final normalized power share with binary threshold statistics. Bound how much of the independent-rank prediction these maps can reproduce. Include missed signals as possible errors.

[Efficient algorithms for the interval maximum coverage problem](https://doi.org/10.1016/j.tcs.2026.115802), TCS 2026, preliminaries and algorithm excerpts, treats points covered by a finite interval family. [Online maximum k-interval coverage, §4.1](https://arxiv.org/pdf/2011.10938#page=10), manuscript, treats total covered length. [Floyd and Warmuth, Theorem 6](https://mwarmuth.bitbucket.io/pubs/J30.pdf#page=12), Machine Learning 21 (1995), give a sample compression bound. [Gap-measure tests, §3](https://arxiv.org/pdf/1906.01465#page=4), [journal](https://doi.org/10.14355/srl.2015.04.003), test uniformity by maximum spacings. The optimizer, anchoring technique and spacing ideas are prior mathematics. We need a geometric diameter in the correct coordinates and a power bound allowing a random number of early positives and adversarial bad records. Other searches covered finite temporal memory, later coverage algorithms and mixture support. Partial text, selected passages and abstracts. No priority inference.

## Rules set before calculation

First cut $1/64$ known within .00025. Up to three reference maps, each stretching angular distances by at most 1.05 on the actual first cap. Angular deviations at most 1° from some reference on each good run, final angle readout error at most 0.5°. At most .0001 gross failure probability per independent start. For 20,000 starts reject the three-map bound only if even the best three permitted intervals miss more than eight measured early positives. Derive level and conservative power including optimization over all three intervals. The independent comparator for **analog** readings is a fresh uniform rank. The binary comparator can also use independent projective labels. Prepare a separate binary variant using windows bounded at 0°, 27°, 63°, 72°, 108°, 117°, 153°, 180°. Do not combine discovery probabilities.

Test exact coverage dynamic programming by exhaustive interval subsets on small examples. Simulate fresh, fixed three, an additional fourth motion and an independent variable angle as controls. Seed 8708, 100 full blocks per scenario. Use exact integer comparisons and $10^{-9}$ integration tolerance. Hold back damaged records and clustered inputs. Compare the support-derived bound with the predeclared precision.

## Search log

~~~text
site:arxiv.org circular arcs interval covering diameter one dimension greedy packing Gallai theorem separated point count minimum k center uncertainty intervals
site:arxiv.org "intervals" "Gallai" packing transversal intervals theorem hitting points covering circle packing 2025
site:arxiv.org support coverage gaps ordered spacings largest spacing test uniform distribution intervals empty persistent holes statistics testing uniformity scan statistic
site:arxiv.org uniformity alternative support intervals minimum number components iid samples missing gap test max spacing angular spherical projection
site:arxiv.org "simulation" random rotations finite support spherical caps power binary thresholds "memory" temporal correlations shared randomness limited classical simulation
site:arxiv.org "dimension witness" "classical" shared randomness temporal correlations communication bounded support finite outcomes nonlinearity unknown hidden variable
site:arxiv.org "random rotations" retained sphere "independent" finite menu projected sphere conditional angular intervals concentration Lipschitz
site:arxiv.org "coverage" probability all categories nonempty lower bound occupancy multinomial simultaneous tests support size biased observations
site:arxiv.org "minimum" number mixture components separated support estimation cover data bounded diameter k center cluster interval
"unit interval graph" clique cover packing theorem interval greedy equal length intervals minimum number cover points known algorithm
site:arxiv.org "sample compression" "consistent" binomial bound error k training set union bound Floyd Warmuth compression generalization agnostic outliers
site:arxiv.org "one-dimensional" "maximum coverage" k intervals fixed length weighted points dynamic programming partial covering line
site:arxiv.org "maximum coverage" "intervals" picking k intervals maximum number of points line algorithm dynamic programming 2025
"cover" "k intervals" points "fixed length" maximize number of points covered algorithm partial cover line dynamic programming
site:arxiv.org "partial" k-center "outliers" one dimensional intervals line dynamic programming fixed length points
"one-dimensional" "k-center" "with outliers" algorithms partial k center line exact arxiv
"sample compression" Littlestone Warmuth "bound" generalization theorem sample holdout union bound k examples probability binomial 2005 2016 arxiv
"Maximum coverage" points "k intervals" arbitrary points uniform length offline arxiv maximum points covered by k unit intervals line k-center outliers
site:arxiv.org "k-Center with Outliers" "line" fixed k center interval discrete one dimensional dynamic programming 1D
site:arxiv.org "sample compression" scenario approach violations support samples binomial tail generalization bounded discarded constraints exact
~~~
