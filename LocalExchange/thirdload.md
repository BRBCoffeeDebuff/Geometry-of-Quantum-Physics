# 79T · One random split and two equal splits

[Index](README.md) · [Prior work and test design](thirdload-protocol.md) · [Program](thirdload.py) · [Data](thirdload-data.csv) · [Resolution](thirdload-grid.csv) · [Counts](thirdload-counts.csv) · [Trials](thirdload-trials.csv) · [Test](thirdload-test.csv) · [Replay](README.md#replay)

**Give two lamps a full pulse of energy to share in advance. Feed them one randomly divided pulse. Then feed them two more, each exactly half and half.** If every pulse pays for one full deposit and the two lamps cannot exchange energy during the burst, the final two deposits must go to different lamps, with probability one. Independent ideal photons would repeat the lamp half the time.

Here is the reason. After the first payment there is still one spare unit between the lamps in the lossless case. The last two pulses bring exactly one more unit to each side. To pay twice at A, A must hold **all** the spare energy. A random first split lands exactly at such a boundary with probability zero. Small imperfections open a measurable interval around the boundary.

![The upper limit on two similar final payments and the count distribution for seven independent random split settings](thirdload.png)

## How the usual probability appears and then fails

Use one pulse of energy as the unit. Start with one stored unit, of which $r$ is at A. With no exchange, loss or auxiliary supply, a divided input sends $q$ to A. Require one pad to spend one entire unit. If $r+q>1$ only A can pay. If $r+q<1$ only B can pay. Except at equality, the A record $X$ and the next A reserve are
$$
 X=\lfloor r+q\rfloor,\qquad r'=r+q-X.
$$
For fresh continuous settings the ambiguous point and upper endpoint have probability zero. At equality either payment is possible. If the sum is two only one unit is paid.

A uniform random first $q$ makes $r'$ uniform for **every** starting allocation independent of the split. Thereafter, for any preset list of fractions, the reserve remains uniform in the unconditioned ensemble. Every individual gate has $\Pr(X_i=1)=q_i$. Even with no random initial draw, the number of A payments differs from the sum of the incident fractions by at most one, by telescoping. Conservation accounts economically for the mean under the imposed payment rule.

The outputs are correlated. For independent uniform splits and a uniform initial reserve, successive reserves are independent uniforms by translation around a circle. A payment at A is a descent $r'<r$. Among three reserve readings only two of the six possible orders give consecutive payments alike. Thus the repeat probability is $1/3$. Payments two gates apart are independent. The count over seven gates has the [known distribution of descents](thirdload-protocol.md) among eight random numbers. The mathematical process is old. The physical condition forcing it here is the one-unit supply and one-unit debit.

## A three-launch bound with slack

The following test needs **no law** for the hidden initial allocation. Give the stores a combined cap $C\ge1$ on each burst. Pad any unused initial allowance harmlessly and call the initial amounts $a,C-a$. The first launch supplies at most $q,1-q$ with $q$ uniform on $[0,1]$ independent of that allocation. Each later launch supplies at most half to either pad. Credit requires a sole payment of at least $h\in[.8,1]$ removed before the next input, with no recycling, import, hidden refill or inter-pad exchange. Waste and arbitrary timing within a gate are allowed. The last payment has its own closing deadline.

Score one only if all three launches have a sole credited payment and the last two go to the same pad. Keep all other bursts with score zero. Then the sharp ceiling is
$$
 \boxed{\Pr(\text{score one})\ \le\ \min(1,C+4-5h).}
$$

To prove it set $z=a+q$, uniform on an interval of length one given $a$. B has at most $C+1-z$ on the first launch. Prefix budgets imply the following necessary conditions.

| Payments | Possible $z$ must lie within |
|---|---|
| BBB | $[0,C+2-3h]$ |
| BAA | $[2h-1,C+1-h]$ |
| ABB | $[h,C+2-2h]$ |
| AAA | $[3h-1,C+1]$ |

The two middle intervals together fit inside $[2h-1,C+2-2h]$. The three resulting intervals have lengths at most $C+3-4h$, and both gaps have length $g=5h-3-C$. For $g\le0$ the stated ceiling is one. Otherwise a length-one window meeting two intervals loses at least $g$ to a gap. If it meets only one, the available length is at most $C+3-4h\le1-g$. This proves the bound even with full knowledge of the settings once the stores are fixed.

To attain it put all $C$ at B. Pay B first. B can also pay twice more for $q\le C+2-3h$, and A can pay twice for $q\ge2h-1$. The per-gate prefixes hold since $h\ge1/2$. Use a fixed priority on any overlap. Each side can infer $q$ from its own first share for exact inputs, so the construction needs no later signal. On the gap allow failures. No fit to the other outcome probabilities is asserted.

**Example.** At $C=1.03,h=.99$ the cap is .08. Starting with everything at B, the successful first fractions are $q\le.06$ or $q\ge.98$. The [direct simulation](thirdload-trials.csv) gives .08036 with sampling error .00046. Starting with half of the reserve on each side gives .07 in theory. The exact case $C=h=1$ gives zero. With two spare units the test loses all force.

## What to measure and what can mimic it

Use the [space and energy conditions of 79S](conefill.md) over the **whole** burst. For example with 30 m clear spacing, a total 40 ns window permits less than 12 m of propagation on each side. Arrange the incoming wave trains and verified supplies so that the three slices are accessible only at their respective gates. A pad that can tap a later pulse early need not obey the prefix inequalities. Verify the initial budget before the first random split and isolate the stores throughout. Use load increments with measured closing times and separate records for blanks, doubles, late results, extra heating and meter saturation. Apply every uncertainty to the direction that helps the tested model.

For ordinary linear waves the first input fractions are the calibrated energies and the next two are halves. Mere linear readout never transfers a full unit from a half. Independent photons at the same splitter, entering one input with vacuum at the other on each launch, give independent output labels at the calibrated settings. The [on/off pattern formula](conefill.md) applies gate by gate if the meters recover. With independent clean probability at least .90 per gate, including preparation, capture, full payment and absence of stray marks, the score is at least $.90^3/2=.3645$. Require unbiased later clean outcomes and verify independence of the clean component. Dead time, afterpulses, timing windows, bias energy and multiphoton contamination require separate calibration. A counter blocked on 40% of repeats scores just .30 even on an otherwise ideal source.

For the one registered choice $C=1.03,h=.99$, take 200 independent bursts. With a combined .015 adverse score allowance reject the account above 44 successes. The two means are at most .095 under the null and at least .3495 under the specified alternative. Hoeffding gives [size below .00194 and miss below .00123](thirdload-test.csv), excluding a failure of the calibration certificates. The general cap requires a per-burst store bound. A bound on its mean alone is different.

## Checks, failures and next question

Run `python3 -B LocalExchange/thirdload.py` in the [pinned environment](README.md#replay), seed 79020. All word prefixes are intersected and the feasible intervals merged. A second calculation debits both actual balances with resolutions up to 50,000. Independent random trials use 350,000 bursts per comparison. The descent law is checked against all $8!$ permutations. Grid points and permutations are not experimental samples.

Let the fill depend on the first fraction. Choosing $a=1-q$ makes a B payment possible at equality and leaves A full. It can pay twice on the next two launches. This deliberate violation scores one. An independent physical refill can instead restore an apparently fresh half repeat rate. A leaky store only reduces the set of possible paid words.

**Decision.** The known carry rule works at the level of individual rates, even without a specially prepared initial random number after the first random split. It fails as an account of independent records. The universal debit was put in by hand. If we permit a transfer between launches, how much energy must actually cross to remove the dependence?
