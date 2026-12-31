# 61G · How much can a slight delay change the optical test?

[Index](README.md) · [Prior work and test design](delayed-protocol.md) · [Program](delayed.py) · [Data](delayed-data.csv) · [Train](delayed-train.csv) · [Checks](delayed-tests.csv) · [Replay](README.md#replay)

A dimmer path may carry more light than an open path **late in a pulse**. It only needs to arrive a little later. A counter looking at a narrow time window might then report a click through the filter and silence without it. Both clocks can give the correct trial number. There is no pairing of events after detection.

How large can the reversal be? Think of the two whole pulses as arrows. Measure the angle between them after removing an irrelevant common phase. For arrows of nearly equal direction, equal throughput allows an excess proportional to the angle. Put a 2% loss in the filtered path and the worst energy excess becomes proportional to the **square** of a sufficiently small angle. Turning that energy into a bound on clicks requires knowing something about the receiver.

![Left, energy bound with and without margin. Right, the delayed train carries more energy in the shaded time slots and attains the bound in the long-train limit.](delayed.png)

## Which clock matters?

Use the single-counter apparatus of [61E](open.md). In one laboratory let $F$ be the incoming Jones history, $G(s)=F(s-\tau)$ a delayed copy, with equal total energy $E>0$. Integrate over the line or one period with periodic translation. A gate can read a smaller fixed window. Absorb open-path losses into the input. The open port gives power $\|F(s)\|^2$ and a filtered setting gives $w\|P G(s)\|^2$, where $P$ is an orthogonal projector and $0<w\le1$. Assume both filtered choices have the same delay for now. The other laboratory may have its own parameters. Keep all gates, even if the response is zero. Impose no equation relating path delay to a geometric minimum.

* A translation-invariant monotone counter satisfies no-enhancement exactly. The filtered power is everywhere at most the **shifted** open power, which by hypothesis triggers with the same probability as the unshifted one. An integrating counter with a sufficiently long gate is the simplest example. A conventional matched quantum source with a broadband counter covering the entire pulse retains the [same nine probabilities](open-cells.csv) under these local delays. Polarization-independent translation preserves each occupied mode's norm and the bucket collects that mode. Truncating the pulse changes the apparatus.
* A timing-sensitive monotone counter needs a quantitative comparison. Its time origin is a physical input. Integrated energy ordering alone is insufficient.

## Sharp energy comparison

Define the normalized overlap $\rho=|\langle F,G\rangle|/E$, the sine $D=\sqrt{1-\rho^2}$ of the angle between the rays, and the fraction $R$ of input energy by which the dim path wins after we integrate only positive differences. Then

$$
R=\frac1E\int [w\|PG\|^2-\|F\|^2]_+\,ds
\ \le\ B_w(D)=\frac{\sqrt{(1-w)^2+4wD^2}-(1-w)}{2}.
$$

The radical is the standard [binary discrimination bound](delayed-protocol.md). Here is a purely wave derivation. Discard the projection for an upper bound and write $p=\|G\|/\sqrt E$, $q=\|F\|/\sqrt E$. Both have unit squared integral and $\int pq\ge\rho$. By Cauchy–Schwarz,

$$
\int|wp^2-q^2|
=\int|\sqrt w p-q|(\sqrt w p+q)
\le\sqrt{(1+w)^2-4w(\int pq)^2}.
$$

Add the signed difference $w-1$ and divide by two to obtain the claim. When $w=1$, $B_1(D)=D$. For $w<1$, rationalizing gives $B_w(D)\le wD^2/(1-w)$, asymptotically exact as $D\to0$ for fixed $w$. The quadratic approximation loses accuracy when $2\sqrt w D$ is comparable with $1-w$. At zero delay the excess vanishes. At orthogonal histories at most the entire filtered fraction $w$ can appear in the excess.

## Does equality require a special measurement?

Direct measurement in time can achieve equality even for a **translation** of the same envelope. Use one constant polarization transmitted by $P$. Fix $0<b<1$, $a=1/(wb)$ and identical unit-energy pulse shapes confined to disjoint slots of length $\tau>0$. Multiply their amplitudes by

$$
f_k=\begin{cases}
b^{-k}& k\le0,\\
a^{-k}& k\ge1 .
\end{cases}
$$

Normalize the train and delay it by one slot. The energy before normalization is $1/(1-b^2)+1/(a^2-1)$. The delayed/original amplitude ratio is $b$ through slot zero and $a$ thereafter. The two values of $\sqrt w p/q$ are reciprocals. Consequently $|\sqrt w p-q|/(\sqrt w p+q)$ is constant wherever there is light. All phase comparisons align and the Cauchy–Schwarz bound is exact. The positive difference occurs precisely in slots $k\ge1$.

Summing the geometric series gives $\rho=(1+ab)/(a+b)=(1+w)b/(1+wb^2)$. As $b$ goes from zero to one this increases continuously from zero to one. Thus every intermediate angle is covered. Zero overlap is also attained with a single isolated slot. A nonzero finite-energy pulse on the line cannot be an exact copy of itself after a nonzero shift up to phase, but the overlap approaches one.

This is exact for complex envelopes without bandwidth constraints. Smooth compact slot shapes suffice, with infinitely many slots in both directions. A finite train approximates it. If strictly positive optical frequencies are required, one can raise the carrier and remove negative frequencies with an arbitrarily small change in squared-integrable norm. The change in integrated intensities then tends to zero by Cauchy–Schwarz, and translation commutes with this frequency projection. This gives approximation without a fixed upper frequency. We have not shown sharpness at fixed bandwidth, for two nonaligned polarizers at once, or for the final coincidence score.

## Which distance controls the angle?

Take a unitary Fourier convention. For a time shift the overlap is the absolute value of the energy-weighted mean of $\exp(-i\omega\tau)$. Let $\sigma$ be the standard deviation of angular frequency under that normalized energy distribution. For a unit phasor $Z$, $1-|\mathbb E Z|^2$ is its mean square deviation from its mean. Comparing instead with $\exp(-i\bar\omega\tau)$ and using the chord bound gives

$$
D^2\le\sigma^2\tau^2 .
$$

The carrier cancels. In particular a single harmonic on a periodic gate does not change its intensity under delay.

Now take the project's [least-slope surface cost](../OpticalStates/route.md) in a positive-frequency model. Since this detector reads power, minimize over the constant phase too. Define

$$
\mathcal A_*=\min_\phi\int_0^{\infty}
\frac{\|\widehat G(\omega)-e^{i\phi}\widehat F(\omega)\|^2}{\omega}\,d\omega .
$$

This quantity has units of action. For a known upper angular frequency $\Omega$, evaluate the energy norm at the phase minimizing this cost. The best energy-norm phase does at least as well. Hence

$$
E D^2\le2E(1-\rho)=\min_\phi\|G-e^{i\phi}F\|_2^2\le\Omega\mathcal A_* .
$$

With $w<1$ this gives an excess energy at most $w\Omega\mathcal A_* /(1-w)$. The frequency scale is essential here. Raise the carrier of a fixed finite-band envelope and the intensities and $D$ are unchanged, while $\mathcal A_*$ approaches zero. In the [control data](delayed-tests.csv), moving the carrier from 50 to 500,000 reduces the action from 0.001710 to about $1.70\times10^{-7}$ while the same-grid excess stays 0.219442. A universal bound going to zero with this action alone fails. For simple delay calibration, $\sigma|\tau|$ is the shorter explanation.

## From energy to the optical test

Assume the conditional incremental gain of [61C](leakage.md), at most $L$ increase in firing probability per unit of added energy even on a background. Compare each filtered history to the pointwise maximum of itself and the open one. The probability increase over open is bounded by $LEB_w(D)$. With one uniform draw for all three choices at that station, the probability of an exceptional card is the positive part of the largest filtered probability minus the open probability. The **same bound** covers the two filtered choices. If their delays differ, use the larger bound.

The argument of [61F](exceptions.md) therefore gives, for the classical wave explanation,

$$
S\le\sum_{j=A,B}\mathbb E\min\{1,L_j E_j B_{w_j}(D_j)\}.
$$

One can alternatively calibrate a uniform bound on the change in firing probability under translation of open profiles directly, using pointwise order after translating. Both approaches require bounds conditional on the physical hidden state, including past memory. A detector average taken over unrelated backgrounds does not supply that guarantee.

**Worked precision target.** If both effective throughput ratios are bounded above by 0.98, $LE\le1$ per side and $\sigma|\tau|\le0.0008$ per pulse, the contribution to the signed score mean $S/9$ is at most $6.958\times10^{-6}$. This leaves about $3.04\times10^{-6}$ for other errors in the [single 20-million-pump rule](open.md#independent-calculations-and-failure-conditions). The nominal signed quantum signal is about 0.001417. Keep the terminal threshold 200 and conditional error bound 0.005 plus calibration failure. The 0.98 ceiling is a worst-case ratio, so a nominal setting exactly there leaves no positive calibration tolerance without recalculation. Measure delay and spectral width with independent interferometric and spectral probes, check gate margins, losses, dispersion, pulse-to-pulse drift and receiver response on backgrounds. These specifications are hypothetical. A timing or gain estimate from the proposed click records alone is insufficient.

## A failure at arbitrarily small delay

Set the beat angular frequency to one and use a periodic field with two equal tones, whose power is $(1-\cos s)/(2\pi)$ with integrated energy one. Inspect only $|s|\le\tau/8$ at each lab. Choose Alice's polarization on the bisector of her two Stokes axes and Bob's along $x$. Both filtered choices on either side transmit at least $0.98(0.8)$ of the shifted power. For $0<\tau\le1$, throughout the window the open signal is at most $(\tau/8)^2/(4\pi)$. The shifted argument has modulus between $7\tau/8$ and $9\tau/8$ and $1-\cos x\ge2x^2/\pi^2$ in this range. Even after attenuation the shifted lower bound exceeds the open upper bound.

Set a threshold on this window energy between the open and weaker filtered readings. Each side can produce 110 and the score can be two. This is a family of timing windows and thresholds as the delay shrinks, fixed across the three settings of each design. Both the waveform bandwidth and total energy stay fixed. The construction refutes a receiver-independent small-error claim. It does not fit the entire squeezed table.

## Replay and assessment

The [program](delayed.py) compares a Fourier phase with direct sample shifts, checks invariance to a global quarter-turn, and varies the time grid from 256 to 16,384 and harmonic radius from 3 to 32 independently. At radius 32 the last two direct estimates differ by about $3.5\times10^{-7}$ due to time integration. The carrier comparison uses exact integer frequency labels and known narrow bands in a periodic sampled representation. It does not infer unknown carriers from aliased samples. In the [separate train test](delayed-train.csv), $w=0.98,b=0.75$ gives excess 0.276390 and reaches the bound within $10^{-9}$ by 97 slots. Removing most of one tail leaves a gap. Deterministic quadrature verifies the two-tone reversal down to lag $10^{-4}$. No grid is an experimental sample.

The angle gives a genuine simplification of the wave comparison. The surface action needs a separate frequency calibration to do the same job. Neither forces a universal amount transferred, nor supplies the response law that turns a timed wave into one persistent event.
