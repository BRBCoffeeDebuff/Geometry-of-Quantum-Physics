# 38J · A pulse that ends before the reading

[Reader](ticks.md) · [Construction](ticks-proof.md) · [Tail theorem](ticks-tail.md) · [Frozen tests](ticks-protocol.md) · [Replay](README.md#replay)

## What is the probe?

For either design let $u=D_-\eta$ be normalized in action and prepare the coherent displacement $q=Ju$. In the raw field this is particularly simple,
$$
v=D_+ J D_-\eta=-\eta'.
$$
It ends at tick zero, with finite squared field integral $2\pi\bar\nu$ from [Eq. 1](ticks-proof.md). The mean of the unmeasured first quadrature is zero. Measure **only** the quadrature shifted to tick one. Its mean is $m=2(Ju,u_1)=2\operatorname{Im}K(1)$ with variance one. The 38I acceptance rule $e^{-X^2/2}$ gives a drop from the vacuum blank rate of
$$
D=(1-e^{-m^2/4})/\sqrt2.
$$
In the ideal clock design this is zero. The vanishing imaginary part means that this displacement cannot change the next reading. Independently, the real part tests the vacuum covariance.

For the short-memory control take
$$
\eta(t)=\sqrt{2\pi}\, k(-t)e^{kt}1_{t\le0},\qquad k=4\bar\nu.
$$
Its positive angular frequency density is $2k^2\omega/(k^2+\omega^2)^2$. Integration gives mean angular frequency $\pi k/2$. Its sine integral at delay $d>0$ is $\pi k d e^{-kd}/2$ by differentiating the cosine integral of the squared Lorentzian, or integrating $\int\eta(t)\eta'(t-d)dt$ directly. For $a=1$ both designs have $\bar\nu=5/6$, hence $k=10/3$. Here the exponential design gives $m=.37357718$ and $D=.02424552$. Its one-tick noise overlap is about $-.14012$ and the quadratures do not commute. They must not be measured jointly as if independent.

**What the probe misses.** A compact meter restricted to the open interval after zero sees no part of this drive. It gives $D=0$ even when two such meters have correlated noise. The [one-period taper](ticks-cut.csv) has one-tick real overlap about $-.08394$. Detecting a quadrature displacement, certifying independent noise and constructing a sequence of physical instruments are three different tasks.

## Decision and scope

Use independent vacuum and displaced launches, a phase and time reference, a known field channel, authenticated waveforms and fresh apparatus. For each receiver use **its own** corresponding probe. These are two calibrated designs and preparations. The numbers cannot distinguish interpretations of the same wave. Standard coherent optics and a classical Gaussian reading of the same mean and variance predict identical results.

The single [midpoint comparison](ticks-test.csv) tests an observed drop against benchmarks 0 and .02424552. Use one prospectively designated test system with 44,942 independent vacuum launches and as many displaced launches, randomized in order. Use the other design for calibration or diagnostics, without another rejection. Above .01212276 reject the zero signature. Below it reject the matched exponential signature. At equality make no decision. For either simple model the one-sided probability of choosing the opposite signature is bounded by $\exp[-n(D/2-.002)^2]<.01$ using the unrounded $D$, if the bias in the contrast is at most .002. If both models fit poorly the midpoint does not validate either. Keep all trials and require both assignments of missing bits to give the same decision. Discarding losses, correlating launches or measuring the first quadrature can invalidate the test.

Calibrate the vacuum variance, impulse response including its early tail, timing, preparation gain, added noise and the randomizer on independent data. Check sign reversal on the signed readings. At unit variance the absolute derivative of the blank probability with respect to the mean is at most $1/(2\sqrt e)$ where $e$ here is Euler's number. Independent mean errors of at most .0015 on each arm would cost less than .00091 in the contrast. The remaining .00109 must cover noise, timing if outside the mean calibration, truncation and decision biases. At unit action a label error $\epsilon$ and a unit filter error $\epsilon'$ can change a signed mean by at most $2(\epsilon+\epsilon')$ by Cauchy–Schwarz when normalized. These are sufficient targets. Neither an achieved calibration nor a lab implementation is claimed. Finite samples used to establish the calibration need separate error accounting.

## Reproduction and adverse checks

Run [ticks.py](ticks.py) then [ticks_plot.py](ticks_plot.py) with the [shared settings](README.md#replay). All computations are deterministic.

* [Integrated modes](ticks-data.csv). Adaptive integration splits at one cycle and uses separate oscillatory tails for the two quadratures. Check total, first moment, integer overlaps and the control sine integral for $a=1,.1,2$. Resolved identities agree within $10^{-10}$. The very small nonzero drops for ideal whole ticks are roundoff. A half-tick delay for $a=1$ has imaginary overlap .35081. At 1.05 ticks it is .02050. Orthogonality is specific to the clock.
* [Independent folded sum](ticks-fold.csv). Directly add the first $n$ cells. At $x\in(0,1)$ the missing weight is exactly $S_a(n-1+x)$. At 1024 cells the maximum observed deficit on the three grids is below $2\times10^{-11}$. The infinite identity follows analytically.
* [Numerical waveform](ticks-wave.csv). Factor out $a^2/[\sqrt\pi(1-i\nu)^3]$ from the upper half-plane construction to remove the asymptotic logarithm. Apply a periodic Hilbert transform to the remaining log amplitude, restore the reference and inverse transform. The zero-phase control uses the same modulus. Both omit the unpaired Nyquist endpoint. [Grid refinement](ticks-grid.csv) varies frequency range and time period separately. On the last grid the fraction of ordinary squared voltage-weight norm at positive times is about $7.1\times10^{-13}$ for the past factor versus .49827 for zero phase. This is a finite-grid diagnostic. The analytic proof establishes support. The sampled mean frequency still differs by about $3.1\times10^{-7}$, separate from the adaptive integration tolerance.
* [Direct time calculation](ticks-drive.csv). Use the fourth-order centered derivative of the weight and shift the second array by one tick. This checks the raw drive sign and normalization independently of the spectral overlap integral. At 512 cycles per tick cutoff, the past result misses zero by about $2.3\times10^{-12}$ but the exponential skew misses its exact value by $4.6\times10^{-7}$. Its derivative jumps at the endpoint. Refining just this control to 4096 with a 16-tick wrap gives error $7.3\times10^{-9}$ or less. The squared derivative converges more slowly. Its last estimated mean frequency is .83324.
* [Finite cuts](ticks-cut.csv). Multiply the past weight by a sine-squared rise over the first quarter of its retained length $L$ and renormalize. Smooth cutoffs converge in $H^1$ as $L\to\infty$ by tail integrability and the derivative bound on the taper. At $L=4$ the magnitude of the first-lag complex overlap is about .000207. At 32 it is about $2.42\times10^{-7}$. The column "probe_skew" fixes the original input while changing the receiver. The "skew" column changes both. The sampled label errors compare to the finite-grid reference only. A hard cut with a nonzero value at the cut makes a jump and infinite form norm by the logarithmically divergent cross-edge integral in [38I](windows-proof.md). Finite bandwidth hides this. At $L=.5$ the hard-cut norm squared rises from 1.91 to 2.15 as cutoff rises from 128 to 512, with the mean rising from 15.86 to 55.69 cycles. Reject that shortcut.

**Assessment.** The clock requires a period, an entire calibrated filter including its phase, a vacuum calibration and a coherent input. Once chosen, one spectral density predicts two real overlaps at every lag. The fractional-turn picture makes the cancellation easy to see. Standard Fourier analysis gives the same argument. The geometry has located a resource cost for independent observations. It has not supplied the noise law or the discrete record.
