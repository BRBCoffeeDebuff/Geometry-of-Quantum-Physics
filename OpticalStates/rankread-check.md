# What a test of the ranking would check

[Reader](rankread.md) · [Proof](rankread-proof.md) · [Literature and protocol](rankread-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B rankread.py
OPENBLAS_NUM_THREADS=1 python3 -B rankread_plot.py
~~~

[Signed waves](rankread-signs.csv). Seed 5305. Exponentiate a traceless anti-Hermitian generator on signed copies, then optimize the overlap with a calibrated example over its phase numerically. Compare its square with a separately exponentiated single column. Largest discrepancy below $6\times10^{-16}$ against $10^{-9}$, including the seven-path .23 mixture. Using a fixed unaligned phase there loses about .438 in the sum. These calculations test geometry only.

[Finite brackets](rankread-data.csv) use exact rational powers to compare squared overlaps against a reference with squared overlap and **known probability** both .5. This measured value is supplied for the illustration alone. Every strict comparison gives a lower or upper probability bound by taking roots. With lengths up to 64 the .70 example lies between about .699719 and .700140. In practice some required strings are exceedingly rare. The table assumes exact rankings and contains no confidence statements.

### A stationary memory that gets through

For a wave of squared coordinates $(.5,.25,.25)$ take the stationary joint law of successive records to be
$$\begin{pmatrix}.2&.1&.1\\.1&.075&.125\\.1&.125&.075\end{pmatrix}.$$
Divide rows by $q=(.4,.3,.3)$ respectively to obtain a transition matrix. Column sums of the joint law equal the same marginals. The self-transition probabilities are $t=(.5,.25,.25)$. Thus a run of $n$ equal labels has probability $q_i t_i^{n-1}$. This is .8 or 1.2 times the usual $t_i^n$. Since $t_i^n$ is a power of one half, every **strict** comparison against the independent fair reference has a gap of at least a factor two in the squared overlaps. The modified probability lies on the same side. Use the usual independent reader on other homogeneous preparations, with a distinct balanced reference. Compare only the stated runs, reset between recipes. [Matrix propagation](rankread-memory.csv) checks through 32 launches. This counterexample uses no physical remote setting. The memory law would be visible in adjacent record frequencies.

### A short proposed comparison

[Rates](rankread-readers.csv) and [power](rankread-power.csv). Use three physical paths and independent repeated preparations. Require the first-path squared coordinate at the test and reference to be .70 and .50, with the third path ideally blank. Verify separately that the square of the test overlap is below the reference overlap, including preparation uncertainty. For example errors of .001 in each squared coordinate leave $.701^2<.499$. Check drift, phase alignment, recovery, loss and block independence. Declare a combined calibration failure probability at most .025 and absolute bias at most .005 per block rate, including control errors. Count every missing label as a failed success.

Randomly interleave 1,000 test pairs and 1,000 single reference launches. Reject the predicted ordering if the number of pairs with two first labels exceeds the number of single first labels by **at least 71**. Under the order null the expected difference in fractions is at most .010 with bias. Independent bounded trials give conditional size at most $\exp[-1000(.071-.010)^2]<.02421$ by Hoeffding. Total size is below .05. Exact binomial convolution gives power above .99999 for normalized fourth powers with adverse bias. The ordinary square is close to the threshold of **order reversal**. Acceptable error for proving a strict direction would be smaller. This test can refute a specified conjunction. It cannot establish the universal order postulate or distinguish two theories predicting the same rates.
