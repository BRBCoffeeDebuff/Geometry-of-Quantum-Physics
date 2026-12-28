# 27V · Comparing two receiver clocks

[Reader](window.md) · [Assumptions and derivation](window-proof.md) · [Fixed tests](window-protocol.md) · [Code](window.py) · [Plot code](window_plot.py)

## A worked binary signal

On $|x|<1/2$ take $w(x)=\exp[-4x^2/(1-4x^2)]$ and put $w=0$ elsewhere. The displacement profiles are $\pm f$ with $f=aw$. The receiver measures the sign of the quadrature for $g=xw$. The definitions of the smear, frequency convention and physical clock are in [the proof](window-proof.md#right-moving-current-and-units).

At the initial timing, $2\sigma(f,g)=a\int w^2dx$ by integration by parts. Choose the amplitude once by
$$
a=\frac{\Phi^{-1}(0.9)\sqrt{\tau(g)}}{\int w^2 dx}=0.77504082\ldots .
$$
Here $\Phi$ is the standard normal distribution function. This sets the ideal initial wrong-sign probability to 0.1. Subsequent shift predictions are held out. With $r=1.25$ the support moves from the middle half of the interval into approximately 80.24% through 97.34% of the interval. The two columns headed by error use the very same messages. Only the receiver profile changes.

| Timing $r$ | $EL/\hbar$ | Mean occupation | Adjusted error | Original detector error |
|---:|---:|---:|---:|---:|
| 0 | 7.27184 | 0.79586 | 10.00% | 10.00% |
| 0.50 | 9.47321 | 0.79586 | 10.00% | 73.85% |
| 1.00 | 18.46838 | 0.79586 | 10.00% | 50.003% |
| 1.25 | 28.07553 | 0.79586 | 10.00% | 50.00% |
| 1.50 | 44.02753 | 0.79586 | 10.00% | 50.00% |

The ROC and any other possible interval measurement statistics are preserved **if measurements are allowed to move with the state**. The fixed sign detector uses no adaptive reversal. At $r=0.50$ its overlap changes sign. Relabeling outcomes could reduce its error at that one known setting to 26.15%. At $r=1.25$ even the full analog value recorded by the old smear has no message information.

Relative entropy to the vacuum is 10.11074 nats throughout this orbit. The transported binary reading gets 0.368064 nats, or about 0.531 bits. Relative entropy to the vacuum is not information about which of the two messages was sent. Indeed the latter cannot exceed one bit. Scaling the initial amplitude by 0, 0.5 or 2 is a different experiment. The [pulse table](window-pulses.csv) retains all those controls. The zero case has no signal, both errors 0.5 and no preferred center.

## What the comparison would measure

A programmable analogue would encode a fair sign in the displacement of a one-way field. Keep the launch window $L$ fixed in the laboratory, change the waveform according to the declared map and select either a fixed or adjusted integration profile on independent launches. A current detector would compare the resulting signed reading to the logged message. Calibrate the input mean field, temporal profile, gain, vacuum fluctuations and phase using independent standards. A classical Gaussian process with the same smear covariance and mean displacement gives the same one-readout laws. The quantum prediction is the characteristic function in [the derivation](window-proof.md#a-fixed-detector-supplies-the-control).

A narrowband optical envelope with flat, white quadrature noise does not automatically realize the required current, which weights positive frequencies by $k$. A physical analogue needs the correct spectral weight, bandwidth, timing, carrier convention and noise. The compact profiles have frequency tails. Include their measured truncation error before testing. A simulation that uses the theoretical Gaussian noise tests the predictions of that model. It is not a demonstration that a finite detector can implement every abstract local effect or a measurement of gravity.

For the specified stress test, erase each reading independently with probability 0.02, log the flag and use an independent fair guess on those trials. The expected error gap at 1.25 becomes $0.5-0.108=0.392$. Score each launch by the indicator of a wrong bit. Record all missed, saturated and late trials. For equal sample size $n$ per receiver, reject equality of ideal errors in the planned direction when
$$
\widehat p_{\rm fixed}-\widehat p_{\rm adjusted}>0.02+\sqrt{\log(100)/n}.
$$
Independent-sample Hoeffding gives size at most 1% if adverse systematic error per arm is at most 0.01. Allowing the same margin under the alternative leaves 0.352. A [sufficient count](window-power.csv) for 95% power is 122 per receiver from $(\sqrt{\log100}+\sqrt{\log20})^2/(0.352)^2$ rounded up. The preselected 40,000 per case have threshold 0.03073. The [synthetic results](window-trials.csv) were 19,928 and 4,290 errors, giving gap **0.39095**. The two arms had 738 and 799 flagged losses respectively. First halves are nested checks. Other shifts and amplitudes are diagnostic. The inference budget is for one contrast only.

A prospective per-arm error budget could reserve 0.004 for waveform timing and integration, 0.004 for mean and variance calibration and 0.002 for deviations in the loss and guessing mechanism. Bound effects by propagating worst-case calibrated profiles through the normal tail, verify correlations independently and share the confidence budget with any statistical nuisance bounds. Otherwise report the sensitivity without an exclusion. A null at the specified sensitivity would challenge the assumed signal, timing and receiver response jointly. It would say nothing by itself against an area bound.

## Numerical checks

* [Physical-space quadrature](window-mesh.csv) uses Gauss–Legendre orders 32, 64, 128, 256 and 512 on the moving support, separately integrating the intersection for the fixed receiver. The vacuum variance uses
$$
\tau(g)=\frac{1}{2\pi}\int_{\mathbb R^2}\frac{(g(x)-g(y))^2}{(x-y)^2}\,dx\,dy .
$$
This follows by Parseval and $\int_{\mathbb R}(1-\cos ku)u^{-2}du=\pi|k|$. On the diagonal use $g'^2$. With support $[l,h]$ the unscaled double integral outside its square contributes $2\int_l^h g(x)^2[(x-l)^{-1}+(h-x)^{-1}]dx$. Ignoring this term changes the answer. Order 32 misses the energy target by a large margin, reaching relative discrepancy $2.28\times10^{-4}$. Order 512 agrees with the moment prediction to better than $10^{-12}$ across the listed shifts. The last two sign calculations pass $10^{-6}$.
* [Frequency-domain check](window-fourier.csv) uses the positive-frequency norms directly, refining time resolution at fixed padded length and separately changing the padded length at fixed sample interval. At $r=0$ even 2,048 points per unit with padding 64 leaves about $7.03\times10^{-5}$ relative error in mean number. At $r=1.5$ just 512 points per unit gives about $2.78\times10^{-5}$ relative energy error at padding 64. At 2,048 and padding 256 the maximum relative discrepancies for number, receiver variance and energy are below $4.4\times10^{-6}$, $6.8\times10^{-8}$ and $1.4\times10^{-11}$. These are numerical comparisons, not rigorous quadrature enclosures.
* [Minimization](window-minimum.csv) compares the exact three-moment formula against a bounded scalar minimization of directly integrated transformed derivatives. Starting shifts $0,-0.5,0.75$ give additional optimal shifts $0,0.5,-0.75$ within $10^{-6}$. All give $EL/\hbar=7.27184$ at the minimum. The discrete mesh points are not independent observations.

Seed 272200. Run with [the recorded versions](README.md#reproduction).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B WaveHistory/window.py
python3 -B WaveHistory/window_plot.py
~~~
