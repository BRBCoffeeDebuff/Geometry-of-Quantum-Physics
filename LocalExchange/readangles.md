# 87W · Relative angles identify the whole preparation

[Index](README.md) · [Prior work and test design](readangles-protocol.md) · [Program](readangles.py) · [Data](readangles-data.csv) · [Trials](readangles-trials.csv) · [Ratios](readangles-ratios.csv) · [Replay](README.md#replay)

**The angles contain enough information to tell us all the shares.** Record the angle of each branch relative to the last branch. At fixed positive gains and $0<T\le4$, two different normalized preparations cannot give the same list. This holds even at a tie or a zero share. The result needs calibrated branch offsets and coherent waves. It does not explain why the shares were drawn.

![Relative phase sensitivity and the loss of the single angle interval on a longer sweep](readangles.png)

The two launches with [the same complete power readings](sameall.md) differ in their first angle relative to the third by .29055 radians. A small enough change in launch still evades any finite resolution. Changing unknown phase offsets can conceal even a large change of preparation.

## Statement in measured coordinates

Keep the [87V](phaseorder.md) apparatus. In addition to the quarter-turn comparison measure the ordinary in-phase interference term to resolve the angle. Let $b_i=\arg(z_i\bar z_m)$ in $(-\pi,\pi]$, so $b_m=0$. Write $\operatorname{osc}v=\max v_i-\min v_i$. When comparing two lists, subtract their principal **real** coordinates before taking this range. Each configuration is safely within the cut by 87V.

For the detuning vectors $d,\tilde d$ of any two normalized shares at the same gains,

$$
 .23 T\,\operatorname{osc}(d-\tilde d)
 \le \operatorname{osc}(b-\tilde b)
 \le .77 T\,\operatorname{osc}(d-\tilde d).
$$

The left side controls $.23T\|d-\tilde d\|_\infty$ because any nonzero difference has both signs. Indeed $X_i=p_i d_i/(1-d_i)$ is strictly increasing and both totals are one. Thus the $m-1$ relative angles are globally injective. They are stable in **frequency**. Conversion to shares costs at most $(1+p_i)^2/p_i$ per coordinate by differentiating on $0\le d_i\le1/(1+p_i)$. A small gain can make this bound expensive. The measured output powers can also be small.

## Proof with a moving center

For each detuning vector use the common Fourier curve of 87V. We need two estimates. First, while the center is fixed, the phase slope divided by $-T$ lies within .205 of $1/2$. This sharpens 87V by using

$$
 \mathbb E|S-1/2|=\tfrac14-1/\pi^2<.149,\qquad .149/.73<.205.
$$

Second, changing the center while keeping the sample frequency fixed has a much smaller effect. Let $\Delta=\|d-\tilde d\|_\infty$. Interpolate the diagonal frequencies linearly using a parameter $\tau$ from 0 to 1. The intermediate diagonals remain in the unit cube, all that the estimates of 87V require. Duhamel differentiation inserts the diagonal change on the leaves between the two propagators. For $0\le t\le s$, the norm of the leaf part reached from the center on $[0,t]$ is at most $.2T F(t)$. The norm returning from leaves to center on $[t,s]$ is at most $.2T(F(s)-F(t))$, by the same integration backwards. Here $F$ is the cumulative link weight from 87V. Therefore

$$
 |\partial_\tau c(s)|\le .04T^3\Delta
 \int_0^s F(t)(F(s)-F(t))\,dt .
$$

This bound needs two passages through a coupling. Average it with respect to $S$. Uniformity of $F(S)$ gives the integral factor

$$
 \frac12\int_0^1 F(t)(1-F(t))^2dt
 =\frac14\int_0^1 F(t)(1-F(t))dt
 =\frac18\mathbb E|S-S'|<.032 .
$$

The first equality uses reflection symmetry, the second uses independent $S,S'$ and the length of the interval separating them. The last bound uses the variance in [87U](noisypair.md). Divide by $|Z|\ge.73$ to bound the derivative of its argument. Since $T\le4$ the resulting phase change at fixed frequency is below $.029 T\Delta$ for distinct inputs.

Choose continuous arguments on the rectangle of interpolation parameter and sampling frequency. The curves never vanish. Phase differences within a run are strictly less than $\pi$ in magnitude by 87V, hence reducing to the reference gives precisely the measured coordinates, without branch jumps. Each raw phase difference between runs is of the form

$$
 -T a_i(d_i-\tilde d_i)+e_i,\qquad
 .295\le a_i\le .705,\qquad |e_i|\le .029T\Delta .
$$

The reference subtracts just one common constant. Because the frequency changes have both signs, multiplying by $a_i$ changes their range by factors between .295 and .705. The errors add at most $.058T\Delta$ in range. This proves the stated inequalities, rounding outwards. For the plotted ratio using maximum absolute frequency change the upper bound is also $2(.705+.029)<1.5$ by a direct component estimate.

## Testing it

Collect the two quadratures of each reference interference with calibrated balanced mixers, or use coherent waveform capture. The reference must be shared coherently. One preparation of each known input suffices in the ideal analog model. Split signals reduce precision. At .001 radian absolute error per reference angle including offsets and propagation, the measured span on a pair can change by .004 radian. Reject a violation of either bound exceeding that allowance, propagating input uncertainties too. For random errors require simultaneous coverage across all tested reference readings. Keep dark or missing channels as unresolved. No angle should be unwrapped through an uncalibrated cut.

At duration 4 the 87T pair gives span .58110. The two numerical candidates from [87S](resolveall.md) give .26764 at this duration. Moving a 70/30 share by $10^{-6}$ near a tie gives only .00000246. An arbitrary compensating phase per channel can hide every comparison in the table. This is a direct reason to calibrate independently.

Among 2,048 simulated pairs at durations 1 and 4, the ratio to $T\Delta$ lay between .504 and 1.041. At 8 a binary pair gave .029, and other cases crossed the angle cut. The theorem does not extend unchanged. Step refinement shifted amplitudes by less than $1.8\times10^{-8}$ and separate adaptive integration by less than $9.7\times10^{-10}$. Run **python3 -B LocalExchange/readangles.py**, [propagators](phaseorder.py), seed 8723. The ratios check examples, with no statistical inference needed for the bounds.

The result characterizes a calibrated nonlinear map. Conventional coherent evolution gives exactly these angles. The extra data do not constitute a simultaneous measurement of all amplitudes of an unknown single quantum. Next, test a reconstruction algorithm which has no access to the input shares.
