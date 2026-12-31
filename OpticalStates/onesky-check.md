# One time weight seen from opposite sides

[Reader](onesky.md) · [Frozen comparison](onesky-protocol.md) · [Derivation](onesky-proof.md)

## A directional experiment

Use the prescribed rectilinear trajectory on $0\le t\le1$ in the proof. In normalized laboratory time choose $x''=A(6t^2-6t+1)$ with $A=3\sqrt3$, initial position and speed zero. Indeed $x=A t^2(1-t)^2/2$ and $\max|x'|=A/(6\sqrt3)=1/2$. A second branch remains at rest. The positive sign for the polar field agrees with [32N](../Receivers/memory-proof.md). Use a calibrated far-field receiver with $\cos\theta=.6$ relative to the axis, common propagation delay removed, and measure the signed waveform over the predicted interval. Normalize by the observed root integrated square. Define
$$
 h=\frac{\int_0^1 g_\mu(u)\sqrt7\,P_3(2u-1)\,du}{\|g_\mu\|_2},\qquad |h|\le1 .
$$
The time-symmetric dipole approximation gives zero. Exact classical propagation gives $h=-.37208447$ and reversing direction reverses the sign. Verify by direct integration in receiver time and by the [third moment identity](onesky-proof.md). The coherent quantum prediction for the **mean field** is identical. This is an electrodynamics test, with no anomalous quantum prediction. The dipole approximation is deliberately stressed outside its slow-motion domain.

A binary trial design for a bright classical field comparison uses a fresh uniform number to score 1 with probability $(1-h)/2$. This randomization makes the trial model explicit and discards some precision. No photon count law is implied. With independent starts and probability bias bounded by .002 in either model, the [binomial test](onesky-test.csv) needs 157 starts. At 94 or more successes reject the approximation, below that reject the specified exact waveform. The two directional risks are below .00938 and .00954. This is one test in the forward direction. The opposite view is an independent calibration check. Count failed or zero-norm traces as ambiguous and use worst-case intervals including all launches. Check signed phase, noise after normalization, duration and reference time, the polar angle and aperture, finite distance, acceleration fidelity, drive radiation and timing drift separately. In a synthesis exercise generate the traces in a line with known transfer function. This tests data processing alone. A freely moving charge with no work supply would not execute this motion. No physical trials were made.

## Reproduction

[Code](onesky.py) · [Plot](onesky_plot.py) · [Environment](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic quadrature.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/onesky.py
python3 -B OpticalStates/onesky_plot.py
~~~

* [Source table](onesky-data.csv) uses either the quadratic acceleration or a 20-term even approximation to the best free two-moment waveform as the source acceleration. Normalize at all real extrema of the speed. Integrating twice gives the trajectory. The peak speeds .02, .20, .50, .70 correspond to **different** budgets even across the two families at a common speed. No numerical optimization over charge trajectories is claimed.
* [Refinements](onesky-refine.csv) compute Legendre coefficients of received fields by changing variables to emission time. Vary the spectral cutoff up to 192, time nodes up to 600 and angular nodes from 24 to 48. The angular energy matches Liénard energy to better than $10^{-7}$ and the first four signed projections agree with the moment identities to $10^{-7}$. Changing 24 to 48 angular nodes at final time resolution changes none of the 13-digit tabulated ratios. At order 32 the maximum difference from the final ratios is .0000161. A tiny negative residual in the projected norm is roundoff.
* Independently invert the retarded time with safeguarded Newton steps, require error below $10^{-11}$, integrate each cell using differences of apparent velocity, and apply the twice-integrated log kernel on 512 and 2,048 cells at 32 directions. Final ratios agree with spectral results within $5.4\,10^{-7}$. [Views](onesky-views.csv) show the field with the common $\sqrt{1-\mu^2}$ removed. Grids do not estimate statistical uncertainty.
