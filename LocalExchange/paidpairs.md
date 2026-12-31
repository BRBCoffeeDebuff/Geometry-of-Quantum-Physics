# 67D · Can each lamp pay for its marks?

[Index](README.md) · [Prior work and test design](paidpairs-protocol.md) · [Program](paidpairs.py) · [Data](paidpairs-data.csv) · [Enumeration](paidpairs-small.csv) · [Costs](paidpairs-cost.csv) · [Trials](paidpairs-trials.csv) · [Records](paidpairs-records.csv) · [Replay](README.md#replay)

One lamp starts with a full unit in reserve. Whenever it is active it receives half a unit. **Could it make three full marks on its first three active turns?** It would have just 2½ units to pay a bill of three. A quiet gap in between adds nothing if the lamp is inactive.

Ordinary single-photon optics allows that run. Even at 50% efficiency, a block of 64 launches in the [three-lamp experiment](watchedtap.md) has an **84.21%** chance that some lamp would overdraw its store at some point. We can exactly imitate every separate launch using a shared random draw. Funding the resulting sequence is a different problem.

![The probability of an overdrawn block increases with length. At low efficiencies the long-run average shortfall can still be small.](paidpairs.png)

This comparison assumes each mark consumes one calibrated unit and the incoming wave really supplies a half unit at both active sites on every launch. A whole photon, an ordinary whole particle, a powered indicator and a source that can pay remotely all escape this inference.

## The measurement first

Choose AB, AC or BC independently and uniformly on each launch. Keep the choice and all three flags including blanks. A one-photon input at the [ideal settings](watchedtap.md) puts probability one half at each selected detector and zero at the other. Take a fixed absorption efficiency $\eta$, no dark marks, independent preparations and full recovery between launches. With probability $1-\eta$ no lamp marks. Each active lamp marks alone with probability $\eta/2$. Every successful absorption makes a full transfer of $E_*=\hbar\omega$ in the fixed-frequency approximation.

The alternative is a classical wave of energy $E_*$ divided equally between the selected pair on each launch. Target the same records using only prior instructions, local inputs and memory. Divide all energies by $E_*$. Let $b_{it}$ be the flag and $a_{it}$ equal one if lamp $i$ is in the pair and zero otherwise. Set

$$
 D=\max_{i,\,0\le s\le t\le n}
 \sum_{j=s+1}^{t}\left(b_{ij}-\frac{a_{ij}}2\right).
$$

This is the largest energy shortfall over **any contiguous part** of the record at any lamp. It can be calculated with a running sum at each lamp, subtracting its smallest earlier value. It requires no knowledge of a hidden winner, fine phase measurement or coincidence postselection. Test whether $D>K$, with $K$ the capacity per lamp. No energy may enter from another source and a mark must actually consume its unit by the gate boundary. Give the model a full initial store and allow free disposal of overflow. Permit simultaneous settlement of the incoming half and outgoing mark.

## Exact separation of the two record laws

For $0\le\eta\le 2/3$, the smallest total variation distance from the independent target law $Q$ on choices and flags, among split-wave readers satisfying these assumptions, is

$$
 \boxed{\inf_P\|P-Q\|_{\rm TV}=Q(D>K).}
$$

1. **Necessity.** At the beginning of any interval the lamp has at most $K$. Its payments cannot exceed that plus all subsequent income up to the end of the interval. This part holds even with advance information or a setting clue of the kind in [67C](erasepath.md).
2. **Sufficiency for a path.** Start full and update $x\mapsto\min(K,x+a/2-b)$ at each site. Its deficit from full updates as $y\mapsto\max(0,y+b-a/2)$. Unrolling this recurrence gives the largest suffix shortfall. An attempted payment first goes negative exactly when an interval violates the bound.
3. **A local optimum without future data.** Before each new pair draw one independent instruction naming A, B or C with probability $\eta/2$ each, or nobody with probability $1-3\eta/2$. The named lamp attempts a mark only when active. Without payment this realizes $Q$. With payment, suppress only an unaffordable mark and update the store using what was actually paid. No lamp needs to know its partner. Coupled to the same choices and instructions, the two records differ exactly on the event $D>K$ in the attempted record. The coupling inequality gives the matching upper bound.

The support argument is familiar from [27G](../WaveHistory/wheel-proof.md). The point here is that three separate readers can attain it with a common past and fresh settings, without sampling a list conditioned on future settings. No fixed memory size, apart from energy, is needed for the lower bound. The attaining rule needs only the current fill and current instruction.

Above $2/3$, the attempted count simulation itself fails for repeated identical local inputs. At most one of the three active responses can be yes under a shared draw if all pair coincidences are forbidden. The sum of the three probabilities would exceed one. The [efficiency result](tapefficiency.md) covers this issue separately. A linear feasibility check accepts .5 and $2/3$ and rejects .67 and one. The energy lower bound survives above the cutoff, but equality has not been asserted there.

## Compute the observable

Use half units and integer $m=2K$. Start at $(m,m,m)$. On each gate increase the two active coordinates by one, subtract two at the marked lamp, and cap each at $m$. Omit negative destinations from a matrix $Q_0$ of transition probabilities. The missing probability mass is precisely the cost in total variation,

$$
 Q(D>K)=1-e_{(m,m,m)}^\top Q_0^n\mathbf1.
$$

The omitted probability is counted in the result. The experiment keeps every gate. Blocks of length $m+1$ with one fixed lamp marked on every gate occur independently with probability $(\eta/3)^{m+1}$. This gives a simple proof that the discrepancy tends to one for every positive efficiency and any finite store. It is a poor numerical estimate at moderate block lengths.

| Efficiency | Capacity per lamp | 64-launch discrepancy | Minimum mean extra energy per launch over those 64 |
|---:|---:|---:|---:|
| 25% | 1 | .20812 | .00208 |
| 50% | ½ | .99939 | .06104 |
| 50% | 1 | .84211 | .01812 |
| 50% | 1½, held out | .41014 | .00563 |
| 50% | 2 | .14767 | .00177 |
| 60%, held out | 1 | .96055 | .03418 |

The value for capacity two falls below the proposed .15 rejection cutoff. A precise capacity calibration is consequential. With zero efficiency the discrepancy vanishes. With no storage it is $1-(1-\eta)^n$, the probability of any report.

## How much external energy would repair the record?

Now allow each lamp its own external supply. On a prescribed path the cheapest rule supplies only the deficit as it occurs. To prove optimality, compare the greedy fill $x$ and cumulative input $c$ with any feasible rival $x',c'$. Initially $c'-c\ge\max(0,x'-x)$. Write $v=a/2-b$, $h=\max(0,-x-v)$, and let the rival add $h'\ge0$. Feasibility gives $h\le\max(0,x'-x)+h'$. Thus the cumulative difference remains nonnegative. The fill difference after the update is at most $\max(0,x'-x+h'-h)$ by monotonicity and the unit Lipschitz bound on clipping at capacity. This is bounded by the updated cumulative difference. Induction proves optimality even with foreknowledge, as in the [storage literature](paidpairs-protocol.md).

