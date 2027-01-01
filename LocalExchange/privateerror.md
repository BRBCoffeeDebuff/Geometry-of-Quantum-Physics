# 78X · The two private travel times

[Index](README.md) · [Prior work and test design](privateerror-protocol.md) · [Program](privateerror.py) · [Data](privateerror-data.csv) · [Regression](privateerror-regression.csv) · [Samples](privateerror-samples.csv) · [Comparator](privateerror-trials.csv) · [Replay](README.md#replay)

**Which path carries a timing error matters.** Suppose we can move just one arrival by one tick on a ruler 25 ticks long. On one path this changes nothing. On another it cuts the best error count from 9.71 to 9.51 per hundred launches. The ruler measures travel time. The effect comes from which other reports the reader can arrange to be missing or doubled when that path answers.

![Error count as a function of the discrepancy at one of A's two paths. The difference is largest for small errors.](privateerror.png)

A reader cannot tell what the other exits saw on a given launch. It can arrange in advance that **all the mistakes occur at one mixer setting**. Then a private signal at just that setting can correct a mistake. Sometimes it spoils an already correct answer. This tradeoff gives a short formula for the whole comparison.

## Use ten differences

Keep [78R's two independent uniform total delays](twotimes.md), width $W>0$, seven equally likely settings, four isolated readers and fixed state before randomization. Each repeated path gives the same complete waveform up to translation. Receivers may use prearranged tapes and ideal clocks. Score every launch with $L=\max(|n-1|,\mathbf1_{\rm guard})$, where $n$ counts supported flags. The result concerns the infimum over the [unrestricted classical waveform family](clockgraph.md#exact-reduction), including distinguishable pulses for the upper construction. Any extra restriction on the reader can increase the minimum.

1. Use the eight signed differences at B, C and D in [78W's 34 sums](travelsum-sums.csv). Keep **three** ranges $B_0,B_{13},B_{28}$, one for each group. Write $c_j=(1-B_j/W)_+$ for $j=0,13,28$. Each is a sum of costs over **seven** settings. The subscript specifies which private name at A normally answers, with 0 denoting neither.
2. At A take $r_i=\min(1,|\Delta_i|/W)$ for the two differences on paths $i=13,28$, and $r=\max(r_{13},r_{28})$. All durations use the same units. Only these ratios, the $c_j$ and the score are dimensionless.
3. Define $f(c,p)=\min\{c,c+p(1-2c)\}$. Then

$$
 \boxed{7\inf\mathbb E L=
 \min\{1-r,\ f(c_0,r),\ f(c_{13},r_{13}),\ f(c_{28},r_{28})\}.}
$$

This includes arbitrary real differences. For perfectly repeated private names the answer reduces to [78W](travelsum.md). If either private interval is completely distinguishable, the score can be zero. At $r\ge1/2$ the minimum simplifies to $\min(1-r,c_0,c_{13},c_{28})$, since then $c+p(1-2c)\ge1-r$ whenever $c\ge1/2$ and $p\le r$. Zero cost alone says nothing about the distribution of the name that fires.

**Example.** Use $W=25$ and public delays $(2,2,-3,-2,3,0,-2,-2)$ in path order 15, 17, 24, 25, 34, 37, 48, 78. Then $(c_0,c_{13},c_{28})=(18,19,17)/25$. A one-unit difference on 13 alone leaves the optimum at $17/25$. On 28 alone the optimum becomes $17/25+(1/25)(1-34/25)=416/625$. Divide by seven for the plotted rates. Combining the largest mismatch with the smallest $c$ would give the second answer both times.

## Why a more complicated reader cannot do better

Suppress guards, condition on the prior state and hold the public responses fixed. For each private name the two firing probabilities lie in the unit square cut by $|p-p'|\le r_i$. The overlap construction in [78S](clockgraph.md#exact-reduction) realizes this entire strip. Independence makes the cost affine in each pair. At a corner a name has a constant baseline bit at both settings and can reverse it at **one** of them with probability $r_i$. The other option is no reversal. This description still works for $r_i=0,1$. Since each setting sees at most one private name, correlations between private decisions are immaterial.

Let $C$ be the sum of baseline costs for these public responses. At the selected appearance of name $i$, let $a_i$ be the probability over public time that reversing the baseline bit would help. Set $a_i=0$ if no reversal is used. For a normally silent bit a reversal helps precisely on a blank. For a normally active bit it helps when at least one public mark is present. Each reversal saves one there and costs one otherwise. Each useful event already incurs at least one baseline error, at distinct settings. Thus
$$
 C\ge a_{13}+a_{28},\qquad
 \text{cost after reversals}\ \ge C-\sum_i r_i(2a_i-1)_+ .
$$

**An elementary bound.** Suppose $C\ge c$ with $0\le c\le1$, $C\ge\sum a_i$ and $r_i\le p$. The right side is at least $\min(f(c,p),1-p)$. For $C\ge1$ use $(2a_i-1)_+\le a_i$. For $C\le1$ at most one $a_i$ exceeds a half. The result is bounded below by $C-p(2C-1)_+$. This concave function has a minimum at an endpoint of $[c,1]$.

* **Neither private name normally answers.** Apply the bound with $c=c_0$, $p=r$.
* **Both normally answer.** The baseline costs at least each of $c_{13},c_{28}$. Indeed with all four settings in $Q=1238$ occupied one can discard public pairs into them without increasing cost. Only free boundary answers remain at $P=457$. To silence 28, use 25 and 48 throughout, retaining free answers at 7. To silence 13 instead, use 15 and 37, retaining free answers at 4. In each case cost cannot increase. Use the $c_i$ for the name with the **larger** $r_i$ and apply the bound with $p=r$.
* **Only 13 normally answers.** Here an extra fact is needed. In addition to $C\ge a_{13}+a_{28}$ we have $C\ge c_{13}+a_{28}$. The proof follows below. Reversing 28 can save at most $a_{28}$. Apply the elementary bound to $C-a_{28}$, using $c=c_{13}$ and just $a_{13}$ with $p=r_{13}$. Since $1-r_{13}\ge1-r$, the claimed minimum follows. Interchange the names for the remaining case.

**Why blanks on the silent pair cost extra.** First take public shifts in integer steps with $W$ an integer number of steps. Use the [time diagram](countends.md#proof-of-the-width-law) at a fixed fractional part of the clock. With 13 on, settings 1 and 3 are occupied. For a set $S$ of required points in $P$, every public mark on $S$ must appear also at a neighbor, since no time partner is missing. Among neighbors in 2 and 8 at most $|\Gamma(S)|$ such marks can be accepted without counting excess. Here $\Gamma$ includes just those two surviving types. Marks reaching 1 or 3 are all excess. Thus **blanks on $S$ plus excess on $Q$** cost at least $|S|-|\Gamma(S)|$, even if several marks occur at the same point. Taking the largest such deficiency, averaging and dividing by the number of steps gives $c_{13}$ by [78T](countends.md) and [78W](travelsum.md). Blanks on 2 or 8 are still entirely uncounted. They include every event where a reversal of 28 helps. Dropping the cost of excess reports on 2 or 8 in this argument would be invalid.

## Schedules reaching each candidate

Work first in the same finite diagram. Each required point has all its original neighbors inside the time range. Any other point can be filled singly if still uncovered. The four types of $Q$ have public neighbors $1\mapsto57, 2\mapsto45, 3\mapsto47, 8\mapsto47$. Any three can be matched to all three types of $P$. A matching of types covers their required points by translating along the assigned edges. Use the matching combination proved in [78T](countends.md#proof-of-the-width-law), which preserves the desired covered vertices on opposite sides.

* Constant private bits give the three $c$ values. For $1-r$, choose a setting of the private pair with larger mismatch. Fire on a fixed perfect matching of the other six settings. Accept at A only in the protruding part of the chosen setting's private interval. It fires there with probability $r$ and nowhere else.
* For $c_0+r(1-2c_0)$ first concentrate all blanks on that same setting. Match the required points of the other three $Q$ types to $P$, then augment to maximum coverage of required $Q$ points. Augmenting paths preserve every previously covered point. Combine with a matching covering all required $P$ points. Fill uncovered optional points singly. The remaining blanks all occur at the chosen setting with probability $c_0$. An independent private answer with probability $r$ there changes the total to $(1-r)c_0+r(1-c_0)$.
* For $c_{13}+r_{13}(1-2c_{13})$, concentrate **doubles** on setting 1. Match as many required $P$ points as possible to 2 and 8 only. Restore 1 as an extra possible partner, leaving 3 out. All required $P$ can now be covered by the three-type matching. Augment until all are covered. Each added match increases the number of partners in 1 by one, since the old maximum using 2 and 8 cannot be exceeded and augmentation preserves their covered vertices. Combine with a matching covering the required points of 2 and 8 that uses no point of 1. The combination uses no more partners in 1 and cannot use fewer by the original deficiency. Fill optional points singly where needed, leaving private marks in place. Only 1 has doubles, of probability $c_{13}$. Turn its private bit off in its protruding interval. The two independent events give the desired cost. The same construction with 28 on works with setting 2 in place of 1.

The reader for each construction can use a distinguishable input pulse with a readable timestamp as in [78S](clockgraph.md). The proof specifies an optimal count strategy in this enlarged family. It does not propose this response law for a photodiode.

## Real differences and verification

For fixed $W$ take $h=W/m$ with integers $m$ tending to infinity such that the nearest mesh multiples $y_e$ of the public shifts $x_e$ satisfy $\sum|x_e-y_e|/h\to0$. [78U's box argument](uncutclock.md#passing-to-real-travel-times) supplies the sequence. Keep the private probabilities exact. The upper constructions are constant on public cells, so the change in total cost is bounded by this sum. For the lower bound the extra blank inequality above also transfers. Average the public decisions of any reader over cells of length $h$. Pair the cell means according to $y$. Along each edge the error in the mean at its shifted end is at most $|x_e-y_e|/h$. Sum the same mark count over $S$ and its neighbors, with that total error allowance after normalization. Expected blanks bound the shortfall from one and expected excess bounds the surplus. The actual blanks at $Q$ were never used. Thus $C\ge c_{13}(y)+a_{28}-\sum|x_e-y_e|/h$, and likewise for 28. The baseline bounds transfer by [78U's fractional argument](uncutclock.md#a-finite-comparison) for each fixed pair of bits. The three finite ranges are continuous. Taking limits proves the formula for the infimum, without assuming existence of an optimal measurable schedule for irrational shifts.

Run **python3 LocalExchange/privateerror.py** after **python3 LocalExchange/clockgraph.py** in the [recorded environment](README.md#replay), seed 78024. The direct clock optimization uses all private probability corners and an independent maximum-weight assignment with one-ended answers. All 872 comparisons agree exactly, including 400 random cases, half-step widths and width 53. [All 23 earlier cases](privateerror-regression.csv) agree. Ignoring the location fails in 14 of the 872 checks. Dropping $1-r$ fails in 234, including a width-16 case with $r=10/16$ where that term gives $3/8$ instead of $15/32$. Repeated test cases are retained. In the [continuous-time control](privateerror-samples.csv), 100,000 independent pairs of times per shift give discrepancies below .004 in the cost sum. These are simulations of a schedule, not experimental launches.

**Instrument and limit.** Keep every simultaneous record, including blanks, multiple reports and guards. For the 1 ns range and the allowed 4 ps differences, the adverse profile still gives .137750857 per launch versus about .05000009 for the specified single-photon source. The [78R decision](twotimes.md#falsification-and-limits) and its calibration budget stand unchanged. The calculation removes the assumption of exactly repeated private travel times. It retains independent continuous uniform target times. Can an actual controller built from a finite list of delays and measured timing noise supply that protection?
