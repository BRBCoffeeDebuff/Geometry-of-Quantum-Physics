# 68F · Use the full length of each run

[Index](README.md) · [Prior work and test design](wholeword-protocol.md) · [Program](wholeword.py) · [Data](wholeword-data.csv) · [Counts](wholeword-count.csv) · [Checks](wholeword-check.csv) · [Trials](wholeword-trials.csv) · [Design](wholeword-design.csv) · [Replay](README.md#replay)

**Count all the payments in a row to the same lamp. A run of seven tells us much more than a run of four.** Under the assumptions below this reduces the sufficient number of launches at 95% reliable payments from [2,786,805](runpacking.md) to **7,620**. The new example also allows five times as much stored energy and a 200 times larger absolute tolerance on each energy bound.

The original proposed formula failed on three letters. A 100% classical wave can supply AAA on *every* setting pattern. The correct rule starts giving extra credit at four.

![Whole runs and groups of four under the same calibration. Total launches are sufficient sizes under a specified probability bound.](wholeword.png)

## What to measure

Use fixed connections and the same two-mode optics on all admitted modes. Each of the 15 launches gets an independent fair choice between two analyzers. The squared overlap of their A directions is $.8000\pm.0001$, about 26.57 degrees between real amplitude axes. It is independent of the prepared field. The model under test allows an arbitrarily correlated source program and initial lamps, all independent of the **whole** block of analyzer choices. There is no exchange, reuse of spent heat or outside income.

Start with at most .20 energy units in total at the two receivers. A complete gate requires an input ceiling 1.0001 and a single local irreversible withdrawal at least .9999. Read each physical lamp. Any missing, ambiguous or multiple payment, or failed audit, makes the entire block score zero. Keep every block. On a complete record divide it into maximal uninterrupted runs. Multiply the following weights over the runs.
$$
 f(r)=
 \begin{cases}
  1 & 1\le r\le3,\\
  2^r/(2r) & r\ge4.
 \end{cases}
$$
For example, AAAA BBB AA BBBBBB has run lengths 4, 3, 2 and 6. Its score is $2\cdot1\cdot1\cdot(64/12)=32/3$. Spaces only mark where the lamp changed. Let $W$ denote the resulting score.

**Decision rule.** For each of 508 blocks multiply a running product, initially one, by $(15+W)/16$. Reject the specified isolated wave class if the final product is at least 1,000. The conditional false probability is at most .001 and the miss probability under the stated photon model is below .04819. This is a design calculation. No measurements were made.

## Why the isolated wave has mean score at most one

Fix a program. Grant the [virtual energy allowance](shortwords.md) through the full range of lengths tested. At $n\le27$, dividing by the heat floor and allowing both lamps all possible energy slack requires at most
$$
 [.20+2n(.0002)]/.9999 < b=.211.
$$
An initial estimate .210 would be insufficient at 27. The program checks the inequalities with rational arithmetic. Exact fractions are credited on each gate and one unit subtracted at the paying receiver. Both virtual balances must stay nonnegative and sum to $b$ on every valid record.

**One possible sequence of paying lamps.** To pay A on one setting and B on another, the A fractions would need to differ by at least $1-2b=.578$. Their difference is at most $\sqrt{1-.7999}<.448$ by the norm of the difference of the two projectors. This works even if the prior balances differ. The lamp on each served gate is therefore fixed by the program, giving at most one complete payment word. A source learning past settings need not have this property.

**Few ways to serve each long run.** On a run of length $r$ the total shortfall to the named lamp can be at most $b$ even if it starts the run with the entire reserve. Consider any two setting strings on that run compatible with a complete block. Wherever they differ, their combined shortfall is at least $1-\sqrt{.8001}$ by the norm of the sum of the projectors. There cannot be four such positions because
$$
 4(1-\sqrt{.8001})>2b .
$$
Thus the Hamming diameter is at most three. For $r\ge4$ [Kleitman's theorem](tiltedports-protocol.md) bounds the number of compatible strings by $2r$. For shorter runs use the trivial $2^r$. Restricting the complete setting strings to each disjoint run gives an injection into the product of these allowed sets. **No independence between successive balances is needed.** Under uniform independent settings the chance of a complete record for this program is at most $1/\prod f(r)$. The score is zero otherwise. Average over programs to obtain $\mathbb E W\le1$, also conditional on earlier blocks.

**Counterexample to the registered version.** At $r=3$ the diameter-three restriction is vacuous. Aim three times along the amplitude bisector of the two A rays. Both choices deliver $(1+\sqrt{.8})/2$ to A. Three deficits cost only .15836, below .20. All eight strings work. The proposed cap of six would award $4/3$ with certainty. Alternating triples at opposite lamps keep returning the reserve. At length 12 the erroneous mean is $(4/3)^4=3.16049$. No such bonus appears in the corrected design.

## Short conventional calculation

For a photon in $I/2$, either unitary leaves the two output probabilities equal. Assume independent probability $p=.95$ of an audited clean single payment per gate with a fair label. Include source occupancy, nonabsorption, recovery and the validity of the measurement in this probability. Take zero credit on every other block. Given all gates clean, all $2^n$ letter strings are equally likely. Each ordered composition of $n$ into run lengths occurs twice, once per starting lamp. For any run list the score is the product of its weights.

[Exact enumeration](wholeword-count.csv) of all 32,768 records agrees with the recurrence which appends a run of length $r$ to a composition of $n-r$. Let $a_w$ count records of score $w$. For the primary factor, the expected reciprocal in the lower photon model is
$$
 (1-p^{15})\frac{16}{15}+
 p^{15}\sum_w\frac{a_w}{32768}\frac{16}{15+w}=.98062219534\ldots .
$$
The product of factors has expected value at most one for the wave by conditional iteration. For independent photon blocks the reciprocal product has expectation bounded by the displayed number to the power 508. Markov in each direction gives the two stated bounds. The [code](wholeword.py) verifies the miss threshold exactly as a rational inequality.

At the same calibration, comparing [both scores and all lengths](wholeword-data.csv) using identical error requirements gives the following [sufficient counts](wholeword-design.csv). A dash indicates no certified comparison on the registered grid.

| Clean probability | Whole runs | Groups of four |
|---|---:|---:|
| .90 | 5,391,275 | — |
| .95 | 7,620 | 7,479,243 |
| .97 | 2,250 | 9,595 |
| .99 | 720 | 1,258 |

The separate earlier design allowed 45 launches per block and a different calibration. Its 2,786,805 launches are a secondary benchmark. The comparison above keeps the hardware and numerical grid the same. Only the .95 whole-run choice is primary.

## Limiting case and controls

For fixed exact budgets, imagine letting $n$ grow without accumulating calibration error. The generating function for one positive run with weight and fair letter factor is
$$
 F(z)=\sum_{r\ge1} f(r)(z/2)^r=-\tfrac12\log(1-z)-z^3/24 .
$$
The cubic correction removes the false three-letter bonus. The clean mean scores for positive lengths are the coefficients of $2F/(1-F)$. The unique positive root $F(z_*)=1$ is about .87193827. It gives a simple pole. Positivity and the presence of lengths one and two exclude other poles on that circle by strict triangle inequality. The power series for $F$ is analytic out to radius one, so the mean grows as a positive constant times $z_*^{-n}$. Including independent clean probability gives the growth factor $p/z_*$. This is a limit of the **score**, not an exact threshold for physical mimicry. Finite calibration in this study does not justify taking $n$ to infinity.

[Optical enumeration](wholeword-check.csv) checks complex changes of basis, perturbations and tight four-gate blocks. [150,000 simulations per case](wholeword-trials.csv), seed 68006, gave imperfect photon mean 2.153 ± .027 versus exact 2.189. Rare long runs make the score variable. Complete records occurred with probability .46326 versus .46329 predicted. Feedback at exact .80 using [67Z's .20 reserve](bankswap.md) gives the perfect photon law. Its sample mean 4.642 versus 4.726 is within three estimated standard errors. Independent photons are simpler to calculate.

At .25 reserve the diameter test no longer follows. At .001 supply and heat error even the 15-gate allowance exceeds .211. Calibrate the launch bound, irreversible payments, global store, recovery, dark heater and source behavior independently. Optical leakage between modes or feedback through the setting hardware can defeat the conclusion. No claim here fixes a universal energy scale or shows a discrepancy with standard quantum mechanics.

**Decision.** The full length of each run matters. Next check the loss of information when one replaces optical feasibility by just a pairwise diameter. A set of strings can meet the diameter constraint yet have no single compatible wave program.
