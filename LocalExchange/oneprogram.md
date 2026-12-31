# 68G · One preparation for all the settings

[Index](README.md) · [Prior work and test design](oneprogram-protocol.md) · [Program](oneprogram.py) · [Data](oneprogram-data.csv) · [Dual bounds](oneprogram-dual.csv) · [Grid](oneprogram-grid.csv) · [Trials](oneprogram-trials.csv) · [Risk](oneprogram-risk.csv) · [Replay](README.md#replay)

**Imagine trying to aim a sequence of pulses before you know which analyzer will be used.** Suppose there are four possible lists of analyzer choices. You can satisfy any pair if told in advance which two to prepare for. Does one preparation work for all four? Here the answer is no.

That distinction improves the [previous test](wholeword.md) from 7,620 to **4,545 launches** at the same calibration, clean probability and error targets. The reduction is about 40%. It falls short of the registered factor of two.

![Sharp number of choices for each run and the energy required by two obstructing families of settings](oneprogram.png)

## What a laboratory would count

Keep the [15-gate apparatus of 68F](wholeword.md#what-to-measure). Every initial reserve and prearranged waveform program is independent of all 15 fair analyzer choices. The source may correlate different launches. The two A directions have squared overlap $c\in[.7999,.8001]$ on every launch, with fixed physical connections, matched modes and the same controls on every admitted component. At most .20 units initially at the two lamps together. Input at most 1.0001 and exactly one reported irreversible local withdrawal of at least .9999 per good gate. No extra supply, exchange or reuse.

Score zero on any defective block, including uncertain readings, missed or multiple payments and failed audits. Keep all blocks. For a complete record split the payments into maximal runs at one lamp, of lengths $r_1,\ldots,r_k$. Use
$$
 M(r)=\min(2^r,\max(8,r+1)),\qquad W=\prod_i\frac{2^{r_i}}{M(r_i)} .
$$
A run of length three still earns no bonus. AAAA BBB AA BBBBBB now earns $2\cdot1\cdot1\cdot8=16$. A run of ten has at most 11 compatible setting strings, compared with the earlier upper bound 20.

**Primary test.** Multiply $(15+W)/16$ over **303** blocks. Reject this class of isolated sources if the final product reaches 1,000. The false probability is bounded by .001 under the stated constraints and fresh choices conditional on earlier blocks. For independent $I/2$ photons and independent .95 probability of a clean fair payment on each gate, the miss bound is .04777. This supersedes the earlier score on this apparatus. Do not test both on the same data without adjusting the risks.

## A concrete failure of pairwise geometry

Consider these analyzer choices on five gates, with one lamp to be paid five times.
~~~text
11000
10100
00010
00001
~~~
Any two strings differ at most three times. At overlap .80, aim directly at the shared direction on agreements and along the bisector on disagreements. The reserve required is at most $3(1-\sqrt{.8})/2=.15836$ to five decimal places. Each pair can be served.

Now give each of the four strings equal probability. The chances of a 1 at the five positions are $1/2,1/4,1/4,1/4,1/4$. For one position with chance $t$, the least possible average shortfall from unit receipt is the complement of the largest eigenvalue of $(1-t)P_0+tP_1$. Its trace is one and its determinant on the two-mode plane is $(1-c)t(1-t)$. Thus a common preparation must spend at least
$$
 g(t)=\frac{1-\sqrt{1-4(.1999)t(1-t)}}{2}
$$
in expectation there, using the most favorable allowed overlap. This holds for every coherence matrix. Adding gives $g(1/2)+4g(1/4)>.20876$ in average shortfall. The allowance even after padding is only
$$
 [.20+30(.0002)]/.9999 < b=.2062 .
$$
No single preparation can satisfy all four. This use of an auxiliary probability distribution is a certificate. The experiment itself uses independent fair settings.

For fixed calibrated projectors and a finite family of strings, this idea also gives an exact variational expression for the smallest worst total shortfall. Minimize the maximum over strings of the sum of shortfalls, allowing one trace-one positive coherence matrix per position. The maximum equals a maximum over probability distributions on the family. The objective is bilinear on compact convex sets, so [Sion's theorem](oneprogram-protocol.md) interchanges the optimizations. Minimize separately at each position by the top eigenvector prescription above, using that position's actual $1-c$. Then maximize the summed expression over distributions on strings. This statement concerns an isolated run's total required supply and allows mixed inputs. Real freedom to realize a particular mix would have to be checked.

## The exact count for an isolated run

At each position orient the labels so that 0 gives at least as much light to the required lamp as 1. Identify a string with the set of positions where it uses 1. Enlarge the possible family to **every** string whose total deficit is at most $b$. Removing elements cannot increase its cost. Every subset of an affordable set is therefore affordable. The family has Hamming diameter at most three by [68F](wholeword.md#why-the-isolated-wave-has-mean-score-at-most-one).

Call a coordinate active if its singleton is affordable, and let $a$ be the number active. The empty family causes no difficulty.

* With at most four active positions there are at most eight strings. With exactly four at most one member of each complementary pair fits. With fewer than four the count is immediate.
* With at least five active positions a triple is impossible. Its distance to any outside singleton is four. Two distinct pairs would have to intersect. With two intersecting pairs and two other singletons we obtain exactly the four-string counterexample above. Hence with five active positions there are at most $1+5+1=7$ strings.
* With at least six active positions even one pair is impossible. Give it mass $1/3$ and give four outside singletons mass $1/6$ each. The average cost is at least $2g(1/3)+4g(1/6)>.20750$. Thus only the empty set and at most $r$ singletons remain.

This proves the stated bound. [Directed square roots](oneprogram-dual.csv) certify the strict margins. A separate [grid of distributions](oneprogram-grid.csv) checks the four-string example.

**Attainment for lengths one through fifteen.** On up to three positions use the bisector. On the remaining positions aim exactly for setting zero. All choices on those first positions work with .20 in the receiving lamp. This attains $M(r)$ up to length seven. For longer runs prepare the top eigenvector of $(r-1)P_0+P_1$ on each launch. For constant overlap, every singleton has the same cost $r g_c(1/r)$ where $g_c$ uses $1-c$ in place of .1999. It is below .20 because $(1-c)(1-1/r)<.20-.04/r$ for the full stated range. The all-zero string costs less. If overlaps vary, use a pair at the least favorable angle for the construction in local coordinates and keep the same offset toward direction one, so moving that direction closer can only reduce its deficit. Indeed the top axis lies between direction zero and the bisector of the least favorable pair, inside even the smallest allowed opening. Each example pays from the starting reserve as the cumulative shortfall is nondecreasing. The other lamp can retain the remaining energy.

[Direct propagation](oneprogram-data.csv) over every setting string at three overlaps verifies the counts with both the original .20 and relaxed .2062 budgets. These are sharp **individual run** counts. Combining such preparations can require incompatible initial balances. For instance at .80 aim eight times at A's setting-zero direction, then three times along B's bisector and four times along B's setting-zero direction. The first run can use any of nine strings when starting fully loaded. But to supply B next, exactly one of the first eight choices has to differ from zero. Only eight of the nine leave enough for B. This particular joint construction attains $8/9$ of the product bound. This does not exclude a better one.

## Statistics and decision

The same lamp is forced on every successful realization at each position of a fixed program by the projector difference bound in 68F. Projecting all successful setting strings onto the disjoint runs bounds their number by $\prod_i M(r_i)$, so $\mathbb E W\le1$. The independent photon prediction uses $I/2$ unchanged by either unitary. At .95 clean probability the conditional good letters are independent and fair. On other blocks the lower model uses zero credit. Enumerating all 32,768 records and independently combining ordered lengths gives mean 3.391191 and mean reciprocal of the test factor .96769734348. [Exact rational verification](oneprogram.py) checks $20000(\mathbb E[16/(15+W)])^{303}<1$. Markov on the product and on its reciprocal yields the reported risks. The [other tilt search](oneprogram-risk.csv) picked the same factor.

[200,000 simulated blocks per case](oneprogram-trials.csv), seed 68007, gave mean 3.4895 ± .0506 for the imperfect photon comparison. Earlier-setting feedback gave 7.3453 ± .0677 against the ideal-law value 7.3198. The paired runs gave .9512 ± .0465 against $8/9$. The tails matter. Exact counts carry the risk calculation.

**Decision.** Joint geometry removes an assumption that a single program can attain every pairwise optimum. It makes the calculation more predictive for a restricted class of sources. It supplies neither the photon law nor the payment unit. The test requires independent calibration of the reserve, losses, single-photon fraction, timing and recovery, other heat, optical overlap and absence of feedback. A powered detector need not satisfy the payment hypothesis. The remaining mathematical issue is whether one can share the same reserve across neighboring runs while saturating all their individual bounds.
