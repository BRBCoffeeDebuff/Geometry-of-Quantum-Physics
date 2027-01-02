# 86K · Use the same stop for both readings

[Index](README.md) · [Prior work and test design](midfront-protocol.md) · [Program](midfront.py) · [Data](midfront-data.csv) · [Higher occupations](midfront-trials.csv) · [Replay](README.md#replay)

The final reading in [86J](almostfull.md) is surprisingly sensitive to tiny errors. A simpler alternative is to read the power already at the pad **halfway**. At this same moment, on fresh launches, measure the interference with the source. Multiple occupations can make one of these readings large, but it is hard for them to make both large.

We can even combine them physically. Use a fixed unbalanced splitter and measure the mean at one output. Its maximum is **62.70%** with only multiple occupations and vacuum, compared with **76.61%** when single excitations are possible. Measuring 74% would require over 81% of the incident mean to come from single excitations under the model.

![Halfway population and interference are constrained together. A tilted output separates the two maxima more than a balanced output](midfront.png)

These bounds require the [whole-device speed calibration](fringecost.md) in every populated sector. A passive pair with the usual one-particle bandwidth alone can give the full single-excitation answer.

## A sharp curve

At scaled time $\pi/4$, write $p$ for mean pad occupation divided by incident mean and $V$ for the normalized signed interference of [86I](fringecost.md). In all sectors $0\le p\le1/2$ since survival of the full launch is at least one half. With singles allowed $|V|\le2\sqrt{p(1-p)}$, the usual positivity bound on one-particle coherence. A single excitation realizes the entire upper curve.

With only vacuum and occupations of two or more, put $p_0=1-1/\sqrt2$. The sharp upper boundary is

$$
|V|\le B(p)=
\begin{cases}
2\sqrt{p(1-p)} & 0\le p\le p_0,\\
\sqrt{1-2p}\,(1+\sqrt{4p-1}) & p_0\le p\le1/2 .
\end{cases}
$$

For example, at $p=0.49$ the upper limit drops to about 0.28. At $p=0.50$ it vanishes. Near the endpoint this dependence is a square root of the halfway deficit. The fourth root in the earlier analysis applies to a different reading at twice the elapsed time.

**Proof.** Reduce each multiple sector to two particles as in 86I, mixing their reduced states with weights proportional to their contribution to the mean. The probability that both are in $S$ is at least $1/2$. Extra signal modes may be replaced locally by $S$ for this calculation. The channel keeps the $S,D$ block, maps the orthogonal block to $S$ and drops cross terms. It preserves $p$ and $V$ and can only increase the two-source probability.

In the two-particle state let $r$ be the weight of $SS$. The weights for exactly one and two in $D$ are $2(1-p-r)$ and $2p+r-1$. Only the symmetric combination of the one-in-each states couples to the others through the average exchange. Positivity of the two relevant two-by-two minors gives

$$
|V|\le 2\sqrt{1-p-r}\left(\sqrt r+\sqrt{2p+r-1}\right),
\quad \max(1/2,1-2p)\le r\le 1-p .
$$

Equality is possible with nonnegative real amplitudes equal to the square roots of the weights. Differentiating in the open interval shows that the sign of the derivative is that of $1-p-r-\sqrt{r(2p+r-1)}$. It changes at $r=(1-p)^2$. Thus take $r=\max(1/2,(1-p)^2)$, with endpoints by continuity. The state is within angle $\arccos\sqrt r\le\pi/4$ of $SS$. A single two-dimensional rotation from $SS$ to this state meets the speed limit. All states on the curve are therefore feasible. The achievable set is convex by mixing, so its upper boundary is concave.

## Read a tangent with one detector

Take a tangent at $p=0.41$ on the multiple curve. Its slope is $-b=-9\sqrt2/4$. Measure the number in the normalized combination $\sqrt a\,S+\sqrt{1-a}\,D$, with

$$
g=(4+b^2)^{-1/2},\qquad a=(1-bg)/2\simeq0.076676 .
$$

The splitter admits 7.67% of source power and 92.33% of pad power into this output when tested one at a time. Fix the phase for addition. Since $\sqrt{a(1-a)}=g$, the observed mean fraction is at most $a+g(V+bp)$, with equality if there are no spectator populations. The tangent bounds this by $M=a+g[B(0.41)+0.41b]=0.6269973\ldots$ for multiples. A single can reach $S_1=1/2+g=0.7660760\ldots$ at $p=1/2$. Both bounds are attainable. Consequently a measured fraction $A$ requires

$$
f\ge\max\left(0,\frac{A-M}{S_1-M}\right).
$$

An observation above $S_1$ challenges the entire model. A balanced splitter gives a gap of just $(1-3\sqrt6/8)/2\simeq0.04072$. This choice gives 0.13908. The tilt was selected analytically for an illustrative tangent, with no claim yet of optimality.

## Reproduction and experimental price

The curve agrees with direct maximization over the weights and exact exponential evolution to $10^{-8}$, including $p=0.3871$. A separate full number-space eigenvalue calculation adds a nonnegative penalty times the launch projector and subtracts half that penalty from the largest eigenvalue. It reproduces the one- and two-excitation support values, with larger sectors checked through 32. The unscaled passive pair gives the forbidden higher value by using twice the allowed bandwidth. The tests are deterministic.

For a prospective one-setting test calibrate the two transmissions, relative phase, input mean, total interaction bandwidth, response linearity and clock independently. Allow upward bias at most 0.005, input mean one, second moment at most two and ideal number detection. In 100,000 independent launches measuring a mean of 0.68 or more rejects the multiple-only model with probability of a false rejection below 1% by Chebyshev, since $\sqrt{2/(100000\cdot0.01)}<0.045$. Include every launch. Additional readout noise or tails require additional allowances. This avoids calibrating a near-perfect final transfer or a revival. The model still presupposes number sectors and a bound on the generator well beyond a weak optical test.
