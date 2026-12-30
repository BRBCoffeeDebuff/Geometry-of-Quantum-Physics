# 44J · What to measure

[Explanation](armclock.md) · [Assumptions and proof](armclock-proof.md) · [Design](armclock-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/armclock.py
python3 -B OpticalStates/armclock_plot.py
~~~

[Versions](README.md#replay) · [Solver](armclock.py) · [Plot](armclock_plot.py). Use spin length and phase calibration equal to one in the chosen action units unless the coupling is off.

* [Direct integration](armclock-data.csv) of four real quadratures and three spin coordinates using DOP853, relative tolerance $2\times10^{-13}$, absolute $2\times10^{-14}$. The maximum of the conservation, reset and prediction errors is below $3\times10^{-12}$. The controls include a disconnected pointer, $J=.2$ causing reciprocal phase error, and action 3.7. The uncoupled pointer still has a squared mean of one.
* [Independent fixed-step RK4](armclock-grid.csv) uses 4 through 512 steps per segment. Both final errors are below $10^{-8}$. The [phase scan](armclock-scan.csv) uses 128 steps and reports a practical blank window of displaced action at most 1%. The theorem uses exact zeros. The figure's two-quantum comparison uses the ideal optical formula. See [44G's independent matrix evolution](equalreturn-data.csv).
* [Separate noise simulation](armclock-noise.csv), seed 4410, uses the exact rotations with a uniform axial perturbation in $[-.04,.04]$ and independent Gaussian drive errors. At .03 radians standard deviation the last squared sample mean was .99823 against .99824 from the normal characteristic function. Standard errors refer to the linear score below. Independent repeated trials differ from sweep positions.

## A prospective test of the proposed identification

Use a classical two-mode emulator with a calibrated spin, fixed action $s=2a$, $p=.7$ and half-cycle phase turn. On each attempt record a unit transverse pointer and both port actions. Score $B=1$ only for a certified return within 1% of total with negligible displaced action. Include every failed or unresolved record as $B=0$ and set an unreadable normalized pointer contribution to zero. Bound missed blanks, finite resolution, preparation, phase and calibration errors independently with known actions, a reference rotation and an injected blank. Require total biases in the mean pointer projection and blank probability each at most .02, including the blank window. If unresolved, no decision is licensed.

Set $U=\cos(\theta-1.4\pi)$ and $W=2U-1-B$. If the claimed ideal probability equals $|E e^{i\theta}|^2$, the squared distance of the mean vector to the reference direction proves $E W\le0$. The counterexample predicts $W=1$. Allowing errors, the respective bounds become .06 and .94. With $-4\le W\le1$, reject the identification if the mean exceeds .5 in [298 independent attempts](armclock-test.csv). Hoeffding bounds each error by .00990. This single decision requires no independence of pointer and port within a trial. It tests an engineered embodiment of the hypothesis. It is neither a photodetection experiment nor a general exclusion of classical models.
