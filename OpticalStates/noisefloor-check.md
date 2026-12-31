# 42S · A short gate and a numerical stress test

[Reader's note](noisefloor.md) · [Proof](noisefloor-proof.md) · [Predeclared comparison](noisefloor-protocol.md) · [Code](noisefloor.py) · [Plot](noisefloor_plot.py)

## What the instrument would see

On every independent launch use a phase-sensitive receiver to measure $j(b h_r)$ with $h_r(t)=(1-|t|/r)_+$ and $b=\sqrt{2/A(h_1)}$. Average its cosine over all launches. For real tests $A(h_1)=4\log 2/\pi$, $\int h_1^2=2/3$. The conventional free field in vacuum gives $e^{-1}$. Any pulse with mean energy at most $.001\,\hbar/r$ gives at least .31291060 by [§5](noisefloor-proof.md). The ideal paired law with $a=s=\kappa=1$ gives .14526391 using the [42P characteristic](chords-proof.md). A classical paired offset applied after a quantum vacuum measurement gives the same low value. Shield and test the readout independently. No direct conclusion about fundamental quantum mechanics follows from an offset.

For the sole specified [energy point](noisefloor-energy.csv), take **1,483 launches**. A mean below .22908726 rejects the energy-limited model, one above rejects this specific paired alternative at directional error .01, conditional on mean calibration error at most .005. This uses Hoeffding for range two and margin .07882334. The other energies and all numerical rate comparisons are diagnostic. The number bound at high energy can be vacuous. At $.05\,\hbar/r$ the score test no longer separates the alternatives.

This is a conditional design. At $r=1$ ns the required upper budget is about $1.055\times10^{-28}$ J above vacuum per launch. Verify it independently by source and power calibration, including rare intense inputs and ancillary fields that actually enter the channel. This may be more difficult than estimating the score. Bound waveform, gain, attenuation, thermal noise and bandwidth errors using a separate coherent sweep and vacuum calibration. A mean absolute reading error of .003 uses .003 of the score budget by Lipschitz continuity, and .001 arbitrary missing or saturated fraction can consume the remaining .002. Keep every trigger. Include uncertainty of the energy and calibration certificates in any actual error claim. Full time resolution is impossible in a bandlimited device. Substitute the measured waveform in both models and redo the bounds before use. Homodyne detection with an optical carrier requires a verified correspondence between the optical sidebands and the positive-frequency energy used here.

## Which limits were slow?

Use log radius length $L$. [Direct quadrature](noisefloor-data.csv) integrates the actual finite plateau and cap over each pair of rays, splitting at slope changes. The columns plateau, cap and the two Gaussian coefficients are costs **per unit log length**, in the scaled inequality of §3. The necessary bound is the remaining shift divided by the sum of the Gaussian coefficients. No random sampling is involved.

| $L$ | $x=2\pi,y=2$ | $x=5.695,y=1.98$ |
|---|---:|---:|
| 128, held out | .417385 | .427100 |
| 256, held out | .425959 | .435999 |
| 512, follow-up | .4303 approximately | .440539 |
| Exact leading rate | .434770 | .445139 |

* The 2% target **failed**. At 128 the plateau Gaussian coefficient is 3.114% high, at 256 it is 1.557% high. The cap rates are within 2% at both held-out lengths. The full-turn paired plateau has zero limiting coefficient, with absolute residuals .178 and .089. Even the adjusted turn's nonzero plateau of .16805 extrapolates poorly from .33428 and .25117. The two adjusted finite bounds fall 4.05% and 2.05% short. A [follow-up subtraction](noisefloor-slopes.csv), twice the rate at $L$ minus the rate at $L/2$, cancels constant end costs. The adjusted bounds on slopes agree with the limit to $10^{-8}$ at both lengths. This checks the leading rates and does not replace any finite bound.
* Orders 24 and 40 agree within $10^{-6}$ in bound throughout. The outer lag is truncated beyond $L+48/(1-z)$ where the exponential tail is negligible on the scales reported. The [independent rate check](noisefloor-limits.csv) integrates to 400 and compares with the odd series including its inverse-square tail and with the exact tangent. They agree to $10^{-10}$ at 65,536 terms. Gaussian-only costs obey $xy\le(x^2+y^2)/2$. With zero commutator the bound is nonpositive. One unit always passes this necessary condition.
* [Exploratory optimization](noisefloor-opt.csv) found two local solutions. Starting at 12 and 24 reached .30398, below the frozen full-turn result. The rounded better point gives .44513929. The proof uses direct substitution. The [energy check](noisefloor-energy.csv) integrates the triangular gate by segments and by a one-dimensional special function expression agreeing to $10^{-12}$.

Replay with Python 3.12 from the repository root using `python3 -B OpticalStates/noisefloor.py` and `python3 -B OpticalStates/noisefloor_plot.py`. See the [environment](README.md#replay). No physical data were collected.
