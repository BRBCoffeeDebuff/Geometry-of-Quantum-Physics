# 44W · Three coordinate systems and a physical response

[Overview](lineclock.md) · [Derivation](lineclock-proof.md) · [Protocol](lineclock-protocol.md)

## Time simulation and frequency domain

One unit of incident amplitude drives a lossless one-mode cavity. In units $u=\Omega t_{\rm lab}$ and a frame rotating at detuning $x$, use
$$
 a'=(-1+ix)a+\sqrt2,\qquad r=1-\sqrt2\,a,\qquad a(0)=0 .
$$
Energy balance gives $(|a|^2)'=1-|r|^2$. In the two-arm circuit the input is split evenly, so the actual stored energy relative to input power in these units is $|a|^2/2$. Combine the reflected arm with the reference and take the first power $|1-ir|^2/4$. This ODE starts empty. The solver does not use the desired powers to evolve it.

* [Time runs](lineclock-ode.csv) vary maximum step and observation duration separately. At $x=-.5$ the instantaneous normalized first power is .40921 at time 1, .88943 at time 4, .90004 at time 10 and .900000003 at time 20. The steady-state value alone would badly misdescribe a short drive. At duration 20 all five detunings agree with the steady-state target within $10^{-7}$. These are powers during illumination. An integral over a truncated pulse would be another observable.
* [Cayley charts](lineclock-charts.csv) compare direct real-frequency root factors against three disk charts, $g=.37,1,3.2$. The disk method recovers a complex polynomial from log power, creates a passive mixer and closes the feedback equations. Independently convert each derivative into time units. Across two through five outputs, unequal prices and irregular spacings the resolved amplitude and derivative errors stay below $10^{-7}$. The different charts describe the same physical variable and cannot be counted as independent experiments.
* [Fixed-band search](lineclock-settings.csv) uses positive gaps from a normalized exponential parametrization and a deterministic simplex search starting at equal spacing. At five points the reported design improves the delay sum from 19.37481 to 19.35240 numerically. No global inference. At four points the separate [certificate](lineclock-certificate.csv) proves the improvement for a simple rational competitor. An initial interval computation rounded $C$ too coarsely to separate signs in the cubic-factor equation. The final one uses exact fractions and an integer square root.
* [Finite-memory costs](lineclock-memory.csv) are lower bounds. The final column only checks whether the simple delay path fits. [Power and group delay](lineclock-data.csv) are functions of dimensionless detuning. No period in frequency has been assumed.

## What to measure

Use two independently calibrated passive sorters, one balanced differential flight of duration $\pi/(2\Omega)$ and one lossless single pole of decay rate $\Omega$ with the fixed reference phase in the proof. Use a phase reference to measure group delay and a time-resolved impulse scan to identify the tail. For example $\Omega=2\pi\times10$ MHz gives minimum summed endpoint delay 15.915 ns and 25 ns for the simple paths. The common front delay must be calibrated separately. Full complex transfer over an infinite bandwidth has not been verified in any apparatus here.

Reserve $x=-.5$ for one comparison of the two specified transfer laws. Use long narrowband pulses with independent trials and a previously fixed observation window. Include turn-on and decay. Integrate the power in the first port divided by full input energy, or use the unconditional one-excitation indicator for a first-port hit alone. Retain missed, late, double and auxiliary events as raw records. Bound bandwidth bias, decay transients, gate truncation, frequency registration, carrier dispersion, detector imperfections, loss and drift together by .005 per predicted probability. The instantaneous ODE check is insufficient to certify these quantities. Either measure the packet spectrum and bound the weighted response error or decline the steady-state sensitivity claim.

For 10,000 independent trials of an unknown device from these alternatives, favor the cavity above .8767767 and the simple paths below it, with an exact tie unresolved. The conditional Hoeffding bound with margin .01822 is under .00131 for either direction. At 5,000 trials it exceeds .01. See [design sizes](lineclock-test.csv). This test cannot distinguish the optimum from every nearby device and cannot falsify ordinary quantum mechanics. Both predictions follow from ordinary optics. No apparatus was measured.

## Replay

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seven tables and a plot reproduced byte for byte. All calculations deterministic.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B -W error OpticalStates/lineclock.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/lineclock_plot.py
~~~
