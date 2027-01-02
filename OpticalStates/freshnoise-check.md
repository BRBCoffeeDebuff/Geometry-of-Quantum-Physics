# 58V · Enumerate a controller with a preloaded sequence

[Reader](freshnoise.md) · [Proof](freshnoise-proof.md) · [Literature and protocol](freshnoise-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B freshnoise.py
OPENBLAS_NUM_THREADS=1 python3 -B freshnoise_plot.py
~~~

[36 cases](freshnoise-data.csv) · [Code](freshnoise.py) · [Plot](freshnoise_plot.py)

An efficient sum over index weights and conditional sign counts is checked by enumerating all triples and complete words at four and eight bins. Enumeration verifies the calibration against every other sign by pairing words differing at one index. It checks all two-time products and each earlier amount against the present noise. At eight bins and $\lambda=1$ a hidden correlation reaches 0.1430, while the fresh reference has zero to tolerance. Largest identity error below $2.7\times10^{-15}$ at tolerance $10^{-8}$. A first implementation of the index sum missed an endpoint and failed normalization. The corrected cumulative sum agrees with direct enumeration. The hypothetical floor for the preloaded process in the table applies only if one wrongly grants it fresh noise. Its small numerical value does not by itself contradict the loose upper bound. The different growth rates prove the separation.

### One design

At $n=64,\lambda=1$ use one million independent complete launches. Compute the weighted average sign product per launch, in $[-1,1]$. Take another 20,000 independent launches interrupted at the weighted index. With opposite equiprobable phase settings use the setting sign times the difference between the two normalized output energies, again in $[-1,1]$. At one-sided error 0.005 each subtract $\sqrt{2\log(200)/N}$ from each average. Predeclare positive contrast and clamp its lower limit at zero. Complete missing readings adversely.

At the reference values $R=0.030767$, $V=0.60630$, allow a further 0.001 and 0.03 respectively for independent calibration. The nominal normalized lower bound falls from 0.04737 to about 0.00987. A predeclared mean ceiling 0.008 is excluded only if the final lower limit exceeds it after minimizing over calibrated $c$ and accounting for any writing error. For normalized root mean square writing error $\rho$, subtract $2\rho\sqrt{n/\pi}$ from the square root of the bound before taking the positive part and squaring, as in 58T. Reserve another 0.01 family error for calibrations. The strongest caveat is that history-dependent noise inside a black box cannot be audited from these scores. A defensible analogue needs externally generated fresh draws and isolation from their source.
