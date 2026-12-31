# Can we catch a brief exchange?

[Reader](during.md) · [Frozen tests](during-protocol.md) · [Proof](during-proof.md)

## Single proposed trial

Use two resonant storage modes and the calibrated [46N reference test](arcaddress-check.md). Keep the undelayed input energy at a known $E$. Choose the first circular row $(1,0)$ giving the first body a total quarter-cycle rotation for a full hold. Test the corresponding joint output projection. Under ideal stationary routing the baseline and shifted tests both succeed with certainty. The single prespecified decision below uses **the shifted setting**. The full inverse inference needs all three tests.

The alternative interchanges the two modes for a fraction $h=.1$ of the hold, then undoes the exchange. Exact swaps are ideal controls. Their duration must be included in calibration. In the baseline interaction picture the two phases are $\phi(1-h),\phi h$ instead of $\phi,0$, for $\phi=\pi/2$. Thus the target amplitude is $\cos(\phi h)$ and the failure probability is .02447174. This is also the usual balanced classical interference calculation for the two relative phase errors.

[With 271 independent launches](during-test.csv) reject the ideal model at two or more failures. Below two reject the specified exchange. With .0002 absolute probability bias per hypothesis the worst errors are .001412 and .009930 or smaller. Include loss, missed readout and off-target outcomes after the launch flag. Check the unperturbed swaps, timing, input energy, phase rate on known levels, isolation, projection contrast and reset on separate calibration runs. A gap in phase coverage, saturation, uncontrolled detuning or switching work outside the invariant budget can invalidate the inference. If these cannot be bounded the nominal errors are inapplicable. No physical data have been collected.

**A failed timing inference.** The swap at the start, at the end or a steady pair of fractions $(1-h,h)$ for the first label and $(h,1-h)$ for the second all yield the same controlled phases for every constant row. For the third device use two distinct storage eigenstates and a coherent decoder. Changing the strength alone cannot separate them. A synchronized delay confined to the first half with the same accumulated area would see effective wrong fractions $.2,0,.1$ respectively. That is a different control and needs its own bias calibration. A deliberate dark interval in the coupling hides a visit there completely.

## Independent numerical comparisons

Use the [solver](during.py) and [figure](during_plot.py) in the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/during.py
python3 -B OpticalStates/during_plot.py
~~~

* [Step controls](during-order.csv) propagate the laboratory sequence with changes of basis and compare it to products of exponentials in the interaction picture. The common unperturbed rotation is undone on output in these examples only. The agreement tolerance is $10^{-9}$. Stationary and fully exchanged segments commute. For the complex two-mode example with three durations .2, .5 and .3 the first row gives .1137718 failure in forward order and .2323820 in reverse order. Exponentiating the mean generator gives .1627993 in both cases. The difference is physical within the model.
* [Smooth motion](during-smooth.csv) compares DOP853 with relative tolerance $10^{-12}$, absolute $10^{-14}$ to midpoint unitary products at 32, 64, 128 and 256 intervals. The last two estimates are Richardson-extrapolated and tested to $10^{-7}$ in Frobenius norm. The wrong fractions use separate adaptive quadrature. Check binary and circular designs on 2, 3 and 4 paths with 5 held out. No statistical errors attach to this grid.
* [Visits](during-data.csv) compare the analytic rate to ordered exchange controls, shifted timing, a stationary fractional assignment and a deliberately unprobed exchange. The model allows instantaneous basis changes. These are stress tests of a guarantee without a speed limit. They are not evidence for arbitrarily fast controls in hardware.
