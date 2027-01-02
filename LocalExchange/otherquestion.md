# 81N · The question the calibration left out

[Index](README.md) · [Prior work and test design](otherquestion-protocol.md) · [Program](otherquestion.py) · [Data](otherquestion-data.csv) · [Allocation LP](otherquestion-grid.csv) · [Rotated checks](otherquestion-checks.csv) · [Trials](otherquestion-trials.csv) · [Design](otherquestion-risk.csv) · [Replay](README.md#replay)

**Ask the other question.** The earlier equipment passed a check that requires plus with certainty. Change the analyzer on a randomly chosen half of the launches. The ordinary result on that half is an even split. The proposed apparatus must give minus every time if it passed the first check perfectly and has no additional supply.

This failure survives even if someone tells the receiver everything about the incoming signal. The two questions would require an ample store at opposite ends of the apparatus. The builder can fund only one of them. That alone limits the answers.

![The qubit rates for both questions and the least additional energy for faithfully paying the whole table.](otherquestion.png)

## A bound that uses no hidden answers

Use [81G's fixed credits](priceofchoice.md) and [81L's all-launch cap](onebudget.md). Generalize the first and second credits at their respective plus pads to $q_1,q_2$ with $\Delta=1-q_1-q_2>0$. The unused fraction goes to the other pad. Positive answers at questions 1 and 2 respectively need $h_i=1-q_i$ at opposite pads. Draw the setting privately and fairly after loading $A,B\ge0$, $A+B\le1$. On the actual launch record the choice, sign, receipt of a full payment at the named pad and any gross extra supply $W$ before payment, including traffic from the opposite store. Use one pulse as energy unit. No removal of failed transactions.

Let $p_j$ be the plus probability in question $j$ on the same preparation. For a full paid plus record give credit $Z=(1-W/\Delta)_+$, otherwise give zero. Then
$$
 \boxed{E Z\le 1/2.}
$$

Fix the actual early record. Its two plus shortfalls are $D_1=(h_1-A)_+$ and $D_2=(h_2-B)_+$. They sum to at least $\Delta$, so $\sum_i(1-D_i/\Delta)_+\le1$. Each value bounds the credit for that question whatever late decision is made. Average over the fair coin. Nothing assigns answers to incompatible measurements on one qubit. The two simultaneous objects are ordinary stored amounts. This [elementary exclusivity argument](otherquestion-protocol.md) concerns the payments.

## Sharp price of matching both rates

If every answer is paid in full, put $r=(p_1+p_2-1)_+$. The least gross additional energy on average is
$$
 E W\ \ge\ \Delta r/2.
$$
Also $P(\text{plus and } W\ge\Delta/2)\ge r/2$, since on every early record at most one plus can cost less than $\Delta/2$. A failed plus payment can instead be counted once toward this last tail. Missing a sign entirely reduces the unconditional reported plus rates. Do not renormalize them.

Both lower bounds are attainable with the preparation label. Draw a uniform $U$. Request plus for the first question when $U<p_1$ and for the second when $U>1-p_2$. The two intervals overlap by exactly $r$. Give A the amount $h_1$ for the first plus or $q_2$ for the second plus alone. When neither is requested use any amount between $q_2$ and $h_1$. Give B the remainder. On the overlap, the second plus requires exactly $\Delta$ extra, while the first is free. Equalities at affordability are allowed. For a biased coin, fund the more frequent question on the overlap. The minimum mean becomes $\min(\lambda,1-\lambda)\Delta r$ by weighting both conditional shortfalls with at least the smaller choice probability in the lower bound. With no extras the entire triangle $p_1+p_2\le1$ is attainable for a known input.

## Comparison on the same six inputs

Write $c=1/\sqrt2$, $l=(1-c)/2$ and $h=1-l$. Set $q_1=q_2=l$ **on every preparation**. The two qubit axes are $u=c(1,0,-1)$ and $v=c(-1,0,-1)$. For a qubit with Bloch vector $b$, ordinary projectors give $p_j=(1+b\cdot u_j)/2$ and
$$
 (p_1+p_2)/2=(1-c b_z)/2.
$$
Classical Jones intensities have the same normalized means. A definite single outcome and its work cost need further physical rules.

| Input | Qubit plus rates | Least mean extra for complete payments | Least probability of large extra supply |
|---|---|---:|---:|
| Original target | $l,l$ | 0 | 0 |
| Either plus probe | $1,.5$ or $.5,1$ | .176777 | .25 |
| Either minus probe | $0,.5$ or $.5,0$ | 0 | 0 |
| Opposite pole | $h,h$ | **.25** | **.353553** |

The opposite pole uniquely maximizes the fair plus rate. On that input the least-cost controller needs extra energy on about 35.36% of launches. Charging $c$ on those launches averages a quarter pulse. Reversing one probe's label or changing its credits changes the apparatus and the comparison.

**Important limitation.** Ordinary quantum theory does not promise that sampled signs power the loads. For example, a qubit analyzer independent of two half-filled stores gives both correct rates with a separate power supply. It draws $c/2$ on every plus and hence about .301777 extra on average at the opposite pole. Its credit is about .426777, consistent with the bound. The optimal .25 uses advance knowledge of the preparation to economize on reserves. There is no predicted contradiction with quantum mechanics.

## A small experimental audit

Preselect the opposite pole as the sole primary preparation. Meter one full calibrated load in units $E_0$, or $E_0/\omega$ of action at fixed angular frequency. Privately switch between the two settings after measuring the reserves. Keep the credits fixed with a dedicated splitter or driver. Check source and analyser on separate prepared references. Calibrate storage and load meters with known pulses, time-resolve both incoming and inter-pad flows, count control work, block early choice leakage and use a fixed gate with sufficient recovery time.

Use 250 independent starts. Compare the mean of $Z$ to $(1/2+h)/2=.6767767\ldots$. Under the budget mean at most .5, or the proposed combination of ideal qubit rates with every sign fully paid at zero additional supply, mean $h$, a total adverse systematic allowance .03 gives each one-sided Hoeffding risk below .000022. For example, .01 pulse error on extra supply contributes at most $.01/c$ to the credit. Reserve the remainder for credit and choice calibration, source contamination, sign identification and other errors. Use conservative lower and upper scores for ambiguous amounts, missed or multiple detections, dark signals and uncertain receipt. Reject the budget conjunction only if the lower score exceeds the cut. Reject the ideal free-payment combination only if the upper score lies below it. Check actual rates and energy balance separately to locate the cause. A high score first calls for a search for hidden power or setting dependence.

## Attempts to break the result

Run `python3 LocalExchange/otherquestion.py` with the [pinned environment](README.md#replay), seed 81014. Linear programs vary nonnegative weights on every binary answer list and reserve grid. Plain grids miss exact affordability. Including the threshold knots recovers both minima to $10^{-9}$, also on 128 rotated complex states with asymmetric credits and unequal choice probabilities. The program varies the grid separately from random trials.

In 320,000 simulated opposite-pole launches the least-cost controller used .24952 extra and scored .50038. Withholding the unsupported signs or failing to pay preserved this credit while losing one of the two desired features. Advance notice of the setting and surplus stores trivially break the bound. Reprogramming the plus credit to equal its desired frequency at each setting also works with a uniform reserve. That is closer to [80Z](balanceaxis.md), where the apparatus explicitly knows the state and can set the split. The price has moved to producing that state-dependent split.

**Decision.** The fixed-credit device fails the full qubit comparison even with unlimited preparation information. This replaces a delicate mode reconstruction with one preparation and two supply meters. The [waveform result](threeanswers.md) remains a conditional theorem about the narrower check. Next ask whether the system itself can supply the split when given just the qubit, without an independent preparation label.
