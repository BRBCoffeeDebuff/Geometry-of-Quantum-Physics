# 68F · Can each complete run pay for a stronger test?

31 December 2026 UTC · [Source b51e533d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b51e533da52fe6c41bfef13a3ec34c5e6185fae4) · [Plan](../RESEARCH_PLAN.md)

## Question and sources

Combine [68E's](runpacking.md) fixed lamp for each served gate with [68D's](tiltedports.md) setting-string diameter. Instead of cutting groups at four, keep each maximal run of length $r$. Try a weight $2^r/\min(2^r,2r)$ for each, multiplied across the word and set to zero on a failed block. Compare identical supplied photon probabilities. Can this lower the sample cost, relax the energy tolerance and admit a larger reserve simultaneously? Does any stronger discrimination against quantum mechanics follow?

* [Kleitman, Thm. 1.7 in the review](tiltedports-protocol.md) supplies the size of the family of diameter three. The nearby applications of disjoint packing and nonnegative product tests are [recorded with 68E](runpacking-protocol.md). Use these as established results.
* [Madden, Theorem 1.1](https://arxiv.org/pdf/1707.04351#page=1), preprint, uses a generating function to count maximal runs of specified lengths. [Kovačević and Vukobratović, Eq. (46)](https://arxiv.org/pdf/2105.04617#page=5), [IEEE TIT](https://doi.org/10.1109/TIT.2021.3134871), count binary strings by integer compositions. Treat the weighted recurrence as an application. This search also included length transforms, general packing, and products of evidence. Limited to accessible sources. No priority claim for the methods.

## Comparison fixed before calculation

Increase the allowed initial stores to .20 **total**, squared overlap .8000 within .0001 and energy tolerances to .0001 per supply and withdrawal. Keep the two physical labels fixed and force each pulse to be precommitted independently of the entire setting sequence. Pulse-to-pulse dependence is permitted. Retain the earlier-setting feedback comparison at exact .80. Use independent clean photon payments at $p=.95$, and .90, .97, .99 for sensitivity. For both 68E's four-group score and this score, check eligibility for lengths 4 through 27 under the same calibration. Use factors $1+\lambda(W-1)$, minimize launches by the same inverse moment criterion at .001 false and .05 miss, powers of two from $2^{-1}$ to $2^{-24}$ and fractions $j/64$ for $1\le j\le63$. Confirm the selected result with rational bounds. Include the earlier 45-gate design as an external reference. Try total reserve .25 and a coarser energy audit. A failed sufficient condition is not a disproof.

Check weighted word counts by composition, enumeration and independent direct simulation. Compare all settings at short lengths against actual focused programs and complex rotations. Keep an adversarial equality example and a deliberate feedback leak. Estimate the limiting efficiency for the ideal version separately from the finite calibration. Use seed 68006, at least 100,000 independent trajectories, five standard errors for named event probabilities and $10^{-9}$ for exact checks. Distinguish a variable dominated by rare long runs from a precise sample average.

## Search log

~~~text
site:arxiv.org weighted run lengths generating function binary words maximal runs renewal rewards compositions random sequence mean product per run asymptotic
site:arxiv.org moments multiplicative functions of run lengths random binary sequence run length transform generating functions
site:arxiv.org nonidentical binary strings weighted events interval systems product probabilities disjoint run segments coding Kleitman diameter projections hidden signals
site:arxiv.org cq entropy weighted betting evidence Kelly optimal growth upper expectation bounded independent conditional null likelihood product tests e-values
site:arxiv.org tight Euclidean balls in boolean cube maximum points vertices Hamming radius enclosing sphere anticode maximal family diameter binary subsets
site:arxiv.org binary word runlength geometric channel sphere packing maximum nonadaptive biased measurement preparation memory detector loss
~~~
