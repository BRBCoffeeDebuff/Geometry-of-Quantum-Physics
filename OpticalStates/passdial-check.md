# 44T · Checks of a phase reference and a counterexample

[Explanation](passdial.md) · [Proof](passdial-proof.md) · [Design](passdial-protocol.md)

## Two different instruments

**Reference test.** Use identical pulses, a balanced splitter, a fixed reference and a passive arm with a calibrated phase visit. At the final balanced combiner record both powers or the two corresponding single-excitation outputs. Keep all auxiliary outputs, loss flags, double events, times and misses. Assign ambiguous or residual launches by an independent fair coin and bound any difference from the ideal transfer readout. Select a new phase per launch with density $K_{1/2}(t)/(2\pi)$, where $K$ is the Poisson kernel in the proof. Sampling can use the argument of $(r+u)/(1+ru)$ with $u$ uniform on the unit circle. This measures $(1+\Re F(1/2))/2$. An independent analog check can insert field transmission $1/2$ on **every** visit at nominal phase zero. Outer losses are different from per-visit attenuation.

A single pass gives .75. The specified $m=2$, $L=1.5$ recirculator has $c=.6$ and gives .68478261. At 5,000 fresh independent launches favor one pass above .7173913 and the recirculator below. A tie is inconclusive. With aggregate error .005 per probability, the conditional single-direction Hoeffding error is at most .000490 either way. At 3,000 it is .01032 and fails the .01 target. See the [precision table](passdial-test.csv). Verify the phase distribution, loop transmission, dwell and settling, source purity, dark responses, loss, timing window and bias of the random assignment separately. The pulse must see a constant setting for all relevant visits. Residual transients must fit the budget. This comparison cannot determine a hidden delay law from one number.

**Direct intensity control.** Replace the reference circuit with a two-output device assembled from the [spectral factors](passdial-filter.csv) in the proof. It has a different readout of the amplitude. Every coefficient follows from the positive polynomial. No target intensities enter the subsequent coupler propagation. The two intensity curves are distinct predictions of conventional linear optics. Neither test compares quantum mechanics with new fundamental physics.

## Independent checks and limits

* Solving the [loop equations](passdial-loop.csv) directly uses one mandatory phase visit, a mixer with diagonal entries $c,-c$ and cross entries $\sqrt{1-c^2}$, and an $m$-step returning path. The stored squared amplitudes including the single mandatory visit at the match sum to $L$ to $10^{-8}$. This is a normalized circulation count. Only a specified delay time per step turns it into a time. No physical arrival-time distribution has been inferred.
* [Phase-grid refinement](passdial-grid.csv) ranges from 96 through 393,216 points. At $m=6$, $L=1.01$, 96 nodes give a squared error .03126 against .000831947. The resonances happen to line up with grid points. The last two meshes agree with the target to $10^{-8}$. The apparent large failure is quadrature bias. The [fringe table](passdial-data.csv) is for illustration only.
* The five lossless factors were derived by repeatedly removing the leading delay, then replayed in reverse. Complex amplitudes agree with polynomial evaluation, and the power sum and target contrast agree within $10^{-8}$. [Analytic completions](passdial-completion.csv) using a discrete Hilbert transform exceed unit magnitude for both the intensity control and the 44S mixed solution. Their failure in the continuum follows independently from the proof. Narrow features compromise a coarse peak estimate.
* Code uses Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Six tables and one plot replayed byte for byte. Deterministic. No sampled hardware data.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B -W error OpticalStates/passdial.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/passdial_plot.py
~~~
