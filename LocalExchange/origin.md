# 63K · When one return serves as a clock for another

[Index](README.md) · [Prior work and test design](origin-protocol.md) · [Program](origin.py) · [Data](origin-data.csv) · [Refinement](origin-steps.csv) · [Shift scan](origin-series.csv) · [Replay](README.md#replay)

Imagine two experimenters who can start pulses together, but cannot send a timing signal to the reader. A single returning pulse gives the reader exactly a coin toss. **Two separate returns give 62.54% success** for one very simple comparison. They need only be timed relative to one another. A common shift of an hour or a nanosecond makes no difference.

![A relative vote beats chance. A mismatch between possible time origins makes the two possible waves overlap](origin.png)

## Instrument

Make two independent [63G returns](scatter.md) labeled A and B with a known separation. For example send them through the same contact one after the other with time to restore the mark, keeping the two slots distinguishable. Subtract the calibrated separation and path mismatch from the measured time difference. Assume a product state for the two returned waves. Keep the pulse source and the gap label blind to the receiver. Absolute launch time is unavailable. The reader still needs an interval standard, a pair identifier, controlled paths and a fixed phase.

* On A put the [two-port interferometer](fixed.md) with delay $\tau=T/3$ and phase $\pi/2$. Count B directly. No mixing of A with B occurs.
* On first-port A arrivals, guess the low gap if $t_A-t_B<\tau/2$, otherwise high. Reverse the decision for second-port arrivals. Randomize on ties and on failed trials, including missing or multiple counts. Include every launch pair.
* The two predicted correct fractions are each 0.6254251. Change the phase to zero and both become 0.5. This checks the interference term. A passive phase change is not a time reference for synchronizing the pulse envelope.

This is a transfer of resources. We supplied another preparation, relative timing and another counter. We gain no information from a missing time label on one pulse alone.

## Why one is blind and why no finite number is perfect

Formalize a missing reference by requiring the decision effect to commute with every time translation on the **whole train**. Results hold pointwise for every common shift. No flat distribution on the real line is used. For one scalar pulse the commutant consists of multiplication by functions of frequency, by the multiplicity-one spectral theorem. The two [spectral intensities](fixed.md) agree. Every such decision has equal probabilities, including one implemented with an independent stationary apparatus. With independently unobservable origins on each labeled return the same argument applies jointly to the whole tuple of frequencies. This is a stronger symmetry than one common shift.

Let $S_v y(t)=y(t-v)$ and $K(v)=\langle y_+,S_v y_-\rangle$. With $n$ identical product returns an invariant test has the same score if just the high-gap hypothesis is shifted by $v$. The two pure inputs in this comparison have overlap $K(v)^n$. Diagonalizing the difference of their rank-one projectors gives the equal-prior upper bound
$$
P_n\le \tfrac12(1+\sqrt{1-|K(v)|^{2n}})\qquad\text{for every }v .
$$
The cross spectrum $\overline{Y_+}Y_-$ has modulus $|Y_+|^2$ with integral 1 under unitary Fourier normalization. Its Fourier transform cannot vanish identically. So some $v$ forces **strict error at every finite $n$**, even allowing general joint invariant measurements. This last argument requires only equal nonzero spectra. For the example $K(0)=0$ and $|K(T/3)|\simeq0.60138$, giving $P_2\le0.96616$ numerically. This is a ceiling, with no tightness claim. Independent repeats of the relative vote and majority decision still converge to certainty for the example. The error after $m$ independent pairs is at most $\exp[-2m(0.6254251-1/2)^2]$.

## Derivation of the relative vote

Use time units $T$, write $r=\tau/T$ and $x=t_A/T-(1+r)/2$. B has density
$$
p(u)=1+\tfrac12\cos(4\pi u),\quad F(u)=u+\sin(4\pi u)/(8\pi),\qquad 0<u<1,
$$
by squaring the [63G amplitude](scatter.md). Extend the distribution function $F$ by zero and one. Conditional on $t_A$, the probability for B to be early enough to give the high vote at the first port is $F(x+1/2)$. At phase $\pi/2$ the first-port densities under the two gaps exchange places with the second-port densities. The difference in the first port is $-\sqrt2\sin(\pi r)\sin(2\pi x)$ on the overlap. Integrating both ports, with $c=(1-r)/2$, gives success on either gap
$$
\tfrac12+\frac{\sin(\pi r)}{\sqrt2}\int_{-c}^c
[2F(x+1/2)-1]\sin(2\pi x)\,dx
$$
for $0\le r\le1$, otherwise chance for nonoverlapping arms. The integrand is positive away from zero in the interior for $0<r<1$. A signed timing offset adds to the argument of $F$. With independent detection efficiency $\eta$ the excess above chance scales as $\eta^2$. The same integral gives a normalized classical intensity correlation of two deterministic waves. Converting that correlation to a distribution of discrete events uses the established product single-excitation readout.

## Independent checks and limits

Run **python3 -B origin.py** here. A piecewise two-dimensional integral of the squared complex amplitudes agrees with the reduced rule to $10^{-8}$ for the [primary and held-out delays](origin-data.csv). Direct [quadrature and timestamp refinement](origin-steps.csv) vary separately. With 12 bins per duration the error is 0.000436 and with 1,536 it is $2.5\times10^{-8}$. The [shift scan](origin-series.csv) uses the cross overlap only for the ceiling. Changing the common origin by $17T$ leaves the score unchanged. A relative shift of $0.2T$ gives 61.24%. At efficiency 0.75 per arm it falls to 57.06%. No stochastic sampling enters these calculations.

Calibrate delay, phase, channel identification, pulse shapes, gaps, timing jitter, recovery, count contamination and efficiency separately. Require their combined absolute rate bias below 0.01 for the ideal comparison. For 10,000 independent prepared pairs per gap and phase, reject if one of the four discrepancies exceeds 0.035, family sampling risk at most $8e^{-12.5}$. This tests the model of the apparatus. A hidden launch cue violates the single-pulse premise. No mechanism for generating a particle, enforcing the product assumption or choosing an individual detection event has been derived.
