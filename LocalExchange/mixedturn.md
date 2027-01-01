# 75L · A hidden partner cannot shorten the two-reading bound

[Index](README.md) · [Prior work and test design](mixedturn-protocol.md) · [Program](mixedturn.py) · [Data](mixedturn-data.csv) · [Hidden system](mixedturn-channel.csv) · [Third stop](mixedturn-three.csv) · [Loss](mixedturn-loss.csv) · [Trials](mixedturn-trials.csv) · [Replay](README.md#replay)

An unseen partner can make the signal look mixed as it travels from one arm to the other. Does that give it a shortcut? For the [two interrupted readings](longerturn.md), **the exact lower bound on distance survives**. Two pure paths, used in suitable proportions, can reproduce both mixed states and the distances between consecutive stops. The proportions are the same at both stops.

![Two paths with the same segment costs, and an apparent violation caused by throwing away negative readings](mixedturn.png)

The left panel shows transverse projections of the stops. On the right, a detector that drops a quarter of its negative signs changes a score of one into 1.2 if only surviving events enter the average. The original path was shortest. Conditioning on survival changed the question.

## Which geometry?

Use the same quantum channel at every time to obtain the visible qubit, for example by tracing out a partner. Assume the visible input and output are the two pure opposite poles. Define the root fidelity $f(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$ and Bures angle $\arccos f$. The length is the supremum of sums of these angles along ordered subdivisions. It becomes the ray length for pure states. Fidelity cannot decrease under a common trace-preserving quantum channel, so every visible segment distance is a lower bound on the corresponding full distance.

In Bloch coordinates $r$ put $s_r=\sqrt{1-|r|^2}$ and $\tilde r=(r,s_r)$. For two-dimensional density matrices
$$
 f^2=\mathrm{tr}(\rho\sigma)+2\sqrt{\det\rho\det\sigma}
 =\frac{1+\tilde r\cdot\tilde u}{2}.
$$
The first equality follows by squaring the sum of two singular values. Thus the angle is half the spherical distance on a hemisphere in four real coordinates. This [established metric](mixedturn-protocol.md) permits mixed shortest paths. The fourth coordinate describes purity. It is no extra direction for light in spacetime.

## Replacing two mixed stops exactly

Let $r_1,r_2$ be the visible Bloch vectors and $s_i=s_{r_i}$. In the case $s_1s_2>0$, choose a unit equatorial vector $v$ perpendicular to $r_1/s_1-r_2/s_2$. There is always such a direction in the two-dimensional equatorial plane. Write $h=r_1\cdot v/s_1=r_2\cdot v/s_2$. The equation $t^2+2ht=1$ has roots $t_-<0<t_+$. Choose the latter with probability $-t_-/(t_+-t_-)$, giving $\mathbb E t=0$. On each of those two histories put

$$
 R_i=r_i+s_i t v .
$$

Both $R_i$ are unit vectors by the quadratic. Both preserve the polar coordinate and $\mathbb E R_i=r_i$. Also
$$
 R_1\cdot R_2=r_1\cdot r_2+s_1s_2=\tilde r_1\cdot\tilde r_2.
$$
Join the pole, the two chosen points and the other pole by shortest arcs. All three pure segment lengths agree with the visible Bures distances. Every measurement linear in the individual density matrices is reproduced, including both arm populations. This construction does not reproduce an arbitrary intervening instrument or a joint state with a partner.

If only one state is mixed, choose $v$ perpendicular to the **pure** vector as well as the polar axis, use the mixed state's $h$ and leave the pure state unchanged. With two pure states nothing is needed. The first numerical version left $v$ arbitrary in the one-pure case. It missed a segment by $\pi/12$ for the center and a pure equatorial stop. Enforcing the extra perpendicularity fixed it.

Since the three distances sum to at most the original length, the [sharp score bound](longerturn.md) applies unchanged. Pure states still attain equality. The result applies to a visible Bures length budget or a budget on full pure length with a fixed reduction. Only in the latter unitary setting does the full energy-uncertainty identity apply directly. The shortest limit also follows at any number of stops by observing that a hemisphere meridian has transverse projection given by a single sine scaled by a constant at most one.

## Why the same construction can fail at three stops

Let the three strictly mixed vectors be $r_1=(a,0,0),r_2=0,r_3=(0,a,0)$ with $0<a<1$. Suppose a random pure history preserved their means and used no more than each of the four given Bures segment distances on each launch. Then
$$
 \mathbb E[(R_i-r_i)\cdot(R_{i+1}-r_{i+1})]\ge s_i s_{i+1}.
$$
But $\mathbb E|R_i-r_i|^2=s_i^2$, so Cauchy–Schwarz forces equality and a common centered random vector $V=(R_i-r_i)/s_i$ on all three stops. The polar endpoint caps give $R_{1z}\ge0$ and $R_{3z}\le0$, both zero in mean, hence $V_z=0$. At the center $|V|=1$. Unit norm at the other stops then forces $V_x=V_y=0$. This is impossible.

This counterexample concerns separate segment caps. It does not prove an increase in the minimum **mean total length**. A failure at exact equality also needs a stable measurement test before it becomes useful experimentally.

## Instrument and checks

The linked script computes root fidelities by matrix square roots and singular values, checks the hemisphere independently, then propagates the replacement paths with Pauli generators. It covers 128 irregular pairs, degenerate cases and 72 random pure paths on a two-by-three system before and after tracing out the second factor. The worst tabulated segment discrepancy is below $3.0\times10^{-8}$ at coincident mixed points, where inverse cosine is sensitive. Mean vector errors are below $10^{-9}$. The triple table tests the rank obstruction for three strictly mixed equatorial points with a center stop. The tests use seed 75012.

For the registered loss audit let a pure wave pause on the equator at azimuth zero. The two analyzer means are each .5. At either setting the positive probability .75 stays fixed but the recorded negative probability falls from .25 to .1875. Keeping only surviving signs turns the apparent positive probability into .8. With 8,192 independent launches per analyzer and the [75J](freeazimuth.md) all-launch threshold 1.07008, the correct test never rejected in 20,000 simulations. Applying that same threshold incorrectly to selected outcomes rejected every time. Keep all timestamps and missed flags, calibrate the .003 positive-probability bias per setting including false positives, and count every launch. Counting losses as zero successes makes this upper-bound test conservative for pure erasures. Its one-sided error budget is .001 under the stated readout model.

**Decision.** Unknown purity need not weaken the two-stop result. A time-dependent decoding channel can manufacture arbitrary apparent motion even from a stationary input. The three-stop obstruction deserves a quantitative test under independent segment speed caps.
