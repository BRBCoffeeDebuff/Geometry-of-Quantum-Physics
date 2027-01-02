# 68H · Two runs share one reserve

[Index](README.md) · [Prior work and test design](carryover-protocol.md) · [Program](carryover.py) · [Data](carryover-data.csv) · [Bounds](carryover-bounds.csv) · [Trials](carryover-trials.csv) · [Risk](carryover-risk.csv) · [Replay](README.md#replay)

**One lamp's shortfall is the other lamp's income.** If the first lamp gets nearly everything it needs from the incoming wave, very little reaches the second. This makes the order of two otherwise identical demands matter.

A fixed program can pay A eight times then B seven times on at most **66** of the 32,768 possible setting lists. For seven then eight the answer is **72**. Both are attainable. Choosing the order in advance is essential. A program optimized for one record need not work for any other.

![Shared savings change the possible records, with little change in statistical power](carryover.png)

## Conditions and proof

Keep the [68G apparatus and readout](oneprogram.md#what-a-laboratory-would-count). No feedback within the 15 launches. All modes see the calibrated analyzer with squared overlap $c\in[.7999,.8001]$ and physical lamp assignments fixed. Independent fair settings. Total starting reserves at most .20. Each input at most 1.0001, each good withdrawal at least .9999. No other supply, exchange or recycling. Include defective blocks and give them zero score.

Condition on the entire preparation including initial stores. Use the [padded unit accounting](shortwords.md) of 68G. It only enlarges feasibility. Normalize each incident pair of fractions to sum to one, allow one unit per withdrawal and pad both initial balances for all 15 launches. Even charging both lamps the maximum excess on every gate gives a starting sum at most $(.20+30(.0002))/.9999<b=.2062$. Add unused allowance to one lamp. The virtual sum stays at $b$ after each successful payment. Loss only reduces the real funds. Each valid setting history has the **same letter at a given gate**. Indeed an A payment needs A's fraction at least $1-b$, a B payment needs it at most $b$. The two potential A fractions differ by at most the norm of the projector difference $\sqrt{1-c}<1-2b$.

Let the virtual A store start at $x$. Write $D$ for the sum of A's shortfalls from one in its first eight launches. Necessarily $D\le x$. Exactly $D$ flows to B in this accounting. B's seven subsequent shortfalls must sum to at most $b-x+D$.

From the [single run lemma](oneprogram.md#the-exact-count-for-an-isolated-run), length $r\le15$ permits at most $M(r)=\min(2^r,\max(8,r+1))$ setting strings. Thus at most eight B strings for any A prefix. If there are at most eight A strings the joint count is at most 64. Otherwise all nine A strings must occur in the affordable family. By that lemma they are the cheapest string and each of its eight one-bit changes, after orienting 0 to minimize each shortfall. Write $D_0$ for the cheapest cost, $u=x-D_0$ and $d_j$ for each one-bit increase. Then $0\le d_j\le u$.

Give the more costly setting weight $t=1/4$ on each launch. Its mean shortfall together with the other setting is bounded below by
$$
g(t)=\tfrac12(1-\sqrt{1-4(.1999)t(1-t)})
$$
from the largest eigenvalue of the weighted sum of the two rank-one analyzer projections. This auxiliary average does not require the sampled strings to be affordable. Thus
$$
8g(1/4)\le D_0+\tfrac14\sum_j d_j\le x+u.
$$
The cheapest prefix leaves B at most $b-u\le 2b-8g(1/4)<.10039$. Two different B strings spend at least $1-\sqrt{.8001}>.10551$ **between them per differing position**, by the same projector bound with equal weights. Two changes already cost more than twice .10039. A binary family with pairwise distance at most one has at most two members, since two distinct neighbors of one word differ twice. The joint bound is therefore $2+8\cdot8=66$. In reverse order the separate bounds give $8\cdot9=72$.

## Witnesses with actual .20 and exact unit withdrawals

Put the entire .20 in A. For the intended lamp choose a basis with analyzer directions $(1,0)$ and $(\sqrt c,\sqrt{1-c})$ by choosing phases. Send $p(v)=(\sqrt{1-v^2},v)$. The shortfalls are $v^2$ and $(\sqrt{1-c}\sqrt{1-v^2}-\sqrt c\,v)^2$. A bisector costs $(1-\sqrt c)/2$ on either setting.

* **Eight first.** Send eight $p(.104)$ toward A. Zero changes cost .086528 and one costs between .19937 and .19954. For B send a bisector, three $p(.103)$ and three $p(0)$. Keep the last three settings zero. The two cheapest B words cost below .08465. Six more with one change among the three adjustable pulses cost below .19852 and fit after every one-change A prefix.
* **Seven first.** Send three bisectors and four $p(.100)$ toward A. Keep the latter four settings zero. The eight choices cost between .19827 and .19845. Eight subsequent $p(.050)$ toward B allow zero or one change at cost below .17915. This gives 72.

Each run depletes its paying store monotonically. The other cannot also pay when the total before withdrawal is only 1.20. [Rational bounds](carryover-bounds.csv) use outward integer square roots before rounding for display. The inequalities cover independently varying overlaps in the calibration interval with known axes. No future setting is used.

## Check and decision

The [program](carryover.py) propagates two complex amplitudes and debits each lamp gate by gate. It also checks cumulative deficits, all setting lists, both extreme calibrations, alternating extremes, and a common random unitary basis change. Refilling B to .20 at the switch gives 72 in both orders and violates isolation. No initial funds give zero for these preparations. With seed 68008, 400,000 random blocks per order gave 798 and 849 successes, within five standard errors of $66/32768$ and $72/32768$. The exhaustive counts have no sampling error. Numerical identity tolerance $10^{-9}$.

A clean independent unpolarized photon gives either letter with probability one half and any particular complete word with probability $2^{-15}$. The wave bounds maximize over programs for one word. The [68G test](oneprogram.md) instead uses every record. For a complete word score $W=32768/\prod_i M(r_i)$, where $r_i$ are its run lengths. One can replace 72 by 66 for lengths (8,7) only. The fixed-letter argument gives conditional mean at most one under the isolated wave model. Multiply $(15+W)/16$ across 303 blocks and reject at 1,000 for false rejection at most .001 by Markov's inequality. At independent .95 clean probability per gate, the reciprocal-product bound on missing rejection is $1000\{\mathbb E[16/(15+W)]\}^{303}$. Enumerating all words changes that bound from .04776209 to .04776093. Both designs use **4,545 launches**.

**Keep the simpler 68G test.** This ordering effect is a conditional counting result. It saves no exposures, and presupposes a calibrated withdrawal. It explains neither its size nor how a detector commits to it.
