# 70O · A single quarter turn constrains shorter waves

[Index](README.md) · [Prior work and test design](onequarter-protocol.md) · [Program](onequarter.py) · [Data](onequarter-data.csv) · [Limits](onequarter-limits.csv) · [Random spectra](onequarter-random.csv) · [Controls](onequarter-controls.csv) · [Trials](onequarter-trials.csv) · [Replay](README.md#replay)

**Listen to one standing wave for a quarter of a period.** Use the measured speed of the signal front to predict when the wave should first have zero projection on its starting displacement. In a local system with a stationary uniform mode and positive spectral weights, hitting zero then forces the same straight frequency law for every wavelength along that direction. A nearly zero reading bounds the error uniformly for shorter waves.

The long waves are more delicate. In the picture, an auxiliary oscillator becomes softer from one curve to the next. Its influence disappears at the chosen wavelength but persists at wavelengths much longer than that. The calculation concerns the signed real amplitude. Measuring only a count in a threshold detector does not supply it.

![Coupled fields can agree at the calibration while long waves remain slow. The right panel compares the high frequency bound with errors outside its range](onequarter.png)

## From one finite reading to all wave numbers

Assume the even normalized cosine response and spatial cone of [70N](fullspeed.md). Replace its long-wave assumption by $C_t(0)=1$ for all t. This is a physical condition on a uniform disturbance. For example an exact symmetry under constant field shifts can supply it. Let
$$
 s_k=\frac{\pi}{2c|k|},\quad E_k=C_{s_k}(k),\quad
 k_*>0,\quad T=s_{k_*},\quad \epsilon=E_{k_*}.
$$
The result for the visible conditional probability measure $\nu_k$ at every nonzero k is
$$
 0\le E_k,\qquad
 \int\left(\frac{\omega}{c|k|}-1\right)^2d\nu_k
 \le \frac{4\lceil k_*/|k|\rceil^2}{3(1-\pi/4)(1-1/\pi^2)}\,\epsilon .
$$
Thus **exactly zero at one point suffices**, and for $|k|\ge k_*$ the factor is at most 6.914. No upper frequency cutoff and no analytic dispersion branch are required. Exact spatial support, stationarity of the uniform mode and spectral positivity are substantial conditions. Other directions need their own argument.

## Proof in four steps

**1. Cone support bounds the temporal moment.** At any fixed time the [positive interpolation formula](fullspeed.md) applies since the uniform mode is stationary. For $0<c|k|t<\pi$ it gives $C_t(k)\ge\cos(ckt)$. Fatou's lemma as t decreases to zero, applied to $2(1-\cos(t\omega))/t^2$, gives
$$
 \int\omega^2d\nu_k\le c^2 k^2.
$$
This bound follows from locality of the actual response and the uniform mode. It was not a separate measured frequency variance.

**2. A quarter-period amplitude measures spatial curvature.** Define $D_t=1+C_t''(0)/(ct)^2$, differentiating in k. In the interpolation formula put $z=1/2$. At the corresponding k this gives
$$
 E_k=\frac1\pi\sum_{n\ge1}\frac{d_n}{n^2-1/4},
 \qquad \frac{\pi}{4}D_{s_k}\le E_k\le\frac{\pi}{3}D_{s_k},
$$
by comparing with $D_t=4\sum d_n/(\pi^2 n^2)$. The coefficients are nonnegative and depend on t.

**3. Compare different times.** For a small nonzero wave number q set $W=(\omega/(c|q|))^2$ under $\nu_q$ and $L(u)=1-\operatorname{sinc}^2u$. By direct expansion of the spatial difference quotient,
$$
 D_t=\lim_{q\to0}\left(1-EW+E[W L(t\omega/2)]\right).
$$
Both terms are nonnegative by step 1. For $0\le u\le v$ one has $L(u)\le F L(v)$ with $F=(1-1/\pi^2)^{-1}$. Use monotonicity up to $\pi$ and the envelope beyond. Also $L(nu)\le n^2 L(u)$ for any positive integer n: write $\operatorname{sinc}^2u$ as the characteristic function of the difference of two independent uniforms on $[-1,1]$ and use $1-\cos(nx)\le n^2(1-\cos x)$. Thus $D_s\le F\lceil s/T\rceil^2 D_T$. The two curvature comparisons transport information from the measured scale to all others.

**4. Convert the return to squared frequency error.** For $x\ge0$ and $p=\pi/2$,
$$
 \cos(px)\ge \tfrac p2(1-x^2)+(1-p/2)(x-1)^2.
$$
Subtract the right side. The remainder vanishes at zero and one and has zero derivative at one. Its derivative starts positive and its second derivative $2(p-1)-p^2\cos(px)$ increases from negative to positive on [0,1]. Hence the remainder rises and then falls to zero. For $x\ge1$ its derivative $-p\sin(px)+2-p+2(p-1)x$ is nonnegative. Integrate with $x=\omega/(c|k|)$ and apply step 1. This proves $(1-p/2)E[(x-1)^2]\le E_k$, completing the bound. The coefficient of this last moment comparison cannot increase for arbitrary unit-second-moment laws: use mass $(1+h)^{-2}$ at $1+h$ and the rest at zero, then send h to zero. No optimality claimed for the combined factor.

## Where the claim fails

* **A moving uniform mode.** With $c=k_*=1$, the causal massive law $\sqrt{8+k^2}$ also reads zero at $\pi/2$, after three quarter turns. Its response at k zero has changed. In an exact mathematical test, unity at two incommensurate times at k zero forces the static condition by positivity. At finite precision high aliases remain possible.
* **Wrong delay or no front.** At $3\pi/2$ speed one third also gives zero. A bent law $|k|(1+.1(|k|-1)^2)$ matches at k one, but it violates the support requirement of [70M](causalfront.md).
* **No uniform relative error guarantee at arbitrarily small k.** Use [the coupled fields](fullspeed.md) with $a=.6m,v=.5$. Let m decrease with the calibration fixed at k one. The matrix converges there to the uncoupled model and $\epsilon$ tends to zero. For $|k|\ll m$ the low branch still has speed .8. At $m=.002$ the calculated reading is $3.02\times10^{-7}$, yet the mean squared relative error at $k=.0001$ is .366. A vanishingly weak high branch contributes through its squared frequency.

## Instrument and accuracy

The [registered test](onequarter-protocol.md) uses a reference arm to measure a real return. At the quarter period the ideal bright probability is .5 for the straight law and .641421 for the two-speed mixture. With gain .8 and absolute bias .005 the worst rates are .405 and .508137. Reject the straight response at 2,270 or more bright events in 5,000 independent launches, counting misses. Exact worst false alarm and miss risks are below $1.23\times10^{-12}$ and $8.32\times10^{-15}$ for that comparison. Calibrate phase, delay, wave number, angular alignment, response normalization, front speed and loss independently. A clock error $\delta t$ adds at most $c|k|\,|\delta t|$ to amplitude uncertainty by step 1. Use an upper confidence bound on $\epsilon$ for any dispersion guarantee. Even a rate error of .005 alone corresponds to .0125 in amplitude, so high power against the mixture is insufficient to certify one percent accuracy.

The [program](onequarter.py), seed 70015, compares a first-order matrix exponential against two-branch spectral sums over four hidden scales. It tests 1,500 mixtures and coupled spectra at $10^{-9}$ algebraic tolerance, the cosine minorant and its limiting law, and independent synthetic batches at two sample sizes within five standard errors. No measurements. Quantum and classical coherent projections agree under the stated readout. The familiar single-system speed limit concerns one prepared state. The [prior-work distinction](onequarter-protocol.md) here is transport between spatial scales via the cone. The physical origin of the extremal reading remains open.
