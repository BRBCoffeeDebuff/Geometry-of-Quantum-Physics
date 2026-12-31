# 40T · A future switch and a point in the present

[Reader](lightline.md) · [Prior results and design](lightline-protocol.md) · [Field theorem](lightline-proof.md)

## Two tests that one photon misses

Let $J(g)=a(g)+a^\dagger(g)$ with one-particle inner product $\int_0^\infty k\overline{\widehat g(k)}\widehat h(k)dk$, using $e^{ikt}/\sqrt{2\pi}$ and real smear functions. Its vacuum variance is $\|g\|^2$. A Weyl displacement $W(h)=e^{iJ(h)}$ changes the mean by $-2\operatorname{Im}\langle g,h\rangle$. The imaginary part is a local derivative pairing. In particular disjoint time intervals commute despite generally nonzero real vacuum correlations.

Take $g(t)=(1-t^2)^3_+$ on the first line and measure $J(g)/\|g\|$. Use $h=cg'$ with $c=\|g\|/\int |g'|^2dt$ on that line. Since $\widehat{g'}=-ik\widehat g$ this gives mean one and variance one, with $c\simeq0.277115$. These compact smears belong to the closure of local smooth tests. Choose later to apply $W(\sqrt\mu\,g(\cdot-4)/\|g\|)$ on the second line, with $\mu=0$ or $1$. This creates a coherent pulse with Poisson occupation of mean $\mu$. The windows are disjoint even before allowing the held-out separation 10.

For any junction satisfying the later-algebra condition, a late displacement cannot change the earlier sign probability. The identity gives $\Phi(1)$ in either case, where $\Phi$ is the standard normal CDF. A classical local receiver also has zero change with a fixed early preparation and independently chosen later setting.

Now try $V=\exp(i\pi N_1N_2)$ using **total** particle numbers on the complete lines. It preserves the vacuum, all one-excitation states, energy, translations and continuous dilations. For odd occupation on line two it reverses the first coherent amplitude. Tracing line two gives a mixture of the original and reversed amplitudes with weights $(1\pm e^{-2\mu})/2$, by the Poisson generating function. The early sign probability for initial mean $m$ becomes
$$
p_+(\mu)=\tfrac12+e^{-2\mu}[\Phi(m)-\tfrac12].
$$
At $m=1$ the change is 0.295149 between the two settings. This violates the late-algebra condition. No physical Kerr implementation is inferred. Occupation statistics alone are unchanged and the early vacuum gives 0.5 either way. The derived statistic is a local sign, whereas occupation of the idealized complete measured mode is only a diagnostic control.

## One primary rejection rule

Use 244 independent launches per setting. Have a separate, isolated controller select the late option after the time-stamped early record is secured. Keep all records including missed or invalid readings, assigning those zero on the positive-sign score. Never condition on the late result. Blind readout processing to the setting. Independently calibrate the early coherent mean, noise distribution, late displacement, clocks, electronic leakage, timing jitter, setting balance and failure probability, with total absolute bias in the difference bounded by 0.01. Any residual dependence via feedback, common timing, setting predictability or selection invalidates the assumed comparison.

For the positive count with late drive off minus that with it on, **37 or more** falls on the global-rule side, fewer on the causal side. The [midpoint](lightline-test.csv) is 0.14757438 in probability. Hoeffding bounds either one-sided error by $\exp[-244(0.14757438-0.01)^2]<0.01$ given the bias premise and the two predicted means. A high result calls first for an audit of independence, chronology and record handling. A low result excludes the idealized global rule at the stated sensitivity. This is a diagnostic of an inconsistent device model. No real late choice or detector data were used.

## Point-removal check

Set the outer radius to one and inner radius to $e^{-L}$. For the radial taper in the proof, the trace $u$ has sheet energy $(2\pi)^{-1}\iint |u(x)-u(y)|^2/(x-y)^2 dx\,dy$. In logarithmic radii $d=|\log|x|-\log|y||$ the integrated squared difference of the two shifted ramps is $H(d)=d^2/L-d^3/(3L^2)$ for $d\le L$ and $d-L/3$ beyond. Summing signs gives
$$
\frac2\pi\int_0^\infty H(d)\left[\frac{e^{-d}}{(1-e^{-d})^2}+
\frac{e^{-d}}{(1+e^{-d})^2}\right]dd
=\frac{\pi}{L}-\frac{8}{\pi L^2}\sum_{n\ {\rm odd}>0}\frac{1-e^{-nL}}{n^3}.
$$
Expand the bracket as $2\sum_{n\ {\rm odd}>0}n e^{-nd}$ and integrate twice by parts. Both computations agree within $10^{-10}$. At $L=8$ the trace costs 0.35086 against the trial upper bound 0.39270. A vanishing cost requires a limit and increasingly sharp spatial resolution.

## Reproduction

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/lightline.py
python3 -B OpticalStates/lightline_plot.py
python3 -B OpticalStates/verify_share.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. No seed. The first two scripts produce six tables and a figure. At the 40T checkpoint the last command reproduced 40 tables and six figures from 40O–40T. It now [includes 40U](octaves-check.md#reproduction-and-failed-controls).

* [Field calibration](lightline-calibration.csv) integrates the difference quotient with exterior contributions included. [Point removal](lightline-capacity.csv) compares the log integral, series and trial sheet bound.
* [Direct state propagation](lightline-data.csv) applies the phase to two number indices then integrates oscillator wave functions on the positive half-line. The unused early modes trace out at fixed late occupation. The held-out strength 0.25 gives 0.707036. Translation of the late pulse inside its line preserves total occupation exactly, so the second separation is a symmetry control, not a separate numerical propagation in time.
* [Refinement](lightline-grid.csv) changes occupation cutoff, quadrature and aperture independently. Three levels omit 8.23% of norm squared, five quadrature points on the wide window miss by 0.0449. The finest absolute error is below $10^{-7}$. [Response curve](lightline-curve.csv) samples the analytic law. Secondary comparisons carry no confirmatory tests.
