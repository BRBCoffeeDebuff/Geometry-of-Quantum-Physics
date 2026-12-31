# 58X · Direct words and backward count recursion

[Reader](signedhistory.md) · [Proof](signedhistory-proof.md) · [Literature and protocol](signedhistory-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B signedhistory.py
OPENBLAS_NUM_THREADS=1 python3 -B signedhistory_plot.py
~~~

[36 rows](signedhistory-data.csv) · [Calculation](signedhistory.py) · [Figure](signedhistory_plot.py)

The independent small calculation enumerates all sign strings at four and eight bins and three attenuation settings. It compares the actual lag products and future covariance with the exchangeable count recursion and a matrix projection. The largest absolute discrepancy is below $8\times10^{-17}$ at tolerance $10^{-8}$. Larger rows have no direct enumeration.

Opposite random readout errors cancel in the linear score and add a strictly positive quadratic bias. The broken control adds $P-M$ to the reading, a zero-mean error at each time across launches that fakes the entire ideal score. An independent audit of leakage of report information into the electronics is essential.

### A signed line experiment

Predeclare $\lambda=1$, 64 bins, $H$ fixed and known. Record the line voltage and reports on every launch. Assume the normalized observed heights lie in $[-0.05,1.05]$, with no unmodeled clipping. Because a sign-sum change at lag $r$ has magnitude at most $r$, the posterior change is bounded by $\tanh(ur/2)$ for $u=\operatorname{atanh}c$. Thus every signed score has magnitude at most

$$
1.1\sum_{r=1}^{63}(64-r)\tanh(ur/2)/[\pi(r+1)^2]<3.446.
$$

For 200,000 independent launches a two-sided 0.005 Hoeffding margin is below 0.0267. With simultaneous calibration error at most 0.015 on the score and 0.005 calibration failure probability, use 0.076 as the predeclared dividing value. Above it exclude the specified full-list recorder, below it exclude ideal posterior writing. Retain unresolved samples at both extremes and decide only if the full interval is on one side. The score predictions are 0.02039 and 0.13237 respectively. Verify the range and conditional bias with independent drive traces, disconnected signal controls and random signs. The finite comparison concerns these two implementations. A general action inference also needs an upper limit on the label-only score $B$.
