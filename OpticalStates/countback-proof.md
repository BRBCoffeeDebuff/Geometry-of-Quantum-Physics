# A bounded photon statistic and a lower limit on single occupation

[Reader](countback.md) · [Checks](countback-check.md) · [Literature and protocol](countback-protocol.md)

Use the trusted source boundary and [51F model](paidcurve-proof.md). Let $K$ be total received count before the encoder, $p_1=\Pr(K=1)$, $C=\mathbb E\min(K,3)$ and $P$ the all-launch sign score. Set
$$a=\sqrt2/\pi,\qquad c=\sqrt{22}/(6\pi),\qquad d=a-c>0.$$
The gains over chance for $K=0,1,2$ are bounded by $0,a,2c$ respectively, independently of the preliminary high-count result. At all $K\ge3$ the gain is at most $1/2<3c$. Thus
$$P\le1/2+c C+d p_1.$$
A bound on $C$ is enough, even with unbounded true count. The line is tight for mixtures of optimal probes with counts 0, 1 and 2. A binary question recorded as missing counts as failure, which cannot increase the score.

### From a continuous to a physical angle list

Use $M=4096$ axes equally spaced modulo $\pi$ with both endpoints fair. Map a continuous uniform phase to its nearest grid endpoint. Rounding the disclosed axis can implement the discrete decoder with the corresponding relabeling at the wrap. The mean absolute displacement is $\pi/(4M)$. On each of the first two occupied sectors the generator has norm at most $K$, so the pure-vector norm change is at most $K|\Delta\theta|$ by integration. The trace distance has the same upper bound by purification. With a further bounded phase error .001, and no other encoder imperfections correlated with the requested sign,
$$P_{\rm grid}\le1/2+(c+\epsilon)C+d p_1,\qquad
\epsilon=.001+\pi/(4M).$$
For larger sectors the trivial cap already suffices. Real slider errors must be errors of this phase map, not an additional optical channel announcing the input. A leaked label permits perfect answers with vacuum. Coherence relative to an uncharged external phase standard also invalidates the sector proof.

### Monitoring the same boundary

Use independent stationary copies routed at random to a monitor or the scoring apparatus. Let $Z$ be detected count clipped at three. Under independent thinning with efficiency at least $\eta_0=.900$ across the entire mode space, $\mathbb E Z\ge\eta_0 C$. For a given incoming count use only the first $\min(K,3)$ photons to prove the inequality. Extra counts can only increase this monitor statistic. Missing monitors are recorded as three. Saturation must still distinguish 0, 1, 2 and at least 3 reliably. Unknown efficiency, correlated losses, detector recovery or an unmonitored path can invalidate the lower response bound.

With $L=2{,}000{,}000$ monitor shots, Hoeffding gives the one-sided upper limit
$$C\le\left(\bar Z+3\sqrt{\log(1/.005)/(2L)}\right)/\eta_0$$
except with probability .005. Require it to be at most 1.010. Under the null $p_1\le.80$ this gives the precomputed sign ceiling .9135853913. The score test and its calibration are detailed in [checks](countback-check.md).

### Can the monitor suffice by itself?

If dark counts and false extra detections are excluded and the monitor has common independent thinning at efficiency at least .90, the probability of detecting exactly one from $K\ge2$ is at most .18. The maximum occurs at two photons and .90 efficiency. Thus $p_1\ge(\Pr(Z=1)-.18)/.82$. For a .901 observed rate this would give about .879 before sampling uncertainty. Extra counts on vacuum can mimic singles, so the direct inference needs a dark bound. The sign test uses a one-sided monitor response and can tolerate additive overcounts for validity at the cost of power.