In a given lamp's active turns put $p=\eta/2$. The fill in half units steps down with probability $p$, up with probability $1-p$, reflecting at both ends. By adjacent probability balance the stationary weights at levels $0,\ldots,m$ are proportional to $1,r,\ldots,r^m$ where $r=(1-p)/p$. Only a downward step from zero needs half an external unit. There are exactly two active lamps per gate. Add their expectations without assuming independence between them. For $p>0$ the minimum long-run input **across all lamps per launch** is

$$
 \frac{p}{1+r+\cdots+r^m}.
$$

At $\eta=.5$ and $K=1$ this is **$1/52$**. The initially full stores reduce the 64-launch mean to .01812. The external input can be small even while the chance of needing some is large. A lamp with its own power supply is a real counterexample to inferring a contradiction from the flag sequence alone.

## Independent checks and instrument limits

[Exhaustive four-gate enumeration](paidpairs-small.csv) computes the two full probability tables and sums their absolute differences, divided by two. At the primary settings this gives $5/144$, matching the matrix calculation. A separate [linear optimization](paidpairs-cost.csv) charges all extra input and allows arbitrary disposal. It agrees on 18 records to $10^{-9}$. All contiguous intervals were checked independently on those records. The expected cost of the next launch after 512 gates agrees with the stationary prediction to $10^{-9}$ for the tested inputs.

[Simulated blocks](paidpairs-trials.csv) use two independent generators of the target law. Of 1,000 photon blocks, **825** exceeded capacity. With the shared instructions and a free power supply, **842** did. Suppressing unaffordable marks reduced 32,037 attempted marks to 30,285 actual marks and all 1,000 resulting histories passed the budget test. The [records](paidpairs-records.csv) encode each launch as a digit. Read each sequence as text including leading zeros. The settings are 0 for AB, 1 for AC and 2 for BC. The flag weights are 4, 2 and 1 for A, B and C. The gap is $D$ in payment units.

**Calibration is the difficult part.** A violating interval exceeds capacity by at least half a unit. For example, allow at most .05 extra initial capacity, at most .003 additional income per gate at each site including inactive gates and at most .003 lower cost per reported mark. The most favorable 64-gate correction is $.05+64(.003+.003)=.434<.5$. These are requirements for this illustration, not measured tolerances. They demand independently bounded per-trial inputs and all usable stored energy, including any hidden supply, work on reset and timing overlap. An average power reading cannot establish them. Verify the paid transfer calorimetrically, meter the auxiliary lines, bound multiphoton contamination and false marks, and charge ambiguous gates against the error allowance. A missing genuine mark can only lower the computed shortfall. Use fresh independent blocks or justify appropriate conditional risk bounds.

The registered test rejects above 150 failing blocks in 1,000. With at most .04 adverse probability per independent block the split-payment false rejection bound is $\exp[-2000(.15-.04)^2]<3.1\,10^{-11}$. Under the specified independent photon law the miss bound is $\exp[-2000(.84211-.04-.15)^2]$. This does not include failures of the calibration premise. No instrument data were used.

**Decision.** Even granting a lamp a perfect clue to the setting as in [66Z](earlypiece.md) leaves the half-payment bound unchanged whenever the incoming halves are fixed. The new observable depends on what was physically delivered and removed. It supplies no reason for the size of the unit. Next test which part of the conclusion survives when only an ensemble power calibration is possible.
