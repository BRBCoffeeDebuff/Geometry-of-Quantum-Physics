# Sufficient settings and the actual signal

[Reader](finiteclock.md) · [Protocol](finiteclock-protocol.md) · [Proof](finiteclock-proof.md)

Use the [49-path comparison](shortmask-check.md), first pattern. Draw an integer uniformly from 1 through $N$. Apply $.1n/N$ radians at target energy and use the matching entangled projection. Count dark noise, missing returns and other failures. Independently check energy scale, phase resolution and distribution, keeping the same capture and decoder. Allow .0002 absolute aggregate probability bias per model. The menu with $10^{12}$ angles needs steps of $10^{-13}$ radians. The proof supposes these exact settings. A real instrument must propagate its errors separately and may not have such control at all.

## Predicted failure rates

The ideal device has zero failures. Against the specific quarter-turn substitution, [64 and one trillion settings](finiteclock-test.csv) yield .0000782173 and .0000764360. Both tests fail the registered sensitivity requirement. The bias has to be below half the respective miss rate. At an illustrative bias of one per million, reject the ideal at two or more failures in 96,221 or 98,493 independent launches, respectively. Fewer reject that substitute. Each binomial error is below .005 for each comparison. The two counts refer to separate trials, giving at most .01 across the two tests per direction. This calibration change is a sensitivity calculation. No physical data.

The [grid certificate](finiteclock-data.csv) uses a stricter target $\rho<.5$ at powers of ten. For 2, 3 and 49 paths the examples use $10^9,10^9,10^{12}$ settings with $\rho$ about .365, .486 and .239. Failure to meet the inequality is inconclusive. Two paths in fact need only [a single quarter turn per pattern](movingmean.md). The extremely loose finite-error term should preclude interpreting these sample counts as a universal certificate.

## Replay

[Code](finiteclock.py) · [Plot](finiteclock_plot.py) · [Environment](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 4625 for moving controls only.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/finiteclock.py
python3 -B OpticalStates/finiteclock_plot.py
~~~

* The [interpolation table](finiteclock-interpolation.csv) checks the derivative of the centered remainder directly by differentiating the ordered spectral expansion on 2,001 points, then its nearest-node variation at three resolutions. Full matrix exponentials agree at independent probes within $2.2\,10^{-13}$. Include blank, perfect, small rotation, small total error, crossing the piecewise bound, and a level at 6,300 energy units that could occur with small weight. The bound is per sector, so this check needs no sampling of rare sectors. Tolerance $10^{-9}$ also covers cancellation near zero. Two and held-out four dimensional examples are checks on the inequalities.
* The [substitutions](finiteclock-fault.csv) use a geometric sum of each pair of residual frequencies for the **exact discrete grid**. The continuum limit instead uses a sinc integral. For $N\le1,000$ independent direct propagation checks the sum to $10^{-9}$. At $10^{12}$ the difference from the integral is near floating point precision. The device matched at .1 has an analytic zero at one setting, retained as a numerical residual. No grid nodes are counted as experimental trials.
