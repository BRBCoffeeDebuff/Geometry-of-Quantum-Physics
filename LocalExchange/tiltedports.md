# 68D · A tilted analyzer makes the count simpler

[Index](README.md) · [Prior work and test design](tiltedports-protocol.md) · [Program](tiltedports.py) · [Data](tiltedports-data.csv) · [Checks](tiltedports-check.csv) · [Programs](tiltedports-attacks.csv) · [Trials](tiltedports-trials.csv) · [Risk](tiltedports-risk.csv) · [Replay](README.md#replay)

**Turn the second analyzer from 45 degrees to about 41.55 degrees. Keep the connections fixed. Count only two things on blocks of ten launches.** Did all ten payments go to the same lamp? Was any gate missing or unreliable? This simpler rule gives a positive conservative photon prediction at 99.99% good launches. It demands a tighter calibration of energy than [68C](shortwords.md).

![The two fractions available to a wave and the effect of imperfect gates on the score](tiltedports.png)

## What changed?

If a pulse focuses entirely at A on the first setting, it now delivers 56% to A on the other setting instead of half. That small shift is awkward for an isolated source. It can no longer use that pulse reliably when either lamp might hold the spare half unit.

The independent photon $I/2$ still gives a fair output in either basis. A source using information about earlier settings can still imitate it. At exact overlap .56 use the [67Z construction](bankswap.md) with a reserve .44 at one lamp chosen fairly. A correct guess pays it and leaves .44 there. A wrong guess delivers .56 there and .44 at the other lamp. The first can again pay one, but the other is now ready. This works without exceeding the .50 initial budget.

## Comparison

Keep the [68C conditions](shortwords.md) with a precommitted sequence of fields. For each gate the squared overlap $c$ of the two A rays lies in $[.5595,.5605]$, identical across all admitted modes. The switch selects one of two settings fairly and independently. The whole list of potential fraction pairs and initial variables is independent of the current setting string. Unknown optical changes driven by earlier settings during the block would need separate treatment.

At most .50 units are available initially across both receivers. Keep a gate as good only with a certified input ceiling of 1.00001 and a single irreversible local payment of at least .99999, with no unaccounted supply, transfer or re-use. Count a full run $R$ for a good block with ten identical letters. Count a defect $F$ if any gate fails, including a missed or multiple payment. The remaining blocks count too. Then
$$
 \boxed{\Pr(R)\le \tfrac58\Pr(F).}
$$

## Proof by counting possible settings

As in 68C, grant both stores a little extra energy and consider a virtual unit paid on each good gate. For $n\le14$,
$$
 [ .50+2n(.00002)]/.99999 < b=.501 .
$$
Pad the virtual total to $b$. The balance at A on any valid prefix is fixed modulo one in $[0,b]$.

For a given wave, call its A fractions $q_0,q_1$. For the two rank-one projectors, the largest eigenvalue of their sum is $1+\sqrt c$ and the operator norm of their difference is $\sqrt{1-c}$. Diagonalize in their two-dimensional span. Hence the average fraction at either lamp is at most $\alpha=(1+\sqrt{.5605})/2$, and $|q_0-q_1|\le\sqrt{.4405}$. For $d=\min(|q_0-q_1|,1-|q_0-q_1|)$ the larger fraction at either lamp is at most $\alpha+d/2$. For differences above a half this last bound is already at least one.

**How many setting strings can produce a run?** Fix a full hidden program. Runs to both lamps are impossible because the total at A would have to vary by at least $10-2b$, more than $10\sqrt{.4405}$. Compare two strings producing runs to the same lamp. Each differing setting costs at least $1-\sqrt{.5605}$ of combined shortfall to that lamp. The two total shortfalls cannot exceed $2b$. Four differences are impossible since $4(1-\sqrt{.5605})>2b$. [Kleitman's diameter theorem](tiltedports-protocol.md) for diameter three therefore gives at most $2n=20$ full-run strings among 1,024.

**How many strings must fail if any run is possible?** The first eight payments require
$$
 \sum_{j=1}^8 d_j\ \ge\ 2(8-b-8\alpha).
$$
The four largest terms sum to at least $4(1-\sqrt{.5605}-2b/8)>.499$. Fix the other four settings and vary just these four. Unless one of the 16 prefixes fails, two possible final balances must differ by at least .499. Indeed before that separation the width grows by at least $d_j$ on a varied gate, by the signed difference argument in [68C](shortwords.md). After separation the pair persists under any common continuation that both can pay.

To let **both** balances continue, any subsequent A fraction must be within .002 of an extreme or within .003 of half. For a near-extreme fraction $q_0\ge.998$, the opposite setting's fraction is in $[.5149,.6047]$. For a pure wave, decompose it along the first ray and its perpendicular. The extreme possibilities are
$$
 (\sqrt{c q_0}\ \pm\ \sqrt{(1-c)(1-q_0)})^2 .
$$
The same bounds hold with additional unresolved components by Cauchy–Schwarz. Over the stated interval the worst lower and upper bounds are at $q_0=.998$ with $c=.5595$ and .5605 respectively. A low extreme uses the complementary lamp. These ranges preclude both a near-half arrival and either extreme in the opposite setting.

If both settings on each of the last two gates could always carry a separated pair, all four fractions would therefore have to lie within .003 of half. In that case even two successive payments to one lamp are impossible, since $2(.503)+.501<2$. Thus a program admitting a run has an offending setting on one of the last two gates. For every suffix using it, and each choice of the four fixed prefix settings, at least one of the 16 varied prefixes must fail somewhere in the block. Hence $\Pr(F\mid\text{program})\ge1/32$ when a run is possible. Combining with $20/1024$ gives $5/8$. Average over programs, including those which cannot give a run.

## What to test and what failed

On 44,000 blocks use $Y=1$ on a run, $-5/8$ on a defect and zero otherwise. **Reject when the final product of $1+3Y/8$ is at least 1,000.** For the null this nonnegative product has expectation at most one by conditioning at block boundaries. The false risk is at most .001. For independent photon gates of good probability $p$ and fair conditional labels, use $r=p^{10}/512$, $f=1-p^{10}$. With $t=3/8$ the reciprocal expectation for one factor is bounded by
$$
 1-r\,t/(1+t)+f\, (5t/8)/(1-5t/8).
$$
As in 68C the miss is bounded by 1,000 times this expression to the power 44,000. At $p=.9999$ the bound is .04764. The expected score is .00132645. At .999 and .95 the lower mean is negative. [Risk comparisons](tiltedports-risk.csv) and [other lengths](tiltedports-data.csv) are design variants, with only the ten-gate rule primary. A penalty of one misses the stated risk target at this fixed tilt and size. A penalty of 16 even makes the factor negative on defects, so the product rule is unavailable there.

The meter needs independent guarantees on every gate and the joint reserve at the start. Verify that loss, dark payments, multiphoton inputs, recovery, timing and misrouting are inside the claimed probability and error budgets. An energy tolerance .0001 would give a virtual budget above .504, so the stated proof using .501 no longer applies. At overlap .50 focusing still permits a perfect half on the other setting. At .60 the four largest terms no longer have the certified sum. [Exact checks and rotated inputs](tiltedports-check.csv) test these margins.

Of [1,920 preprogrammed inputs](tiltedports-attacks.csv), each tested on all 1,024 choices, the largest observed run family had 11 members. The least defective program among those allowing runs still had 981 impossible words. This is a restricted search and leaves considerable room in the bound. [Independent propagation](tiltedports-trials.csv), seed 68004 and 150,000 blocks per case, gives 295 feedback runs with no defects versus 314 ideal photon runs. A fixed focused wave and a .50 reserve at A pay the entire run with at most one mismatch, exactly $11/1024$. With zero reserve this falls to $1/1024$. The broken last payment control earns only penalties.

**Decision.** Changing the angle makes the observation easier to describe. The assumptions remain demanding. A funded wave can still reproduce the calibrated photon record with previous-setting feedback. Next reduce the reserve in both models and check whether short repeated runs can be used more than once in a block.
