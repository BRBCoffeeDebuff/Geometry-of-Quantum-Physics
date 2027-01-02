# 58T · A comparison on complete histories with no rare-event selection

[Reader](edgecheck.md) · [Proof](edgecheck-proof.md) · [Literature and protocol](edgecheck-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B edgecheck.py
OPENBLAS_NUM_THREADS=1 python3 -B edgecheck_plot.py
~~~

[33 cases](edgecheck-data.csv) · [Scripts](edgecheck.py) · [Plot](edgecheck_plot.py)

The main calculation keeps a joint distribution on the sign sum and latest sign. A fair walk gives the predicted bin statistic independently. A second computation enumerates histories through twelve bins, propagates square-root amplitudes, forms every neighboring table and explicitly rotates the last-sign wave to the predicted dark output. Both phase orientations give the same dark fraction. The largest difference is below $8\times10^{-15}$ against tolerance $10^{-8}$. The triangular recording cost uses the integrated log kernel of 58S and sign correlations $(c^2)^r$. At 64 bins and $\lambda=1$ it is 1.697 in squared height units, under the bound 2.239. Empty cells mean no check or no lag of two. No sampling was used.

### Predeclared finite example

Fix $b=1$, $\lambda=1$, $n=64$. Use 100,000 independent uninterrupted launches and 100,000 independent random interruptions. The classical wave analogue records output energy fractions. At the nominal predictions $B_1=0.132372$ and $\delta=0$. For a sign sum changing by at most $r$, the difference of two predicted shares is at most $\tanh(ru/2)$ by centering the two arguments of tanh. Thus each $T_1$ is between 0 and

$$
C=\sum_{r=1}^{n-1}(n-r)\tanh^2(ru/2)/[\pi(r+1)^2]=1.506415
$$

rounded. Subtract $C\sqrt{\log(400)/(2\cdot10^5)}$ from the observed mean for a one-sided Hoeffding limit. Missing records contribute zero.

For a simple upper limit on $\delta$, require every interrupted run to have independently certified leakage at most 0.0001. Count any missing readout as a failure of this criterion. With zero failures, the chance of exceeding the threshold has upper limit $\log(400)/10^5$ by the binomial zero-count bound. Since the fraction is at most one, their sum bounds $\delta$. If the zero-failure condition fails, this particular bound is uninformative. A separate comparison against the last-sign controller can simply use the average dark fraction, which it predicts to be 0.23982. At the same sample size a 0.0025 one-sided Hoeffding margin is 0.00548. Reject that calibrated controller when its lower prediction exceeds the upper confidence limit, allowing calibration uncertainty in both.

With writing error $\rho\le0.001$ and the specified central values the lower action limit is about 0.0525 in squared height units. Reject a predeclared mean ceiling of 0.05 only if the computed lower limit exceeds it. Allocate 0.0025 each to the three statistical limits and 0.0025 to simultaneous calibration including timing, switch isolation, power and action ceiling. This is a design sensitivity, conditional on achieving stringent systematic control. At 1,024 bins the same error budget gives zero lower limit. A fixed experimental precision does not certify unlimited growth.
