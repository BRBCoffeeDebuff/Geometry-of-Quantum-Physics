# 69V · What two paths can keep hidden

[Index](README.md) · [Prior work and test design](armtags-protocol.md) · [Program](armtags.py) · [Data](armtags-data.csv) · [Checks](armtags-checks.csv) · [Directions](armtags-directions.csv) · [Control](armtags-control.csv) · [Trials](armtags-trials.csv) · [Replay](README.md#replay)

**Even an ideal interference scan can leave a large ambiguity.** Imagine all directions light the same lamp with 80% efficiency. Mix the light from two paths just before reading that lamp. When both directions match, the bright port reports on 62% of launches. With [the weighted pairs](skydraw.md) it reports on 50.67%. How much of the response can a fixed linear coupling to the electric field explain?

Anything from **40% to 85%** of the mean squared amplitude, even if you also know every pair count and path phase in the example below. The lamp hides which internal modes carried the light. Two arms can agree on their shared part and differ on the rest.

![The 40 and 85 percent implementations give coincident curves. A second measurement constrains the range](armtags.png)

## Two measurements

Use the [69U apparatus](skydraw.md), preserving coherence between paths until the final balanced mixer. Include all discarded modes in the two success amplitudes $f(n),g(m)$, with a common purification for any shared randomness. Each map is stable and depends only on its own direction. It acquires the phase of the corresponding circular input $u$. There is one input direction per arm. A single success space includes possible orthogonal arm labels. At relative phase $\phi$ the unconditional bright and dark rates are $\|f\pm e^{i\phi}g\|^2/4$. The rest is failure. This is ordinary interference of waves or quantum amplitudes followed by tracing over modes.

Use uniform directional averages for the function inner product and let $G=(\|f\|^2+\|g\|^2)/2>0$ in this norm. Measure G from total reports, keeping every launch. Projection onto fixed electric responses is $Pf(n)=3(\mathbb E f u^\dagger)u(n)$ by $\mathbb E uu^\dagger=I/3$. Define
$$
p=\frac{\|Pf\|^2+\|Pg\|^2}{2G},\qquad
d=\frac{\Re\langle f,g\rangle}{G},\qquad
k=\frac{\Re\langle Pf,Pg\rangle}{G}.
$$
Use separate best fits for the arms. Same-direction bright probability is $D=G(1+d)/2$. For independent directions put $c=u(n)^\dagger u(m)$. Multiply the sampling density by $2|c|$ and use relative phasor $\bar c/|c|$. The antipodal exception has zero weight. Uniform marginals preserve G. In the cross term the product becomes $2\bar c$, giving $2\Re\langle Pf,Pg\rangle/3$ before the mixer factor of one half. Thus
$$
W=G(1/2+k/3),\qquad \boxed{|k|\le p\le 1-|d-k|}.
$$
Indeed $d-k$ is the cross term on the orthogonal complement divided by G. Twice each absolute cross term is bounded by the corresponding sum of squared norms. With an extra quadrature use complex overlaps and their moduli instead. Real data alone give width at most $1-|d|$. Perfect agreement $d=1$ forces the two maps equal almost everywhere. A tag of fixed real overlap r multiplying an otherwise identical response gives $d=r,k=rp$. Dividing k by d fails for sector-dependent tags.

## Why more opposite-arm pairs can still fail

Write $T=(nu^t+un^t)/\sqrt2$. Its norm is one and $\mathbb E T u^\dagger=0$. In the circular projector the real part is even under direction reversal and the imaginary part is a cross product. Averaging the latter with n gives an antisymmetric tensor that cancels on symmetrizing. For any p in the interval choose
$$
 f=\sqrt G(\sqrt p\,u\otimes a\ \oplus\sqrt{1-p}\,T\otimes b),\qquad
 g=\sqrt G(\sqrt p\,u\otimes a'\ \oplus\sqrt{1-p}\,T\otimes b').
$$
Use unit tags of overlaps $k/p$ and $(d-k)/(1-p)$ respectively. Omit a zero block. Then every cross kernel equals
$$
G\{k\,u(n)^\dagger u(m)+(d-k)\langle T(n),T(m)\rangle\}.
$$
The single-path gains are constant. Hence the complete reduced path matrix agrees for the whole family, including the example $k=.4,d=.55$. This proves sharpness given G, D and W. Other data such as separate unequal gains, visible internal labels or coherent comparisons *within* one arm can constrain more.

A **common** direction tag can also matter. Take both maps equal to $u\otimes(\sqrt{1-r}\oplus\sqrt r\,n)$ at unit gain. Visible polarization remains exactly u. Joint $p=1-r/2$ since the mean cosine under weight $(1+\cos\beta)^2$ is $1/2$. The same-direction contrast is one. Conversely an orthogonal arm tag can erase both fringes with $p=1$. Switching to that tag only on same-direction launches would give $d=0,k=1$, impossible for stable maps. The control must use the same apparatus.

## Checks and reach

The [simulation](armtags.py) traces out modes explicitly and independently sums intensities. Six- and sixteen-node quadratures agree within $10^{-9}$. Across 900 random angles and phases the largest report difference in the equivalent family is below $7\times10^{-16}$. Independent directional samples of 50,000 per case agree within one standard error. These checks use seed 69022. Neither the grids nor the samples are measurements.

With $G=.8$ the [registered](armtags-protocol.md) score has probability $.4D+.6(1-W)=.52+.16(d-k)$. At $p\ge .95$ this is at most .528. Matched $p=.70$ gives .568. Reject the former at 5,480 scores in 10,000 independent launches. Allowing .0015 aggregate bias gives respective false rejection and miss bounds .000109 and .000093. Calibrate G with single-arm references, phase with direct bypasses, and direction sampling and dark reports separately. Check drift and distinguishable loss in interleaved controls. If the bias or stability checks fail, suspend inference.

The interval replaces a point estimate when the arms differ. It constrains the joint response including hidden records. It counts neither the number of copies of a record nor its lifetime. Ordinary coherent dynamics gives every example.
