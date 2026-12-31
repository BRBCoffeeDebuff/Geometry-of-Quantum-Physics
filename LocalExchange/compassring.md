# 69X · The eight directions a dipole must balance

[Index](README.md) · [Prior work and test design](compassring-protocol.md) · [Program](compassring.py) · [Data](compassring-data.csv) · [Eight directions](compassring-ring.csv) · [Checks](compassring-checks.csv) · [Trials](compassring-trials.csv) · [Replay](README.md#replay)

**The previous rejection can disappear in a perfectly ordinary optical instrument.** A dipole radiates only its transverse part toward an observer. Once that projection is included, 30% reversal can be a perfect fit. Even 80% is possible. The average alone misses a simpler diagnostic.

Take eight equally spaced directions around a great circle. For each, subtract reversed reports from same-hand reports per launch. Compare the four even positions to the four odd ones. For any collection of fixed electric dipoles those two sums agree. Two simulated devices have identical mean same-hand and reversed reports of .24 and .08 around the circle. Only the second device alternates between a difference of .32 and zero.

![Transverse projection raises the ceiling on fits. An electric and a mixed device give different angular patterns despite matching averages](compassring.png)

## How much the projection changes

Compare the raw matrix model of [69W](skyflip.md) with $y_h=(I-nn^t)A_hu(n)$, the forward electric dipole pattern, including every unresolved channel h. Absorb common factors into A. The fraction $p_T$ explained now uses least squares on these projected fields. Use uniform directions and let q be reversed power divided by total transmitted power after averaging. The three rows of the 69W triangle lose their middle entries. Renormalizing each surviving pair gives reversed fractions $0,0,6/7$. The last value is the familiar [reversal ratio](compassring-protocol.md) of six expressed as a fraction.

Every intermediate fraction is possible, and
$$
p_{T,\max}(q)=
\begin{cases}
1 & q\le 6/7,\\
(\sqrt{1-q}+\sqrt{6q})^2/7 & q>6/7 .
\end{cases}
$$
Split into two hands and maximize their summed square-root overlaps over the interval. Combine a scalar and a full symmetric traceless basis in orthogonal hidden labels for constant gains. Above the endpoint scale the two hands of the last basis separately to meet the observed fractions, attaining the overlap as in 69W. This proves sharpness among arbitrary transverse responses with the given mean ratio. A direction-dependent projection alone changes the answer.

## A cancellation that survives

Write $U=uu^\dagger=(I-nn^t+i[n]_\times)/2$ with $[n]_\times v=n\times v$ in our handedness convention. The two analyzers already annihilate n. Thus per launch
$$
H(n)=S(n)-R(n)=
\sum_h\operatorname{tr}[(U-\bar U)A_h U A_h^\dagger].
$$
The first bracket is linear in n, the middle U at most quadratic. H has degree at most three. On any great circle it contains only Fourier orders zero to three. Multiplying by $(-1)^j$ at the eight angles $j\pi/4$ and averaging gives zero, by the finite geometric sum. The fourth-order contributions of the two individual rates cancel. This is just the circular Stokes component, before normalizing by intensity.

**Countermodel.** Allow fields of the form
$$
(I-nn^t)(B+C)u/2+n\times i(B-C)u/2.
$$
In the same and opposite outputs this uses B and C respectively since $n\times u=-iu$. In one hidden mode take $B=C=.4I$. In another take $B=.8\,\mathrm{diag}(1,-1,0)$ and $C=.8(e_xe_y^t+e_ye_x^t)$. On the equator, direct multiplication gives $S=.16+.16\cos^2(2\phi)$ and $R=.16\sin^2(2\phi)$. Thus the alternating mean is .16. Replacing C by B in that second mode gives $R=.16\cos^2(2\phi)$ with unchanged S. Both also have identical full-sky means $S=.16+.64/15$, $R=.256$ by the matrix norms. The mixed response has success at most $.16+.16+.64=.96$ everywhere since the same-hand traceless expectation has magnitude at most .4. This example is an amplitude construction. It does not establish a passive scatterer satisfying a full optical theorem.

## Controls and scope

The [simulation](compassring.py) adds electric and cross-product fields before analysis. Seven hundred and fifty random electric tests on rotated circles give errors below $1.4\times10^{-16}$. Eight positions and denser cosine analyses agree for both devices. Two quadrature resolutions and complex least squares check the fit curve to $10^{-9}$. Reversing the assignment changes the sign. Normalizing H separately by each direction's detected total gives a spurious $-1/3$ in the eight-position electric case. Directional throughput $(1+.8\cos 4\phi)/1.8$ creates a spurious .07111 even without that error.

[Predeclared score](compassring-protocol.md) — choose one direction uniformly per independent launch. Score same hand at even positions or opposite at odd ones, using an independent fair bit for an absent report. The mean is one half plus half the alternating mean. Calibrate directional throughput by bypass, check the analyzer with both circular standards at all positions, monitor direction jitter and dark and multiple events, and keep every launch. With a .005 absolute score bias budget, reject the projected electric model at 1,620 or more scores out of 3,000. The worst risks are .0000672 for false rejection and .0000512 for missing the aligned mixed example. Seed 69024, 50,000 simulated batches. A differently oriented fourth harmonic can be missed. Additional scans require a new error allocation.

**Decision.** Withdraw the raw 30% test as a discriminator of unusual optics. Keep the eight-direction check for the *specified* fixed electric model. Magnetic radiation, additional multipoles, angular filtering or calibration drift remain conventional alternatives. No extra assumption about light shortening a spacetime path was needed.
