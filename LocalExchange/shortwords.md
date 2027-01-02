# 68C · Ten launches and a penalty for missed payments

[Index](README.md) · [Prior work and test design](shortwords-protocol.md) · [Program](shortwords.py) · [Data](shortwords-data.csv) · [Checks](shortwords-check.csv) · [Grid](shortwords-grid.csv) · [Trials](shortwords-trials.csv) · [Risk](shortwords-risk.csv) · [Replay](README.md#replay)

**Ten launches are enough for a mathematical distinction, even with some missed payments. The test is too fragile for the proposed apparatus.** Watch for six consecutive payments to one lamp and then read four more letters. Every missed or uncertain block costs points. Even with 99.99% reliable launches the conservative score for photons is negative.

![Separation first appears at four final letters. The predicted advantage disappears at about sixteen bad gates per million.](shortwords.png)

## What to score

Keep the original pair of modes and their normalized sum and difference, fair independent settings, the source isolated from the whole block and at most .50 usable energy in total before the ten launches. Each valid gate has one identified local withdrawal of at least .9999 and input at most 1.0001. No additional income or exchange. Every mode sees the same mixer. Arbitrary correlations within the precommitted field sequence and with the initial stores are allowed. Controls must verify those conditions, the energy and heat bounds, every input and any saturation. Mark a block defective for any miss, ambiguous or multiple payment or failed audit. Keep it.

1. Charge a defective block $-P$, with $P=16(735/1377)$.
2. Otherwise score zero unless the first six payments are identical, either lamp.
3. In that case read the last four. If they begin with B interchange both letter names in these four. Divide the entry below by 1377.

| Word | AAAA | AAAB | AABA | AABB | ABAA | ABAB | ABBA | ABBB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Points before division | 735 | 611 | −1377 | 707 | 459 | −1377 | 51 | 663 |

The expected score is at most zero for the wave model. Independent perfect photons in $I/2$ give any first-six run with probability $1/32$ and each normalized final word with probability $1/8$. The mean is $\delta=59/(1377\cdot32)=.00133896$.

## How the four-letter rule was found

Start with [68B's two locations](halfstore.md) and allow either initial location, including a known one. Each gate always splits, or splits on one setting and fully focuses at a specified lamp on the other. On a split pay the loaded lamp and flip the location. On a focus pay that lamp and keep the location. For a prearranged sequence of these instructions, sum the probabilities of the payment words. Find a score in $[-1,1]$ with nonpositive expectation in every such row and maximum expectation under fair independent letters. Symmetry allows a common score for a word and its complement.

[Lengths one through three failed](shortwords-data.csv). For three, take the integer word counts below in binary order from AAA to BBB. Each row counts eight setting words. Mix with weights $2,1,1,1$ divided by five and then apply a fair common interchange of A and B. The resulting distribution is uniform. The shorter prefixes are uniform too.

~~~text
4 2 2 0 0 0 0 0
1 1 2 0 3 1 0 0
0 0 0 0 6 2 0 0
0 0 0 0 1 1 5 1
~~~

The [program](shortwords.py) constructs these as rows 0, 1, 5, 9 with zero-based indexing. The four-letter certificate is independently verified by [integer sums for all 625 physical programs and both starting locations](shortwords-check.csv). Each entry is a sum over 16 equally likely settings and the maximum is zero. The same table results under a common complex rotation. No assertion of numerical optimality is required. Longer suffixes separate too. Four is minimal for this particular suffix problem.

## Why continuous fields and small errors are covered

**Relax the energy audit.** Let $h=.9999$, $A=1.0001$. Divide the two initial stores by $h$ and add $10(A-h)/h$ to **each**. The new total is at most
$$
 [ .50+20(A-h)]/h < .51 .
$$
Pad it to .51. Credit the two lamps with fractions $q_s,1-q_s$ of a full unit on each launch and subtract exactly one per reported payment. A valid word must keep these virtual balances nonnegative at every prefix. The initial additions cover all possible shortfalls relative to this bookkeeping. Dumped energy only makes payment harder. A's balance $x$ is therefore uniquely determined modulo one in $[0,.51]$ along every valid word. No regularity of the real readout is assumed.

**Force a wide pair of balances or a defect.** Fix a program which admits at least one valid six-letter run. Only one lamp can be the repeated lamp for that program. Otherwise the difference in A receipts across two setting strings would have to be at least $6-2(.51)=4.98$, exceeding $6/\sqrt2$. At most half of the setting prefixes can produce the run. In a complementary pair of setting strings the two receipts at that lamp sum to at most $12\alpha$ with $\alpha=(1+1/\sqrt2)/2$, less than $2(6-.51)$.

Use $d_j=\min(|q_0-q_1|,1-|q_0-q_1|)$ on launch $j$. The [arrival bound](halfstore.md) gives
$$
 \sum_{j=1}^6 d_j\ge 2(6-.51-6\alpha)>.737.
$$
The largest four sum to more than .49. Fix the other two settings and vary these four. If all 16 histories can be served, their possible balances must reach a pair separated by at least .49 by the end of the six. Indeed, until width .49, each fixed setting translates the previous set without wrapping its signed differences, since the available interval has width .51. At a varied setting the two translated minima differ by at least $d_j$. Once a pair has distance in $[.49,.51]$, applying the same subsequent setting preserves that interval of distances modulo one. This argument also works for any fixed continuation shared by the 16 histories.

**What a wide pair permits.** For such a pair one balance lies in $[0,.02]$, the other in $[.49,.51]$. A fraction that allows both to continue must be within .02 of zero or one, or within .03 of one half. This follows by subtracting the initial and final endpoints of the pair, allowing an integer payment. [Grid check](shortwords-grid.csv). If either setting on any final gate violates these neighborhoods, fix the other prefix bits and any suffix including that offending setting. At least one of the 16 histories must fail. Thus the unconditional defect probability is at least $1/32$. With at most half of words capable of earning the maximum $735/1377$, the chosen penalty suffices.

**Otherwise each final gate has a near-split option.** Both settings near an extreme would violate the optical disk $(2q_0-1)^2+(2q_1-1)^2\le1$. For each successful six-letter prefix consider its virtual balance. If it is outside $[0,.04]\cup[.47,.51]$, the next near-split setting fails, costing at least half of its continuations. Otherwise start the binary rule at the nearer endpoint, 0 or .5, and round the fractions to 0, .5 or 1. After up to four steps the total balance discrepancy on matching payments is at most $.04+4(.03)=.16$. A different integer payment would put the actual virtual balance outside $[0,.51]$. Thus every valid continuation must follow the binary rule. A failed continuation scores at most −1 and can only decrease its mean. The four-letter certificate applies without any assumed fairness of the initial location. Averaging over programs finishes the proof.

## Experimental cost and failures

A cruder argument would charge $512(735/1377)$ for one potentially bad word among 1,024. The four varied settings reduce this by a factor of 32. For photon gates independently good with probability $p$, independent fair labels on clean blocks and the worst score on all other blocks, the lower mean is
$$
 (\delta+P)p^{10}-P .
$$
It is positive only above **.9999843232**. A .95 or .9999 guarantee fails. Misses, dark or multiple events, saturation, dead time, source occupation and false heat all matter at this precision. A no-click flag alone cannot validate local heat.

[Conditional rule](shortwords-risk.csv) at $p=.9999999$ for 280,438 blocks. Use $\lambda=.445/P$ and reject if the product of $1+\lambda Y$ over block scores $Y$ reaches 1,000 at the specified end. The factors are positive, with conditional mean at most one under the null. Markov gives false probability at most .001. Under the independent target, Markov on the reciprocal bounds the miss by $1000(\mathbb E[1/(1+\lambda Y)])^{280438}<.05$ using the worst score on imperfect blocks. The [table](shortwords-risk.csv) includes the other designs for comparison only. This test presumes new settings independent of the hidden program conditional on the past.

[Simulations](shortwords-trials.csv), 250,000 blocks per control, seed 68003, give photon mean .001138 ± .000221. Previous-setting feedback and a current-setting leak both allow the target sequence. Fixed aims give −.00697. Deliberately withholding the last payment on selected negative words reduces the mean to −.263. The model cannot improve its score by hiding those records.

**Decision.** We obtained a finite tolerance and a shorter comparison. The cost and loss requirements make it a poor experimental candidate. Next ask whether the 45-degree geometry itself creates the difficulty. Other overlaps keep the independent photon predictions fixed.
