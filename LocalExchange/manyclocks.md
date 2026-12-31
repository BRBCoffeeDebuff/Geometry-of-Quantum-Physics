# 68J · How many clocks can hide a turn?

[Index](README.md) · [Prior work and test design](manyclocks-protocol.md) · [Program](manyclocks.py) · [Data](manyclocks-data.csv) · [Rank](manyclocks-rank.csv) · [Trials](manyclocks-trials.csv) · [Replay](README.md#replay)

**A whole turn for one clock and none for another average to half a turn.** Halfway through a steady rotation the two point in opposite directions. If the instrument weights both equally, the interference disappears. Can a larger collection hide the disagreement?

Yes, if some components can run arbitrarily fast. Give one out of 128 clocks 64 turns and leave the others still. The average is again half a turn. The visibility stays above .984, and at 65 equally spaced settings including both endpoints it looks perfect. With an independent limit on how differently the clocks move, a loss of visibility becomes unavoidable **even if we do not know how many there are**.

![One component winding more rapidly among more channels, and a full turn missed between settings](manyclocks.png)

## What the comparison requires

Sweep the area fraction $t$ of [68I](twocaps.md) from zero to one. Connect each latitude to a common base by going out and back along a meridian. A smooth unitary connection on an internal bundle gives a continuous family of return matrices with identity at both collapsed loops, in one fixed reference frame. The proof needs only an absolutely continuous $U:[0,1]\to U(r)$ with $U(0)=U(1)=I$ and finite cost below. This covers more programs than a specified optical Hamiltonian.

The ideal instrument measures $F(t)=\mathrm{tr}(U(t))/r$, visibility $V=|F|$. Standard quantum control interference with input $I/r$ gives exactly this. So does a classical average of phase-sensitive overlaps on an orthonormal input basis with equal weights. A single unitary scalar has $V=1$. Lost intensity, unequal weights and uncontrolled phases can each invalidate the comparison.

Define the Hermitian generator in turns per unit area fraction, its mean and the integrated rate variance
$$
 H=\frac{U^\dagger U'}{2\pi i},\qquad h=\frac{\mathrm{tr}H}{r},\qquad
 K=\int_0^1\sigma^2\,dt,\qquad \sigma^2=\frac{\mathrm{tr}[(H-hI)^2]}{r}.
$$
Here the trace in the last formula acts on the squared matrix. $K$ changes under reparametrization. It is not energy in joules. A common phase changes $h$ but leaves $K$ unchanged. The mean turn $\nu=\int h$ is the winding of $\det U$ divided by $r$, by logarithmic differentiation. For a bundle the determinant transports by the trace connection, so integrating its curvature over these caps gives that same signed winding in turns. Only an extra physical identification connects $\nu$ to action in chosen units. Write $d=\mathrm{dist}(\nu,\mathbb Z)$. Changing the reference by a closed common phase changes $\nu$ by an integer.

## A dimension-independent obstruction

Use normalized matrix inner product $\langle A,B\rangle=\mathrm{tr}(A^\dagger B)/r$. Then $F=\langle I,U\rangle$ and $U'-2\pi i hU$ is perpendicular to $U$ with norm $2\pi\sigma$. Project $I$ on the perpendicular space. Cauchy–Schwarz gives the [standard overlap inequality](manyclocks-protocol.md)
$$
 |F'-2\pi i hF|\le2\pi\sigma\sqrt{1-V^2}.
$$
If $F$ never vanishes, unwrap its phase in turns $f$. Since $F(0)=F(1)=1$, its change is an integer. Consequently
$$
 d\le \left|\int_0^1(h-f')\,dt\right|
 \le \sqrt{K}\left[\int_0^1(V^{-2}-1)\,dt\right]^{1/2}.
$$
For $K>0$ this forces some $\alpha=\arccos V$ to reach at least $\arctan(d/\sqrt K)$. A zero of $F$ already suffices. At $K=0$ the generator is scalar almost everywhere, so $d=0$.

For a grid of $M$ equal intervals the maximum sampled angle satisfies
$$
 \max_j\alpha(j/M)\ \ge\
 \left[\arctan(d/\sqrt K)-\pi\sqrt{K/M}\right]_+ .
$$
Indeed $\alpha$ is projective distance to the initial ray in matrix space. Its change along a segment is bounded by $2\pi\int\sigma$, including at zeros and unit visibility, by removing the common phase and bounding distance by path length. If the peak exceeds both neighboring samples by at least $b$, the two segments together require length at least $2b$. Cauchy–Schwarz on their combined interval gives $2b\le2\pi\sqrt{K/M}$. This conservative bound need not be sharp.

For fixed $r$ a stronger **known** ceiling at some unspecified point is $1-2/r$ when $d>0$, see [Khoury et al.](manyclocks-protocol.md). A short proof uses continuously lifted eigenphases along the interval starting at zero. Such labels exist by taking local Hermitian logs across cuts avoiding the finite spectrum, sorting real eigenvalues on each patch and matching at joins. Final labels are integers summing to $r\nu$, so two have different values. They must differ by a half turn somewhere. Their contributions cancel. An equal pure superposition of those two eigenvectors has zero overlap, if those modes are accessible. Neither argument tells the instrument where to look without more information.

## Calibration and failure cases

With $d\ge.49$, $K\le.30$, $M=64$ there is a sampled visibility at most .870421. This needs independent certification of the mean turn and the full derivative budget, for example from known generator bounds in a programmed array, including unobserved intervals. No coarse fit to the same trace data certifies either. Equal weighting needs a known complete input mixture or independent symmetry justification. The mathematical dimension independence does not remove this practical burden.

For an aligned unit reference choose the signed quadrature at each setting before the test. Require absolute bias at most .015, including alignment, loss, weight error and unresolved outcomes scored zero. Use 8,000 independent bounded readings in $[-1,1]$ at each of 65 settings. Reject the fractional family if **all** sample means exceed .93. One bad setting suffices to bound false rejection by $\exp[-4000(.93-.870421-.015)^2]<.000354$. Under a perfectly aligned unit fringe the union bound gives miss at most $65\exp[-4000(.985-.93)^2]<.000362$. The 520,000 readings exclude calibration. Low fringe alone is inconclusive. This is a proposed comparison within standard coherent transport.

* A single phase $2\pi m t$ in $r=2m$ channels gives $K=(r-1)/4$ and minimum $1-2/r$. Assigning the moving phase only .001 weight gives minimum .998 even with two channels.
* Replace $t$ by $3s^2-2s^3$ with $s=\min(t/w,1)$. The cost multiplies by $6/(5w)$. At $r=2,w=1/64$ the true minimum is zero and **all** grid samples have visibility one. The cost is 19.2. The scan rejects this out-of-class device. An alias persists even for smooth paths by using a smooth step supported inside the interval.
* Use $U=I+(e^{2\pi it}-1)vv^\dagger$ with $v=(\cos x,i\sin x)$, $x=b\sin(2\pi t)$. The trace is unchanged as $b$ varies. Differentiating the projector adds $2(1-\cos(2\pi t))b^2\cos^2(2\pi t)$ to the instantaneous variance, giving $K=1/4+b^2$. **Even knowing the entire trace does not upper-bound the cost.**

[Matrix increments](manyclocks-data.csv) projected off the current unitary reproduce the analytic costs to relative error below .00079 on 16,384 intervals, with more than twelvefold improvement on the last fourfold refinement. The check includes reversal and a random common basis change at $10^{-9}$. [Binary trials](manyclocks-trials.csv), seed 68010, separately test the quadratures. The different samples in the plot are settings, not independent measurement trials.

**Decision.** Finite dimension by itself gives a weak safeguard. Bounds on variation do real work, and unknown instrumentation can invalidate them. The scan is expensive. Test whether the half-area loop alone suffices near the least possible cost.
