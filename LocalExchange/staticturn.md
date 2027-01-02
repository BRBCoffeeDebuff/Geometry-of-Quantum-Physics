# 75O · Can one steady drive replace the four rotations?

[Index](README.md) · [Prior work and test design](staticturn-protocol.md) · [Program](staticturn.py) · [Data](staticturn-data.csv) · [Time traces](staticturn-trace.csv) · [Widths](staticturn-width.csv) · [Trials](staticturn-trials.csv) · [Replay](README.md#replay)

The [four-mode example](thirdclock.md) needs a knob to change the drive between readings. Could an invisible clock inside the apparatus make those changes for us? If the **whole** autonomous apparatus fits the same frequency range, the answer is no. Even infinitely many internal modes cannot score above **.2925** here. Four controlled steps score **.6000**. The frequency range must include the clock itself.

![Phase difference through three stops and the ceiling as the allowed spectral width increases](staticturn.png)

The reason is smoothness in time. One steady drive with a limited frequency range puts a limit on how rapidly an analyzer reading can bend. Two endpoint readings constrain that bend through the middle. This simple upper bound need not be the best possible.

## Set up the comparison

Measure once per launch at one of three random times. Use the same scaled units and axes as [75M](thirdclock.md), $a=.30$, $\gamma=\arcsin a$, $k=\cos\gamma$. Set the time origin in the middle, $h=\gamma/2$ and $L=\pi/4+h$. The arm endpoints are at $-L,L$. Analyze $X$ at $-h$, $M=(X+Y)/\sqrt2$ at zero and $Y$ at $h$. For their mean signs $u,v,w$ the score is $S=u-\sqrt2 k v+w$. Assume a fixed visible subsystem and an intervention-independent distribution of launches. Time units are $1/\Omega$ and generator units $\hbar\Omega$.

Within a launch assume one constant Hermitian generator with spectrum in an interval of width $W\le2$ on the occupied subspace. Different launches may use different spectra and states. This hard support assumption is stronger than limiting the energy standard deviation. Pure starting and ending arms suffice. In fact only two transverse mean components at the two endpoints need be small. No premise about following a shortest path is needed.

## A dimension-independent proof

For a fixed analyzer of norm at most one, write $f(t)$ for its expected sign. On the occupied subspace shift the center of the generator spectrum to zero, and compress the analyzer to that subspace. Each time derivative takes a commutator with a generator of norm at most $W/2$, hence

$$
 |f^{(n)}(t)|\le W^n .
$$

This bound survives averaging. Write $F(t)$ for the mean along $M$, and $D(t)$ for the mean along $(X-Y)/\sqrt2$. Denote the even and odd parts of a function by subscripts $e,o$. Then

$$
 S=\sqrt2\left[F_e(h)-kF(0)-D_o(h)\right].
$$

Put $d=h/L$. Interpolate $D_o$ at $-L,0,L$. The interpolating quadratic reduces by oddness to a line. The third derivative remainder gives

$$
 |D_o(h)-d D_o(L)|\le W^3 h(L^2-h^2)/6 .
$$

For $F_e$ also use its vanishing derivative at zero. Hermite interpolation at $-L,0,0,L$ gives

$$
 |F_e(h)-(1-d^2)F(0)-d^2 F_e(L)|\le W^4 h^2(L^2-h^2)/24 .
$$

Both remainder formulas follow by subtracting the interpolant plus a multiple of the monic polynomial with those roots chosen to agree at $h$, then applying Rolle's theorem repeatedly. If each endpoint has transverse mean of magnitude at most $\epsilon$, the result is

$$
 |S|\le B(W)+\sqrt2(d+d^2)\epsilon,
$$

$$
 B(W)=\sqrt2\left[|1-d^2-k|+
 \frac{W^3h(L^2-h^2)}6+\frac{W^4h^2(L^2-h^2)}{24}\right].
$$

At $W=2$ the three entries inside the brackets are approximately .01967, .17391 and .01325. Thus $B(2)=.29249352$ approximately, below even the .4242641 pure two-mode ceiling with arbitrary switching. This comparison is for the same three times and score. At sufficiently large width the bound loses force.

## Two ways to defeat the inference

* Change the generator. Each step of [75M](thirdclock-generators.csv) has width two, but the successive derivatives across switches need not satisfy the interpolation hypothesis. The program reconstructs the four successive matrices and gets .6000.
* Change the frequency range. Set $T=2L$ and use the wave $(\cos(\omega t),e^{-3\pi i/4}\sin(\omega t))$ in time measured from the start, with $\omega=5\pi/(2T)$. This constant drive still transfers one arm completely into the other. It scores .938128 with width $2\omega=8.3754$. Fitting endpoint intensities alone cannot certify a frequency range.

## Checks and practical test

The program uses symmetric energy pairs. It sets their probabilities by a single linear equation $\sum_j p_j\cos(2L E_j)=0$. The input and output vectors are then orthogonal, so one isometry puts them at chosen opposite arms. Randomly complete the orthonormal basis. Direct exponentiation and spectral phases agree to better than $10^{-8}$ for 600 random systems of four to eighteen modes and both simple controls. The largest absolute score across the valid cases was .06073. These samples are a check of signs and constraints. They do not establish sharpness. The analyzer means are also the predictions of a lossless classical linear wave with the same mode frequencies.

Independently verify the full generator bandwidth, stop timing, common sign convention and residual probability error. Use $\epsilon=.001$ for the two endpoint transverse vectors, requiring separate calibration of the arms. With timing errors at most .001 per stop, the derivative bound adds .002 to the error in each sign. Include every launch in the positive fraction, keep loss flags and time stamps, and bound all residual probability errors by .003 per setting. The confidence statement is conditional on these calibration bounds.

Take 16,384 independent launches per setting. With $c=(1,-\sqrt2k,1)$ the sole registered one-sided rejection with risk .001 is

$$
 \hat S>B(2)+.001\sqrt2(d+d^2)+.008\|c\|_1+
 \sqrt{2\|c\|_2^2\log(1000)/16384}=.37630833
$$

approximately. The final term is Hoeffding's allowance. At seed 75015 neither adverse static example rejected in 20,000 synthetic repetitions. Both the switched example with adverse probability bias and the wide spectrum control rejected every time. The conclusion would challenge the constant narrow-spectrum implementation, leaving several possible causes.

**Decision.** Changing the drive was doing essential work at fixed bandwidth. An autonomous clock must also pay for its frequencies. Can this conclusion survive with just a bound on energy uncertainty?
