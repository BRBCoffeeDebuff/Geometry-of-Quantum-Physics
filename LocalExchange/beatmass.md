# 70I · How much a rare fast beat can hide

[Index](README.md) · [Prior work and test design](beatmass-protocol.md) · [Program](beatmass.py) · [Data](beatmass-data.csv) · [Angular checks](beatmass-grid.csv) · [Random laws](beatmass-random.csv) · [Aliases](beatmass-alias.csv) · [Trials](beatmass-trials.csv) · [Replay](README.md#replay)

**A faint line can be easy to miss and still ruin an inferred speed.** Imagine drawing two colors from a calibrated spectrum. Compare their frequency separation with the speed limit times the distance between their wave vectors. If very few pairs exceed that allowance and the wave changes almost as quickly as in [70H](fastlight.md), can we trust the straight line? Yes with calibrated bandwidths and isotropy. With no upper limit on frequencies a tiny extra line can make the error arbitrarily large, even while the short-delay test is exact.

![Probability of seeing a violation for two shells, and the growing squared error of exact delay aliases with decreasing out-of-cone mass](beatmass.png)

## What a pair can tell us

In three spatial dimensions take the centered jointly isotropic spectral probability law of [70G](roundwave.md). For independent draws set $X=c|k|,Y=\omega,U=|X-X'|,Z=|Y-Y'|,S=c|k-k'|$. The fraction $P=\Pr(Z>S)$ belongs to the difference spectrum, the Fourier measure of the full squared match. It can also be estimated separately with a calibrated joint spectrometer, provided it samples the postulated law without selection. An arbitrary optical spectrum need not be that of a given projector orbit.

Given the two radii and frequencies, relative angle has cosine uniform on $[-1,1]$ for nonzero radii. Thus $S^2$ is uniform from $U^2$ to $U^2+4XX'$, with a point mass in the zero width case. For example at $X=2,X'=3,Z=2$, one eighth of pairs fail. Write $A=U^2-Z^2$ and $A_\pm=\max(\pm A,0)$. The conditional violation probability is
$$
 h=\min(1,A_-/(4XX'))
$$
for positive radii, and $1_{\{A_->0\}}$ otherwise. In particular zero P implies the exact radial constraint almost surely. The condition tests a beat pattern, with no implied superluminal communication.

## Error estimate

Assume $X\le H$, range of X at most L and range of Y at most M. Take $0<\tau L<\pi$. Write $s=\operatorname{sinc}(\tau L)$ and $\epsilon=K(0,\tau)-K_*(\tau)$ using the same radial marginal as in [70H](fastlight.md). With $G=\max(4H^2,M^2)$, $A_-\le Gh$. The derivative bound in 70H gives a lower bound $\tau^2s A_+/2$ for the contribution from pairs with $Z\le U$. For other pairs use the global absolute derivative bound $\tau^2/2$. Consequently
$$
 EA_-\le GP,\qquad EA_+\le (2\epsilon/\tau^2+GP)/s.
$$
Negative excess is allowed. Applying the same double centering to the signed A gives, for the best fit $B=\min_{b,\pm} E(Y-b\mp X)^2$,
$$
 B(\operatorname{Var} X+\operatorname{Var} Y+2|\operatorname{Cov}(X,Y)|)
 \le EA^2/2\le J=\frac{L^2(2\epsilon/\tau^2+GP)/s+M^2GP}{2}.
$$
Thus $B\le\sqrt{J}$, improved to $J/\operatorname{Var} X$ when smaller and defined. J has units of angular frequency to the fourth power. The guarantee can be loose. Use simultaneous upper limits on P and excess, with independent bandwidth and radial calibration. A negative upper J would contradict the assumptions or intervals. If the actual law is within total variation $\delta$ of its rotational average, the radial and temporal terms are unchanged and a union bound on two coupled draws permits replacing P by $P+2\delta$. Such a bound on anisotropy itself requires evidence.

## Deliberate failure

In the three-shell example, split weight $1/m$ off the frequency 2 at radius 2 and move that part to frequency $2+8m$, integer $m\ge4$. At $\pi/4$ the delay phase is unchanged. Exactly the pairs containing the new component once fail. Hence $P=2(1-1/m)/m$ tends to zero. The added frequency shift has zero covariance with radius since it only occurs at the mean radius. Its variance is $64(m-1)$, exactly the best squared error. No uniform rms conclusion follows without tail information. Also [directional spectra](fastlight-controls.csv) can defeat the argument and a tolerance of .021 on the three shells hides a 1% change of slope.

## Instrument and verdict

In the [registered test](beatmass-protocol.md) the straight line gives P zero. Changing the outer frequency from 3 to 4 gives $P=1/12$. Use a calibrated spectrometer on disjoint independent pairs and retain missed pairs in the denominator. At gain .85 and absolute error .004 the worst rates are .004 and .066833. Reject at 18 or more flags in 600 pairs. Exact false alarm and miss probabilities are at most $9.32\times10^{-11}$ and $2.02\times10^{-5}$ for this pair of designs. Separately calibrate angular and frequency resolution near the boundary, acceptance and source drift. The count tests that specific spectral comparison. It does not supply all the bounds needed for J.

The [simulation](beatmass.py), seed 70009, checks the formula with angular grids from 40 to 4,000 points and independent random three-dimensional directions up to 400,000 pairs per case. Algebraic tests on 1,200 random spectra use $10^{-9}$ tolerance. Sampling checks use five standard errors. The tests include zero radius, a frequency split and a missing speed allowance. Known classical beams and one-excitation states with these spectral weights predict the same ideal independent draws. No laboratory observations or new quantum effects.
