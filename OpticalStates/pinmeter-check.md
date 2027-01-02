# A check away from the calibration points

[Reader](pinmeter.md) · [Proof](pinmeter-proof.md) · [Literature and protocol](pinmeter-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pinmeter.py
OPENBLAS_NUM_THREADS=1 python3 -B pinmeter_plot.py
~~~

[60 rows](pinmeter-data.csv) · [Fourier and real-space calculations](pinmeter.py) · [Plot](pinmeter_plot.py)

The parameter $M$ doubles from 4 through 2048. It cuts off the **angle** series for the first two families, and sets $r=1-1/M$ for the fractional linear control. It is not a cutoff on the response column. Each $M$ uses a uniform integration grid of $\max(1024,64M)$ and twice that many points. Check the squared amplitude at the actual calibrated angles directly, regardless of the integration grid. Test norm one, both endpoint records, the sampled monotonicity of the odd series and the interpolation energy bound. Compare refined spectral costs to $10^{-9}$ and root mean square angular-coordinate speeds to $10^{-7}$. Refinement is a numerical check. The analytic inequality establishes the limiting result.

For $M=4,8,16$, also sum squared chord distances over noncoincident samples. On a mode of resolved order $k$ the weight is $|k|(1-|k|/n)$, from the finite geometric sum with the diagonal omitted. Extrapolate twice the fine result minus the coarse one, comparing with the Fourier cost to $10^{-9}$. Blank spatial entries indicate that the quadratic calculation was omitted for larger grids. The two-step price uses the programmed triple for each example. No random inputs.

At $M=2048$ the split meter costs 0.28336 and has probability 0.14855 at 90% input. The monotone whole design costs 0.06895, with probability 0.65993 there. For both designs the exact probability at full input is one. The compressed turn has cost one half, with hidden probability about 0.00000238.

## What a detector could report

A programmable analogue can receive a random amount in an independent calibrated channel and rotate a qubit, or route classical amplitude between two paths. Project the qubit for a binary reading, or measure the two powers for a fraction. A classical power needs a separate rule to become a lamp count. Test 80% and 90% in random order. For 200 independent launches per setting the one-sided 99% lower confidence bound on the difference of yes probabilities is the observed difference minus $\sqrt{\log(100)/200}=0.15175$ rounded up by Hoeffding. Reject monotonicity if this exceeds zero after subtracting the independently bounded differential bias. The example predicts a difference about 0.85145. Keep failed and ambiguous trials with least favorable labels. Bound action jitter by scanning the response on the actual uncertainty intervals. A sample at the center of a very narrow peak is insufficient. This is one prespecified test of a meter law. It cannot establish a limiting zero cost in nature.
