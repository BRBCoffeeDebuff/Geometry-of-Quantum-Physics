# 65N · One fast reading predicts a second pulse

[Index](README.md) · [Prior work and test design](otherpulse-protocol.md) · [Program](otherpulse.py) · [Data](otherpulse-data.csv) · [Mesh](otherpulse-mesh.csv) · [Networks](otherpulse-random.csv) · [Trials](otherpulse-trials.csv) · [Replay](README.md#replay)

A sorter sends 80% to one exit on one half of the spectrum and 20% there on the other. On the growing pulse of [65M](thresholdlag.md), it also gets **80% of the whole pulse out by cutoff**. That is the fastest allowed by those calibrations.

Now make the rise twice as fast. The early fraction has to be **80% again**. Here knowing one time measurement predicts another. It even fixes the shapes of the waves at the separate exits up to a fixed orientation and phase at each one.

If the first fraction is .7984 instead, the guarantee for the second broad pulse is still useful, about .773 to .824. But with a long, narrow pulse we can be almost completely wrong.

![Prediction interval for twice the growth rate, and an invisible phase change that can suppress the early fraction of a narrow pulse.](otherpulse.png)

## Prediction without fitting a phase

Use the [65M network and Fourier convention](thresholdlag.md). The probe indexed by $z=x+iy$ grows as $e^{yt}$ with detuning $x$ up to cutoff. Write $C(z)=\sum_j\|F_j(z)\|^2$ for the total early fraction across all groups. Use $i$ as the calibration point in reciprocal units, and let $\mu(dw)=dw/[\pi(1+w^2)]$.

Take any finite partition of the boundary frequencies and positive measured averages $p_{jb}$ of $\|F_j\|^2$ under $\mu$ in each bin $b$ of nonzero measure. A zero average makes that group identically zero by boundary uniqueness, so discard only such groups. Let $G_j$ be the scalar outer filter whose boundary squared modulus on $b$ is the constant $p_{jb}$ and whose value at $i$ is positive. This is a prediction built from the averages. Define
$$
 s_j=|G_j(i)|^2=\prod_b p_{jb}^{\mu(b)},\qquad B=\sum_j s_j.
$$
Then $B$ is the early ceiling. The key objects are the **ratios** $H_j=F_j/G_j$, analytic and bounded because the piecewise positive magnitudes are bounded away from zero. On mapping the upper half-plane to the unit disk by $\zeta=(1+iz)/(1-iz)$, the point $i$ becomes zero and $\mu$ becomes uniform measure. Write $H_j=\sum_{n\ge0}a_{jn}\zeta^n$ with vector coefficients. By the very definition of a bin average and Parseval,
$$
 \sum_{n\ge0}\|a_{jn}\|^2
 =\sum_b\int_b\frac{\|F_j(w)\|^2}{p_{jb}}\,d\mu=1,\qquad
 \boxed{B-C(i)=\sum_j s_j\sum_{n\ge1}\|a_{jn}\|^2.} \tag{1}
$$
This exact sum of squares needs no pointwise closeness of the measured spectrum to the bin averages. It applies to nonminimum-phase devices and to hidden mode directions.

* When the deficit is zero, $F_j=G_j v_j$ with a **constant** unit vector $v_j$. Conversely these devices attain the ceiling. This fixes all separate group time distributions for every input. The vectors can differ by arbitrary phases. For instance, at calibration the two symmetric groups have equal early amplitudes in magnitude. Recombine scalar exits on an equal mixer. Choosing the unknown relative phase zero or $\pi$ sends all of the early part into opposite outputs. A phase standard for recombination is additional data.
* For a small deficit, let $v_j$ point along $a_{j0}$ (arbitrary if zero). The $\mu$-weighted squared distance of $H_j$ to $v_j$ is $2(1-\|a_{j0}\|)\le2(1-\|a_{j0}\|^2)$. Thus if the normalized test spectrum has density at most $K$ times $\mu$, the sum of squared output amplitude errors, integrated over the whole time axis, is at most $2K(B-C(i))/\min_j s_j$. We used $|G_j|\le1$ and Plancherel. Cauchy–Schwarz bounds total variation of normalized time and group intensities by the square root of this bound. With fixed calibrations the errors tend to zero for each fixed normalized pulse, by first truncating its density relative to $\mu$ and bounding squared amplitude error on the rest by four times its tail probability. There is no uniform guarantee when the pulse changes to concentrate in a narrowing band.

### A sharper bound for the second reading

Use just the positive and negative halves. Every centered probe $iy$ gives each half weight $1/2$, so $|G_j(iy)|^2=s_j$. At $2i$ the disk radius is $1/3$. Subtract the constant terms in the vector with components $\sqrt{s_j}H_j$, apply Cauchy–Schwarz to the remaining powers and take the reverse triangle inequality. Since $\sum_{n\ge1}(1/3)^{2n}=1/8$,
$$
 \boxed{|\sqrt{C(2i)}-\sqrt{C(i)}|\le\sqrt{(B-C(i))/8}.} \tag{2}
$$
For other rates replace $1/8$ by $(y-1)^2/(4y)$. There is no claim of the sharpest possible interval at positive deficit. For the binary calibration $l=.2,h=.8$ the ceiling $\sqrt{lh}+\sqrt{(1-l)(1-h)}$ is .8.

### A hidden phase can still matter

Multiply the entire attaining column of 65M by
$$
 A_d(z)=\frac{z-1-id}{z-1+id},\qquad d>0.
$$
It is causal and has modulus one on the real axis. Thus it changes **none** of the measured spectral weights, even if we know them at every frequency. At the first probe, the early fraction is multiplied by $[1+(1-d)^2]/[1+(1+d)^2]$, tending to one. At $1+id$ the early fraction vanishes exactly. The original column's fraction tends to one there. For $d=.001$ the computed fractions at the calibration, doubled rate and narrow probe are .798402, .798721 and zero. The reference narrow fraction is .999735. The narrow pulse requires a duration of order $1/d$ and is not an otherwise identical trial. This counterexample explains why a test confined to one bandwidth cannot certify all delays.

## Independent checks and proposed rejection

Run **python3 -B otherpulse.py**, seed 65014. [Fourier projection](otherpulse-mesh.csv) at 131,072 modes recovers the two analytic early fractions within $1.6\times10^{-6}$ across six widths. For [128 independent networks](otherpulse-random.csv) the program cascades three unitary mixers with different causal phase factors on four paths, groups the outputs in pairs, integrates the calibration weights numerically and separately evaluates both complex-frequency responses. No violation of (2) to $10^{-9}$. The bound follows from (1), independently of these tests.

Interleave 100,000 independent trials for each spectral half, the first growing pulse and the doubled rate. Freeze the lower prediction before examining the last outcomes. Bound bias in each family by .003, allowing for finite rise time, detuning coverage, rounding, time base, inventory of exits, misses, multiple counts, drift and reset. Use .01 sampling error per fraction. Include invalid readings in the least favorable direction. Apply the following lower check with margin .013.

1. Take $B_+$ to be the largest overlap of the two calibration intervals, each expanded by the margin and clipped to $[0,1]$. Use one if they intersect. Otherwise use their nearest endpoints.
2. Take $a$ equal to the first observed early fraction minus the margin, clipped below at zero. Use the lower prediction $L=(\max(0,\sqrt a-\sqrt{\max(0,B_+-a)/8}))^2$. If the calibration itself is inconsistent, flag it separately.
3. Reject for observed doubled-rate fraction plus the margin below $L$. Allowing both sides of all four estimates gives sampling risk at most $8e^{-20}$ plus calibration risk by Hoeffding and a union bound.

For a broken control apply $(z-2i)/(z+2i)$ only on the last preparation. It keeps all spectral intensities and gives zero early output on that pulse. Even with two margins against each nominal probability, $B_+\le .836479$, $a\ge .774$ and $L>.626$, so the same bound controls missed rejection. The [synthetic outcomes](otherpulse-trials.csv) give $L=.67449$ and .80038 observed on the fixed network, against $L=.67643$ and zero for the switch.

The one-excitation result and the classical intensity result agree. The geometry replaces unmeasured phases by measured powers and one timing check at an extremum. It adds a restriction to causal stationary networks, and no law yet requires a real detector to attain that extremum. Whether the fast rule even makes sense independently of the chosen exit basis is the next test.
