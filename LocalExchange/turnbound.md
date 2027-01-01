# 75C · One joint reading bounds the hidden motion

[Index](README.md) · [Prior work and test design](turnbound-protocol.md) · [Program](turnbound.py) · [Data](turnbound-data.csv) · [Sectors](turnbound-sectors.csv) · [Mesh](turnbound-mesh.csv) · [Trials](turnbound-trials.csv) · [Replay](README.md#replay)

Stop the two drives halfway on a fresh sample and count how often the arms disagree. Call this fraction $M$ in the large-sample limit. For a 1% disagreement rate the specified law of motion permits at most **0.199 changes per turn** on average in either lab. At least 80.1% of complete turns therefore had no local change. If Bob waits, Alice must change every time. This disparity makes a faithful passive local log impossible under no signaling.

There is a catch. The two drives must trace the calibrated matched rotation of [75B](turnbattery.md). A single snapshot of a general pulse cannot tell how far it wandered. Also, the lab can count disagreements by comparing the two records afterward. It cannot count these hypothetical undisturbed changes directly.

![Distance bounds on the number of changes, and a reversal where parity misses some of them](turnbound.png)

## Count the motion including returns

Allow arbitrary complex phases of the joint supply. Keep its purity, independence from the pair, guard levels, common doublet rotations and minimal probability currents of 75B. Write $N_A$ for the number of changes on Alice's edges during the simultaneous turn. The following bounds are sharp as limits over finite supply widths and arbitrary joint preparations.

$$
 M\ \le\ \mathbb E N_A\ \le\ U(M),\qquad
 U(M)=\begin{cases}
 2\sqrt{M(1-M)}&0\le M\le 1/2,\\
 1&1/2\le M\le1.
 \end{cases}
$$

The bound on the right also applies to the probability of at least one change and the probability of odd parity. We claim sharpness here for the **mean count**. A bound on the probability of odd parity need not be tight when changes can reverse.

Condition on a sector with nonzero weight $(|a|^2+|b|^2)/2$ as defined in 75B. Normalize its two complex entries to $|a|^2+|b|^2=1$ and exchange the names of the ends if necessary so that

$$
r=|a|^2-|b|^2\ge0,\qquad \lambda=|a-b|^2,\qquad
r^2+(1-\lambda)^2\le1 .
$$

The last identity with an inequality follows by dropping $4(\mathrm{Im}\,\bar a b)^2$ from the unit Bloch sphere. The sector midpoint mismatch is $m=\lambda/2$. In the coordinate $z=\sin^2(t/2)$ running from 0 to 1, the populations of $00,11$ and the combined middle states are

$$
D_0=|a|^2-(r+\lambda)z+\lambda z^2,\qquad
D_1=|b|^2+(r-\lambda)z+\lambda z^2,\qquad
O=2\lambda z(1-z).
$$

There are two symmetry-related edges incident on each end, exactly one belonging to Alice. Each carries half the signed outward derivative of that end with a minus sign when the derivative is defined as gain. In the minimal law, absolute current counts all passages. Thus the sector's mean is half the sum of the total variations of $D_0,D_1$. Direct integration gives

$$
 f(r,\lambda)=
 \begin{cases}
 r & r\ge\lambda,\\
 (\lambda^2+r^2)/(2\lambda) & r<\lambda .
 \end{cases}
$$

The first case includes the motionless sector. In both cases $f\ge m$. For $\lambda\le1$ the first case has $f\le\sqrt{\lambda(2-\lambda)}$ and the second has $f\le\lambda\le\sqrt{\lambda(2-\lambda)}$. For $\lambda>1$ only the second case occurs and $r^2\le\lambda(2-\lambda)$ gives $f\le1$. Averaging over sector weights and using concavity of the capped semicircle $U$ proves the claim. The ordinary distance versus overlap inequality in the protocol controls the first case. Handling the second is essential.

**Sharpness.** A long uniform diagonal with constant phase increment $\phi$ between its adjacent entries gives $r=0$, $m=(1-\cos\phi)/2$ and $f=m$ away from its two ends. Their combined weight tends to zero. For the other extreme, take amplitudes $q^{|j|}$ on a diagonal centered at the origin before translating into the allowed range, truncate symmetrically and normalize, $0<q<1$. Every interior adjacent pair has $r=(1-q^2)/(1+q^2)$ and $1-\lambda=2q/(1+q^2)$. Thus $f=U(m)$ throughout the interior. Alternating the signs gives the negative of this real overlap, again $f=U(m)=1$. The two boundary weights vanish with width. Vary $q$ and take limits to include the endpoints. These examples allow entanglement between supplies. There is no assertion that independent drives attain all bounds.

## Check the difference between parity and total movement

For $r\ge\lambda$ the probability of odd parity is $r$. Otherwise let $l=(1-r/\lambda)/2$ and $h=1-l$. The result for the minimal Markov law is

$$
 P(\text{odd}\mid a,b)=r+\lambda l^2(l/h)^{1+r/\lambda}.
$$

To see it, tag paths starting at $11$. A mass $\lambda l^2$ leaves this end before $l$, when both ends feed the middle. Between $l$ and $h$ the middle loses mass only to $11$. Both middle states have the same exit hazard $(z-l)/[z(1-z)]$. Survival across this interval is $(l/h)^{h-l}$. Beyond $h$ both ends receive mass, and the fraction of the surviving middle mass going to $00$ is $\lambda l^2/O(h)=l/(2h)$. This follows from symmetry of the middle states and absence of new inflow. Multiply these factors to get the reverse transfer. The forward transfer exceeds it by $r$, so add twice the reverse transfer to $r$. This counts odd Alice parity since both endpoints have equal arms. The degenerate case $l=h$ uses a zero middle interval.

For magnitude ratio .8 and phase 2.6 radians, endpoints require .21951, odd parity occurs with probability .49140 and the mean count is .93112. A state with equal magnitudes and phase $\pi/2$ gives .25 odd and .50 mean. Add to each Alice edge equal forward and backward flow $kP_iP_j$ per radian. Instantaneous populations and midpoint are unchanged. In this last sector the added count is $0.49087\,k$, which violates the upper bound at $k=2$. This sector counterexample extends to long diagonals with that phase increment. **Minimality is a physical premise.**

## How to try to break it

Use the program linked above. It compares midpoint quadrature of independent rotation matrices at five resolutions against the sector integral. The largest absolute error at 8,192 intervals was below $2.46\times10^{-8}$. A separate DOP853 integration of the wave and the tagged Markov populations stops $10^{-5}$ radians short of the zero middle population, with relative and absolute tolerances $3\times10^{-11},10^{-13}$. The parity and count agree to within $10^{-6}$ on the nonsingular selected cases. The table includes complex Gaussian holdouts for widths through 256 and both saturating families. Mesh points have no sampling interpretation.

For independent sine amplitudes on 32 levels $M=.004518$ approximately, giving an upper bound .13413 against an actual model mean .09064. The ordinary prediction needs just the adjacent overlap and the two-gate meter gives a flag at both settings. To test a **claimed** passive logger, use three independent samples with $n=8192$ each. Read the joint midpoint on the first. Read Alice's full-turn parity claim on each of the others with Bob waiting or following. Precalibrate state preparation, pulse shapes, report error, efficiencies and cross-talk. Include misses as zero and retain every time and flag.

Use $M_+=\min(1,\hat M+.01+\sqrt{\log(2000)/(2n)})$. Reject if the wait-minus-follow flag difference is below

$$
1-U(M_+)-.12-\sqrt{\log(2000)/n}.
$$

The .12 allows .05 misreport and .01 bias per setting. The two one-sided Hoeffding errors add to at most .001. In 20,000 synthetic repetitions per case (seed 75003), neither the faithful nor the adverse faithful case rejected. All gate cases rejected including a .02 adverse difference. With midpoint .50 the procedure lost its power as expected. A rejection concerns the combined preparation, jump law and passive reader. In the real gate example the pulse was disturbed. An apparent remote dependence would demand a check of the apparatus first.

**Decision.** The geometry of one Bloch sphere controls the full count here even with complex phases. An unknown schedule remains a serious loophole. Test which time or length information is sufficient when the drives need not stay synchronized.
