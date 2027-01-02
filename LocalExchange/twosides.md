# 84W · The two distances from a tie

[Index](README.md) · [Prior work and test design](twosides-protocol.md) · [Program](twosides.py) · [Data](twosides-data.csv) · [Timing checks](twosides-checks.csv) · [Precision](twosides-trials.csv) · [Replay](README.md#replay)

Imagine a pencil balanced on its tip. The initial tilt decides the side, and a very small tilt takes longer to reveal itself. Suppose the right side wins 70% of the time. **Among the very last pencils to fall, a regular symmetric detector predicts a nearly even split.** Almost equal numbers started extremely close to balance on either side.

That sounds harmless. But if the final label is an exact sharp measurement, the clock for each label must work the same way for every input. Changing the frequencies from 70/30 to 50/50 exposes the inconsistency. There are two instructive escapes. One hides the information in exceedingly small tilts. The other changes the distance to each finish line.

![A symmetric pointer with regular linear tilt has different conditional delays on the two sides. A flatter initialization loses precision, while moving the cuts preserves a common clock.](twosides.png)

## A limit for regular encoders

Let $X$ be uniform on $[0,1]$, $0<p<1$. For each $p$, a continuous seed $z_p(X)$ has the sign of $p-X$ and no other zeros. Assume fixed symmetric amplification and readout such that a launch is still waiting at a late deadline $s$ exactly when $|z_p(X)|<c(s)$, with $c(s)>0$ decreasing to zero. Even allowing the same $p$-dependent cut on both sides would work for the following obstruction.

If the first nonzero Taylor term at equality has finite order $k$, then $k$ is odd and on either side $|z_p(p+x)|\sim C_p|x|^k$, $C_p>0$. Thus

$$
 \Pr(+,{\rm late})\sim (c(s)/C_p)^{1/k}
 \sim \Pr(-,{\rm late}).
$$

Indeed off any tie neighborhood the magnitude has a positive minimum. Inside, sandwich it between $(C_p\pm\epsilon)|x|^k$ and integrate the two lengths. This works even without local monotonicity. Each preparation may have a different finite order.

A joint measurement refining the exact two labels requires these two masses to be $p S_+(s)$ and $(1-p)S_-(s)$ with survival functions independent of $p$, by [84V](latebit.md). Their ratio tending to one would imply $S_+(s)/S_-(s)\to(1-p)/p$. Two different gains cannot both pass. In particular any real analytic sign-changing seed in this class fails. The statement tests **joint** label and time, including all slow trials. An arbitrary delay or a noisy pointer changing the final label lies outside the theorem.

For the linear seed $p-X$ and $c=e^{-s}$, the late masses are exactly $\min(p,c)$ and $\min(1-p,c)$ as in [Note 22](../TemporalPaths/record.md) with a different normalization. At $s=3$ and $p=.7$ the conditional late fractions are .07112 and .16596. With $.5$ both are .09957. A cubic seed simply replaces $s$ by $s/3$. For a prospective one-bit comparison use the joint minus-and-late event at $s=3$ for $.7$ and $.5$. Under a sharp meter its second probability times .6 must equal its first. The linear seed predicts a difference $.4e^{-3}=.01991$. For independent paired trials the difference score spans 1.6. With no systematic error, 100,000 pairs and the midpoint cutoff the one-sided Hoeffding error is below .001 on either model. Bound timing, preparation, missed or mislabelled records separately before using this comparison.

## Two ways past the proof

Take the known bistable equation $\dot y=y-y^3$ in growth units, $|y|<1$. In the coordinate $z=y/\sqrt{1-y^2}$ it is just $\dot z=z$. Start with $y_0=z_0/\sqrt{1+z_0^2}$. The sign persists under this ideal deterministic drift. The equilibria $\pm1$ are stable, with no protection against unlimited external noise. An exact zero never moves.

Let $P$ be $p$ on the plus side and $1-p$ on the minus side. The normalized distance $u=|p-X|/P$ is uniform on $[0,1]$ given either sign, and $u=1-R$.

**Keep fixed thresholds, change the seed.** Set $z_0=\operatorname{sgn}(p-X)\exp[-(\log u)^2]$ with value zero at equality. This is smooth to all orders across the tie for $0<p<1$. Every one-sided derivative there is zero since any power of $1/u$ times any polynomial in $\log u$ is dominated by the exponential. Read $|z|=1$. The time is $(\log u)^2$ with common survival $e^{-\sqrt{s}}$ and mean 2. All polynomial moments exist but no positive exponential moment does. This also reveals a general cost. A smooth flat seed obeys $|z_0|\le C_n |p-X|^n$ near the tie for every $n$. With exponential growth and fixed cuts its survival is bounded below at late times by $c_n e^{-s/n}$ for every $n$. An exponential upper tail is impossible.

An absolute uncertainty of $10^{-6}$ in this seed leaves the sign of **2.43%** vulnerable. Even at $10^{-12}$ the fraction is .521%. These are probabilities of ambiguity, not a noise distribution. The [precision table](twosides-trials.csv) contrasts the linear seed's .0002% at $10^{-6}$ in the 70/30 case. This contrived construction embeds the normalization in the initial condition.

**Keep the linear seed, change the thresholds.** Use $z_0=p-X$ with cuts $+p$ and $-(1-p)$. The time is $-\log u$ with survival $e^{-s}$ on either side. Equivalently, record the coordinate

$$
 x(s)=p-z(s)=p+e^s(X-p),\qquad \dot x=x-p.
$$

Its first contact with the **fixed** endpoints 0 or 1 announces the label. This is an unstable displacement measured about a gain-dependent center. At contact the reported $x$ is fixed by the sign and contains no extra information. If the actual internal value of $y$ is also displayed, its magnitude at the first contact is $P/\sqrt{1+P^2}$ and the same sharp-measurement test fails. Reading the internal slope can also leak the gain. An engineered comparator is needed to restrict the record.

These are compatible joint probability laws for a fixed quantum instrument. Measure the two basis labels and draw the corresponding independent delay. This short conventional construction requires neither an analog seed nor a physical balance point supplied by the unknown input. Nothing here derives the reference draw, a source for the bistability, a unit of action, or a permanent noiseless memory.

## Checks and decision

[Direct time stepping](twosides-checks.csv) of the cubic equation at two tolerances gave maximum refined error $4.43\times10^{-11}$ against the linearizing coordinate, including close finite cases and with ties retained as never resolving. [Samples](twosides-data.csv) use 131,072 independent draws per gain, seed 8423, with shared draws across clock variations. No flagged six-error discrepancies in cells with expectation at least 20. Tiny probabilities are analytic, beyond the sampling resolution. [Replay](README.md#replay).

Keep the endpoint picture. It is exactly the [rotating-threshold time](turnclock.md) after a change of clock, and the word “endpoint” refers to a coordinate of the receiver. Can the same simple flow describe more than two channels and explain the rest of the observable state at the first contact?
