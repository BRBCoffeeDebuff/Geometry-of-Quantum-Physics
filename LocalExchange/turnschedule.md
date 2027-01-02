# 75D · How much motion can hide between checks?

[Index](README.md) · [Prior work and test design](turnschedule-protocol.md) · [Program](turnschedule.py) · [Data](turnschedule-data.csv) · [Lattice](turnschedule-grid.csv) · [Delay](turnschedule-delay.csv) · [Supplies](turnschedule-battery.csv) · [Trials](turnschedule-trials.csv) · [Replay](README.md#replay)

Alice and Bob each turn a dial from zero to half a revolution. They follow the same shortest arc. Divide it into four equal pieces. Within each piece let Alice move first, then let Bob catch up. At the end of every piece the joint state is exactly what it would have been had they stayed together.

**Every scheduled check passes.** Yet the assumed hidden motion averages .586 changes on Alice's side. Interrupt the experiment instead at a randomly chosen angle of Alice's dial. Now nearly 5% of the joint readings disagree, an effect ordinary quantum mechanics predicts directly.

![The staircase of the two clocks and the exact worst case as checks are added](turnschedule.png)

## Which distance is minimized?

Keep the prepared entangled pair and fixed real rotation axes of [75A](followturn.md). A separate calibration input $|0\rangle$ becomes $(\cos(\alpha/2),\sin(\alpha/2))$. Its ray traverses length $\int|d\alpha|/2=\pi/2$ for every monotone continuous half-turn. The endpoint ray distance is already $\pi/2$, so these paths are shortest. The actual local marginal of the entangled input never moves. The joint ray has speed $|\dot\alpha-\dot\beta|/2$ in the same metric. Minimization of one of these lengths does not imply minimization of the others. This is a distance between states. No spatial route or faster light signal is implied.

Take absolutely continuous monotone angles on a common time interval with rests allowed. The unequal-arm probability is $P=\sin^2((\alpha-\beta)/2)$. The two Alice edges each have absolute probability current $|\dot\alpha\sin(\alpha-\beta)|/4$. Thus for minimal jumps her mean change count is

$$
 F=\frac12\int |\sin(\alpha-\beta)|\,d\alpha .
$$

This is an integral even when Bob is moving. Replacing the integrand by the derivative of the observed mismatch would lose cancellations between the two drives.

## Exact answer for scheduled checks

Suppose the drives have to agree at chosen angles $0=x_0<\cdots<x_n=\pi$. Set $h_i=x_i-x_{i-1}$. The largest possible $F$ equals

$$
\sum_i B(h_i),\qquad
B(h)=\frac{1-\cos(\min(h,\pi/2))+(h-\pi/2)_+}{2}.
$$

On a portion between successive meetings with Alice ahead, her lead never exceeds her own advance from the meeting. Bound $|\sin(\alpha-\beta)|$ by the sine of this advance capped at $\pi/2$ and integrate. If Bob is ahead, use instead Alice's **remaining** advance to the next meeting. Each excursion contributes at most $B$ of its Alice advance. The open set of disagreement is a countable union of such intervals. On the complement the current vanishes. Since $B(0)=0$ and $B'$ is nondecreasing, $B$ is superadditive and these bounds sum to at most $B(h_i)$ in each gap.

To attain it let Alice go first up to a lead $\min(h_i,\pi/2)$, keep that lead while both advance through the rest of Alice's interval, then let Bob catch up. Concavity of sine on the rising quarter and the cap keep the integrand maximal. No constraint is imposed on the time between meetings beyond feasibility. A separate maximum speed with a fixed deadline can exclude this construction.

Convexity makes equal spacings optimal for minimizing the worst case. For $n\ge2$ the answer is $n\sin^2(\pi/(2n))$, asymptotic to $\pi^2/(4n)$. With only the endpoints the maximum is $1/2+\pi/4$. The count can exceed one since Alice may change back. With just one additional check at the halfway mark, exact agreement there still permits mean one. A midpoint alone cannot replace the matched-drive assumption of [75C](turnbound.md).

If at each Alice checkpoint Bob's angle is within $\epsilon$ radians, clip his trajectory within that gap to the two target angles. It moves by at most $\epsilon$ in this comparison by monotonicity. Complete the two endpoint adjustments with Alice stationary. The integrand is Lipschitz, so add at most $\pi\epsilon/2$ in total. Conversely three deliberate out-and-back detours per gap can exceed the bound. Both the path length and the motion change. Zero coupling on Alice's side gives zero local traffic.

## A different measurement when the timing is uncertain

Sample a fresh launch at random with density proportional to the **absolute angular advance rate** of Alice. Interrupt both drives and measure the two arms. Let $M$ be the unconditional disagreement probability in this sampling scheme and $L_A=\int|d\alpha|$. Then

$$
 \mathbb E N_A\le\int\sqrt{P(1-P)}\,|d\alpha|
 \le L_A\sqrt{M(1-M)}.
$$

For a proof, Alice's edges pair equal and unequal configurations one to one, including within the finite drive sectors of [75B](turnbattery.md). Each absolute current is bounded by $|\dot\alpha|$ times the geometric mean of its endpoint populations. Cauchy–Schwarz across edges and then across time gives the two inequalities. This requires a calibrated common edge strength and minimal rates. It allows arbitrary supply phases and even reversals when the full angular variation is charged. For the ideal real pair the first inequality is equality. If $L_A=0$ no sample is needed.

On four staged intervals $h=\pi/4$ and $M=(1-\sin(h)/h)/2=.04984184$. The bound is .68367 against actual mean .58579. Inserting 50 units of common rest at agreement, with angular speed one otherwise, gives wall-time sampling only .00556. A hidden clock or loss during one part of the turn could similarly distort an experimental sample.

## Test and controls

With 8,192 independent launches, the single registered test rejects synchronized ideal drives for measured disagreement above $.01+\sqrt{\log(1000)/(2\cdot8192)}=.03053$ approximately. Include misses as zero and log both flags and timestamps. Calibrate stopping delays, pulse angles, joint preparation and missed pairs to a total probability bias at most .01. The sampling error is bounded by .001. In 20,000 synthetic repetitions at each listed law, synchronized cases never rejected, staged cases always rejected even at adverse bias, and the incorrectly weighted clock sample never rejected. These results concern joint wave dynamics. No hidden label is read.

Run the linked program in the replay environment with seed 75004. It propagates the four-dimensional wave by exponentials, integrates the local edge currents and tests random complex finite supplies. A separate dynamic program optimizes the sum of edge rewards on all monotone horizontal and vertical lattice paths. At each horizontal step, take the running maximum over the allowed lower Bob positions after adding the horizontal rewards. Its largest error in four tested gaps at 2,048 divisions was below $1.83\times10^{-7}$. The direct integrations use 64, 512 and 4,096 subdivisions per segment. Uneven gaps and a random schedule were included, independent of the fitting of any parameters.

**Decision.** The shortest local arc fixes neither timing nor the record. A randomly stopped joint measurement constrains the history in this conditional theory. Determine the tight range at fixed measured disagreement and whether timing variation from launch to launch breaks it.
