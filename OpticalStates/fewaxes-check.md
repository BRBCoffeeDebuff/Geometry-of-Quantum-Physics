# 44O · One finite trial design and numerical checks

[Reader version](fewaxes.md) · [Claim and constants](fewaxes-proof.md) · [Frozen comparison](fewaxes-protocol.md)

## What to measure

Use independently randomized preparations and later binary projective analyzers of a polarization qubit. Draw the two directions uniformly on the Bloch sphere, retain them privately for scoring and send only the indices on the [128-direction grid](fewaxes-settings.csv) to the two devices. Protect independent random choices, time order, and isolation of the message channel. Record both settings and every binary yes indicator $D$. Declare a yes only for an isolated positive-port response inside a fixed window. Count misses, double responses and out-of-window events as zero, retaining the raw flags and times. A classical calibrated intensity divider plus an independent Bernoulli draw can reproduce the ideal table as well. The null restricts how much information can reach a classical receiver. Ordinary optics has no such restriction.

For $r=.98$ compute $W=K(X\cdot Y)(D-1/2)$ on each trial from the private directions. Its expectation is the score by oddness. In nats the null of at most one bit implies $E W\le\ln(2 Z)<1.704$. The ideal finite table gives $E W>1.774$. Allow independently bounded systematic probability error .002 on each side of this comparison. It costs at most $.002 E|K|<.0092$ in each prediction. Check the actual angular maps by separate polarimetry, timing and losses by independent detector calibration, and test count assignment with shuttered and paired pulses. A bound of .002 must include drift, inefficiency, dark counts, multiphoton events, finite precision and any uncertainty in these calibrations. Ordinary inefficient counters can easily fail this design. Failure to establish the bound invalidates the stated sensitivity. Correlated settings or an uncontrolled extra channel invalidate the causal comparison itself.

For one million independent trials reject the bounded-information null if the sample mean exceeds 1.739. The distance on either side is at least .0258. The range width of $W$ is below 55 and $E W^2\le55(4.6)/4$. The one-sided Bernstein error bound for either direction is

$$
 \exp\!\left[-\frac{10^6(.0258)^2}{2(55(4.6)/4+55(.0258)/3)}\right]<.0054 .
$$

This is conditional on the calibration envelope. If established with failure probability at most .004, a union bound still gives under .01 overall for the relevant direction. Only one test, no tuning on test data. The [decision table](fewaxes-test.csv) contains the conditional bound. A low score would challenge the stipulated high-fidelity apparatus if the calibration held. A high score would exclude the restricted simulation, with no departure from the qubit prediction. No laboratory run is reported.

## Checks and retained failures

* At $n=8$ the worst-angle lower bound .990782 fails to cross one bit at the frozen tilt. The elementary alignment bound gives 1.104646, and direct integration gives a lower estimate of 1.133723. With $n=4$ even the integrated result at this tilt falls below one. A bound that fails to detect an effect leaves it undecided.
* At $n=32$ and $r=.999$ the elementary formula gives 1.262201 bits. Direct integration raises the bound to 1.265396. Equal-area bands give 1.264420 with a different prior. The [full table](fewaxes-data.csv) retains all five tilts per resolution. Integrated values are estimates of lower bounds. Quadrature against a closed trigonometric antiderivative agrees within $10^{-8}$. The strict 1.261 result uses rational inequalities alone.
* [Sampled scores](fewaxes-sampling.csv) use both conditional probabilities and independent binary sampling. For 500,000 draws the binary estimates at the two settings are $1.78954\pm.00517$ and $3.28078\pm.02202$ (one standard error). The second falls slightly below the deterministic floor, by less than one standard error. These noisy estimates do not establish the proof. Reflecting the analyzers alone reverses the expected sign. Controls reuse random numbers and are paired.
* Replay with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. From the root run the following. Seed 4415. Four CSV files and the plot were reproduced in a disposable directory.

~~~sh
python3 -B OpticalStates/fewaxes.py
python3 -B OpticalStates/fewaxes_plot.py
~~~
