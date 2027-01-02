# A finite sum with no continuous-time generator

[Reader](stepfringe.md) · [Checks](stepfringe-check.md) · [Literature and protocol](stepfringe-protocol.md)

Let $K\ge4$ be even, $n\ge1$ an integer, $N=nK$, $\delta=2\pi/K$. Prepare a row distribution $\mu$, repeat the **same** stochastic $d\times d$ matrix $P$, then read a real vector $|b_j|\le1$. Put

$$
S=\frac1N\sum_{j=0}^{N-1}e^{-ij\delta}\mu P^j b.
$$

For $d<K$,

$$
|S|\le
\min\left\{\frac2{K\sin(\pi/K)},
\frac{2}{2\pi n\cos(\pi/K)}
\left[1+\frac{2d}{\pi^2(1-d/K)^2}+\frac{2\delta}{\sin(\pi/K)}\right]\right\}.
$$

This is a sufficient upper bound. No claim of sharpness. At fixed $d,n$ the second term tends to the second polygon estimate in [53X](delaypolygon-proof.md).

## Proof

Write $v=\sum_{j=0}^{N-1}e^{-ij\delta}P^j b$. Direct shifting gives $Pv=e^{i\delta}(v+c)$ where $c=P^Nb-b$ is real with $|c_j|\le a=2$. As before let $h(\theta)=\max_j\Re(e^{-i\theta}v_j)$ with maximum $M$ and minimum $m$. Project the convex combination $(Pv)_j$ along angle $\theta+\delta$, taking $j$ active at $\theta$. Thus

$$
F(\theta)=h(\theta+\delta)-h(\theta)+a|\cos\theta|\ge0,\qquad
\int_0^{2\pi}F\,d\theta=4a.
$$

For even $K$ the sum of absolute cosines over any rotated grid is at most $2/\sin(\pi/K)$. Indeed the nonnegative terms form a consecutive half-grid up to zeros, their vector sum has length $1/\sin(\pi/K)$ by the geometric series, and opposite points pair. This proves the first bound by projecting onto the direction of $S$.

To control $M$, take any minimum direction. Go back an integer number of steps, at most $K-1$, to within $\delta/2$ of a maximum direction. There the longest dot alone projects to at least $M\cos(\delta/2)$. Summing the inequality for $F$ forward shows

$$
M\cos(\delta/2)\le m+2a/\sin(\pi/K).
$$

If $m\le0$ this already suffices. Otherwise the origin lies in the interior and the polygon has at most $d$ arcs of normal directions, of lengths $\ell_i$ summing to $2\pi$. On each keep the initial part of length $r_i=(\ell_i-\delta)_+$ so that the entire forward step stays within the same arc. There $h''=-h\le-m$. Hence $F'\le-m\delta+a$ almost everywhere on that part. Integrate backwards from its end, where $F\ge0$, then integrate over its length. The omitted portions contribute nonnegatively. For $m\delta>a$,

$$
4a\ge (m\delta-a)\sum_i r_i^2/2,\qquad
\sum_i r_i^2\ge(2\pi-d\delta)^2/d.
$$

This gives $m\delta\le a[1+2d/(\pi^2(1-d/K)^2)]$, true also if $m\delta\le a$. Substitute and use $|S|\le M/N$.

## When the number of labels catches up

For $d\ge K$ take a deterministic $K$-cycle, start at label zero and read $\cos(j\delta)$ at label $j$. This exactly reproduces the entire sampled curve, with score $1/2$ for $K\ge3$ and 1 for $K=2$. Extra labels need never be used. The score for two orthogonal optical components rotated by half the step angle follows from $\cos^2(j\delta/2)-\sin^2(j\delta/2)=\cos(j\delta)$. A two-arm phase delay before recombination gives the same difference. These are the conventional derivations.
