# Alias controls and a seven-path comparison

[Reader](pairprobe.md) · [Proof](pairprobe-proof.md) · [Literature and protocol](pairprobe-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pairprobe.py
OPENBLAS_NUM_THREADS=1 python3 -B pairprobe_plot.py
~~~

[Weights](pairprobe-data.csv) include single, shifted, opposite, split and common turns. [Direct Fourier integration](pairprobe-frequencies.csv) agrees with the clipped score within $7\times10^{-16}$ against $10^{-9}$. Replacing the continuous turn by twelve points hides orders 12 and 36 perfectly, and assigns the held-out 131 the score one in place of two. This is a failure for the individual frequency response. It alone does not disprove an inequality after random orientations.

[Controlled amplitudes](pairprobe-rotations.csv) use 80,000 independent draws per size and orientation prescription, seed 5303. For a normalized complex Gaussian column with shares $p_j$, compute $A=1+p_1(e^{i\theta}-1)+p_2(e^{-i\theta}-1)$. Its paired reverse has amplitude $|A|^2$. Sample uniform angles with importance factor $1+\cos\theta$. The opposite mark has relative weight zero with probability $\sum p_j^2$, of mean $2/(m+1)$ under Haar and $1/m$ under Fourier. Every other weight scores two. All twenty estimates are within 1.56 Monte Carlo standard errors of the respective predictions. Shared draws correlate estimates. They are numerical checks, with no physical trial count.

[Finite calibration](pairprobe-center.csv) checks mask orthogonality. The vector with $2m+1$ identical copies of the first coordinate in the symmetric power passes every mask untouched. Averaging also over the center kills it since $2m+1$ is one modulo $m$. This tests the projection argument, without asserting that the center is necessary for all possible designs.

### Prospective test

[Exact binomial design](pairprobe-power.csv). For seven paths take independent trials from one stationary source. Randomly interleave 100,000 label launches and 200,000 interference launches. Count all path misses as wrong and any unresolved control readout as dark. Independently bound downward and upward shifts of the modeled dark probability by .0002 with joint failure probability at most .025, including contrast, sampling law, orientation and readout. Checking phase errors on a single slow wave alone cannot establish such a bound on unbounded orders. Without suitable control validation the rejection rule is conditional.

Reject $\delta\ge .10$ only with **at most 3 label failures and at most 14,667 dark records**. For true $e\ge .0001$ the label gate passes with probability at most .01034. Otherwise the score lower bound increases for $\delta\ge .10$ (derivative at least $.5-D\sqrt{.0001/(7\cdot.10)}>0$). Even after bias, dark probability is at least .07448869 to the shown precision, giving gate probability below .02476. Requiring both controls the union of the two null cases at conditional size .025. With the separate calibration allowance total size is at most .05. For the ideal mark with $e\le .000005$ and dark rate at most $1/14+.0002$, independent-arm power exceeds .9966. This is one planned rejection. The other sizes and stresses are diagnostics. No experiment was run.
