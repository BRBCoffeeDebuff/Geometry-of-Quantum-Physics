# Pulse propagation and a reversible memory

[Reader](closedmixer.md) · [Proof](closedmixer-proof.md) · [Literature and protocol](closedmixer-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B closedmixer.py
OPENBLAS_NUM_THREADS=1 python3 -B closedmixer_plot.py
~~~

[Time bins and Fourier modes](closedmixer-data.csv). Time samples carry amplitude $1/\sqrt n$. A unitary discrete transform independently checks the mode overlap and the sum over sidebands. Adaptive integration of the continuous column and outer product checks sampling. At 32–128 bins the largest integrated matrix or amplitude error is below $6\times10^{-16}$ against $10^{-9}$. The two-point sample aliases the rotating beam into path one. The held-out angle $2\pi s+.8\sin(2\pi s)$ gives .371516 in path two and .136044 match probability. The [time display](closedmixer-time.csv) is deterministic. The separate quarter-window sum uses left endpoints and converges more slowly. At 128 bins the forward value .204514 differs from $1/8+1/(4\pi)$ by about .000064.

[Memory propagation](closedmixer-memory.csv). Apply the four full matrices using exponentiated rotation generators and an independent retained reference, seed 5311. At both endpoints the full operator matches its predicted tensor product within $10^{-9}$. At intermediate angles the optical state need not be restored. Reusing a set bit reverses the two endpoint flags. A fresh blank is a resource. A control with the bit erased and reinitialized before the terminal reading would remove the contrast.

[Prospective test](closedmixer-power.csv). On a stored, single-excitation analogue read a registered flag on every launch after the loop, counting no registration as zero. Log omissions, optical output, timing and all setting choices. The common optical-only model requires the same downstream instrument and fresh preparation, including side channels and reference access. Establish separately, with a combined .025 calibration failure allowance, optical target probabilities at least .9999 over the full returned modes and absolute rate errors at most .005 each from readout, dark events, reset, losses and timing. A successful conditional optical return on surviving pulses is insufficient.

Under these assumptions the observed increase is at most .03 in expectation. Randomly interleave 1,000 independent launches of each setting. **At least 91 excess flags** after the loop rejects the optical-only model with conditional Hoeffding size below .02421 and overall size below .05. For the specified 0 versus .25 alternative, exact binomial convolution gives miss probability below $3.1\times10^{-32}$ with adverse bias. That reduced contrast could be engineered by reading the ideal stored flag with probability .25. It does not describe the intermediate rotation with imperfect optical return. This comparison tests a coupling to extra information. It cannot establish a new law of propagation.
