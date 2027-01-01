# 71L · When two averages force the wave equation

[Index](README.md) · [Prior work and test design](onewindow-protocol.md) · [Program](onewindow.py) · [Data](onewindow-data.csv) · [Sampling](onewindow-sample.csv) · [Envelope](onewindow-envelope.csv) · [Trials](onewindow-trials.csv) · [Replay](README.md#replay)

Imagine two instruments. One photographs a region and takes a weighted average. The other stays at its center and records the same field component over time. Slide the pair together and ask whether their readings always agree.

[The simplest photograph and recording](pointwindow.md) can both wash a ripple out completely. A programmed ripple with spatial frequency 5.136 in scaled units and temporal frequency 8.417 gives two zeros. The new pair reads **0.02244 and 0.00083**. Every ideal free wave still gives matching readings. With the new weights, agreement **everywhere** at one scale actually implies the wave equation, even for waves that grow polynomially.

![Old average has two zeros and the new average separates them](onewindow.png)

## Make both sets of weights from one drawing rule

Choose a length $R>0$, a speed $c>0$ and set $T=R/c$. Draw $m=2$ or $3$ with equal chances. Independently propose two points $X,Y$ in the unit four-ball with density proportional to $(1-|x|^2)^{m-2}$. Accept with probability $(1+X\cdot Y)/2$, otherwise restart. This probability is between zero and one and has mean $1/2$ for each choice of $m$. Put $Z=X-Y$.

Take expectations of $u(t,x+R Z_{1:3})$ and $u(t+T Z_4,x)$. The weights are fixed positive probability measures, supported within radius $2R$ or half-duration $2T$. They can be prepared in advance. The extra coordinate is a way to calculate weights. Both readings can be delivered after the window closes.

## Why the comparison works

On each axis the proposed point has density proportional to $(1-v^2)^{m-1/2}$ on $[-1,1]$, by integrating the three perpendicular coordinates. Its characteristic function is

$$
F_m(z)=2^m m! J_m(z)/z^m,\qquad F_m(0)=1.
$$

This follows also by integrating the cosine series using beta integrals. After acceptance the joint weight relative to the proposals is $1+X\cdot Y$. Only the parallel product contributes to the correction along the chosen axis, since the other coordinates each have conditional mean zero. Differentiating both characteristic functions gives

$$
P_m(z)=F_m(z)^2+F_m'(z)^2,\qquad H(z^2)=(P_2(z)+P_3(z))/2 .
$$

The Bessel equation gives $F_m''+(2m+1)F_m'/z+F_m=0$ and $F_m'=-z F_{m+1}/(2m+2)$, hence $P_m'=-2(2m+1)F_m'^2/z$. As a function of squared frequency the even series defines an entire $H$ with

$$
-H'(s)=\tfrac12\left[\tfrac5{36}F_3(\sqrt{s})^2+\tfrac7{64}F_4(\sqrt{s})^2\right]>0,\qquad s\ge0 .
$$

At zero use the series. Any common positive zero would also give $F_3'=0$, impossible by uniqueness for its second-order equation.

For any tempered distribution on all of spacetime set $a=R^2|k|^2$, $b=T^2\omega^2$. The multiplier for time minus space is

$$
H(b)-H(a)=(a-b)\int_0^1 -H'((1-v)a+vb)\,dv .
$$

The smooth integral is everywhere strictly positive. Its reciprocal can multiply a test function of compact frequency support. This local division proves equivalence of vanishing of the difference and vanishing of $(a-b)\widehat u$, including the cone vertex and derivatives of spectral masses. Since $a-b$ is the multiplier of $T^2(\partial_t^2-c^2\Delta)$, this proves both directions. It gives no uniform inverse estimate at arbitrary frequencies.

## Two ways to fool a simpler version

* The first two positive zeros of $J_2$ already defeat the original comparison on a plane wave.
* Using $P_2$ alone separates every two distinct nonnegative frequencies. But its slope is zero at $z=6.38016\ldots$, the first positive zero of $J_3$. Put $|k|R=\omega T=z$. Then $(t/T)\cos(k\cdot x-\omega t)$ passes that comparison everywhere. The constant-envelope contribution cancels and the linear term samples only the slope. Its wave operator is $(2\omega/T)\sin(k\cdot x-\omega t)$, nonzero. The mixture has slope $-0.00333417$ there. This failure is why mere injectivity on pure tones is insufficient.

## Checks and a possible analogue

The [protocol](onewindow-protocol.md) fixes seed 71012 and the old zeros. Independent integration over two coordinates with 120 Jacobi nodes per axis passed the $10^{-9}$ check through 80. With 12 nodes at 80 the error is about .01965. A separate simulation drew accepted points in four dimensions at two sample sizes, 25,000 and 250,000. Both projections passed the five-standard-error check. The additional [envelope check](onewindow-envelope.csv) integrates the derivative directly. A grid or a pair of projections of the same draws supplies no additional independent trials.

Program unit cosines in a calibrated array. Read at a crest, or measure both quadratures. At the unequal zeros the mean time-minus-space signal is $-0.02161$. For 10,000 independent Gaussian errors of RMS .02, the standard error is .0002. With total bias bounded by .0005 and rejection below −.002, the equal-frequency case is at least 7.5 standard errors from rejection and the alternative over 95 from a miss. The one-sided bound $\exp(-z^2/2)$ is below .001 for each. These numbers require independent timing, gain, mask, noise and loss calibration. At frequency 80 the whole response is about $6.45\times10^{-9}$. An exact test can be unusable in noise.

## What changed

One spatial and one temporal convolution can replace a family of radius comparisons for this exact mathematical question. The usual differential equation is shorter and conventional Fourier analysis supplies the proof. A few passing readings, or even equality throughout a finite lab, cannot establish the global premise. Classical waves and the corresponding free quantum field components satisfy the same linear test. The comparison fixes neither the sign of frequency, polarization, a physical time minimization, an action unit nor an individual record.
