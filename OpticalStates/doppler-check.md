# 40L · Instrument and tests

[Reader](doppler.md) · [Derivation](doppler-proof.md) · [Protocol](doppler-protocol.md) · [Replay](README.md#replay)

## A proposed joint test

Compare the whole output on each basis launch with a version whose frequencies are multiplied by 1.1. Prepare a control in a balanced superposition. On one branch apply the calibrated scale unitary, on the other bypass it. Recombine and read the control in the plus/minus basis with fixed phase. A rest-frame source changing its input spectrum is not by itself such a device. Relative delay, dispersion, reflection phases and the modes on which the device actually acts matter. First check the transformation on independent reference waves. Include any phase of the controller in the error allowance. A physical implementation for arbitrary outputs is an assumption here.

Independently run the [four-copy circuit](persist-check.md) on the same stable channel with fresh preparations, angular reference 1, independent uniform delays to $S=400$ and cutoff $c=0.7$ in those frequency units. Average free time is 800 units per four-use block. Keep every record with the [preassigned invalid-record convention](tower-check.md). Hold the phase reference fixed throughout. Calibrate spectral scaling, drive isolation, timing correlations and resolution, loss, phase visibility, permutation, detector recovery, dark and multiple records. A finite set of reference pulses alone cannot certify the generator relation on all unknown modes. Its failure is among the explanations the test allows.

Use **one** intersection rule.

| Acquisition | Independent trials | Required result | Maximum absolute probability bias |
|---|---:|---|---:|
| Input zero and scale | 50,000 | At most 90 minus | 0.0002 |
| Input one and scale | 50,000 | At most 90 minus | 0.0002 |
| Four independent waits | 600,000 | At least 302,029 plus | 0.0005 |

If either true minus probability exceeds $(1-\sqrt{0.99})/2$, that cut alone has chance at most 0.00846. Otherwise $d_i\le0.1$ and the two-step result implies $P(+)\le0.501378321$ rounded up. The wait cut then has chance below 0.00997. All cuts must pass. This bounds size by the larger figure, without treating the inferred trace distance as error free. See the [binomial tails](doppler-test.csv). A sharp 40I response entirely in a memory unaffected by the scaling has zero ideal minus probability and plus probability at least 0.5053803271654. The sum of misses under the error allowances is below 0.01009. These are design figures. Calibration data with finite confidence would need a separate allocation.

A positive result rejects the **joint** whole-output scaling model with the specified preparation and readout assumptions. Ordinary coherent unitary evolution predicts both comparisons. A classical calculation with the full complex product space and quadratic intensities reproduces the contrasts. It would need an additional model for trials and preparation. For a pure one-particle input the first interferometer reads the geometric squared distance directly. A calibrated free beam has no preferred internal frequency against which to compare a scaling. An internal memory uses an independent reference. [Controls](doppler-controls.csv) contrast that memory with flat narrow bands centered at $3+j$. A rescaled band misses its own original interval, so those diagonal basis preparations give a half chance of minus, even if the wait test cannot resolve their widths. Idle rescaling on everything trivially erases the calibration contrast and can fake a violation. Transforming the entire laboratory passively rescales the units too. Neither operation implements the hypothesized comparison.

## An independent example with soft frequencies

On $0<x\le3$ let $y=a\log(3/x)$ with $a>0$. Use orthonormal real amplitudes in measure $dy$,
$$
f(y)=y e^{-y/2}/\sqrt2,\qquad g(y)=(y-3)f(y)/\sqrt3 .
$$
Their orthogonality follows from the first two moments of the gamma distribution of shape three and rate one. Embed input zero as $\sqrt{0.4}\,|{\rm vac}\rangle+\sqrt{0.6}\,f$ and input one as $g$. The spectral densities contain the Jacobian $a/x$ and are unbounded near zero for $a\le1$. One input also has a zero atom. A common positive shift in log frequency translates the amplitudes extended by zero. For $h=a\log(1.1)$ the overlaps are
$$
0.4+0.6e^{-h/2}(1+h/2),\qquad
e^{-h/2}(1+h/2-h^2/6).
$$
These follow by integrating shifted polynomials against the exponential density. Expansion at zero gives trace speeds $\sqrt{0.6}\,a/2$ and $a\sqrt{7/12}$. At $a=0.8$ the trace distances for the finite scale change are 0.02916 and 0.05727. [The comparison](doppler-data.csv) gives $W_2(400)\simeq3.18\,10^{-9}$. The upper bounds are conservative. The signed control uses the reflected density of $f$ on either side of the zero level in the two-isometry construction. At $S=800$ its $S^2W_2$ is 0.04086 compared with the limit 0.04062.

## Numerical audit

Run [doppler.py](doppler.py) and [doppler_plot.py](doppler_plot.py) per the replay using Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. All calculations deterministic. Time units correspond to one radian of the reference. Only the proposed primary rule is inferential.

* [Direct overlap quadrature](doppler-scale.csv) agrees within $7\,10^{-15}$ at 96 nodes, including the wider dilation response at $a=1.6$. The $y$ integral ends at 70. The omitted squared amplitudes are integrals of degree at most four times $e^{-y}$, below $10^{-21}$ for these settings by integration by parts.
* [Propagation](doppler-grid.csv) compares an analytic uniform-time sinc kernel with a sum of independently propagated outer products, including waits 75 and 150. The 720-node frequency reference above 0.16 adds 200 nodes in the soft part and a separate vacuum label. Varying the high-frequency grid from 80 to 640 reduced the largest absolute contrast error from about $1.35\,10^{-8}$ to below $7\,10^{-20}$. At fixed reference grid the direct time error fell from about $5.31\,10^{-5}$ at 80 nodes to below $2.1\,10^{-18}$ at 940. These are agreement checks, not rigorous roundoff bounds.
* [Low-frequency refinement](doppler-tail.csv) isolates the squared contribution beginning at zero and splits its final frequencies at 1.5, scaled by $S^3$. At $a=0.8$ the part above that split stays close to 0.0534 from 400 to 800. The lower part falls from 0.0671 to 0.0130. Doubling and quadrupling the low grid reproduces the change. At $a=0.5$ and 1200 the original grid misses about $1.55\,10^{-5}$ in the scaled total, corrected on refinement. A cubic upper bound is no claim of a constant scaled signal.
* [Signed comparison](doppler-signed.csv) propagates the other experiment with explicit phase factors. At 400, 60 time nodes give error $1.39\,10^{-5}$, larger than the signal. At 640 the absolute discrepancy across the three durations is below $6\,10^{-18}$. No physical negative-energy launch is proposed.
