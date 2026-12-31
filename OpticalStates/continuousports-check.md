# Checking the threshold and breaking its assumptions

[Reader](continuousports.md) · [Proof](continuousports-proof.md) · [Literature and protocol](continuousports-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B continuousports.py
OPENBLAS_NUM_THREADS=1 python3 -B continuousports_plot.py
~~~

[Code](continuousports.py) · [Plot](continuousports_plot.py) · [150 rows](continuousports-data.csv)

* Seed 55611. Independent paired Gaussian components form the complex input directions. Draw separate private uniforms for reports. The 250,000-launch optimal rule gives $0.14366\pm0.00070$ (one standard error). The 10,000-launch sample is separate. The soft response $f(x)=x$ gives 0.5012 against 0.5. A Poisson comparator $1-\exp(-x)$ gives 0.548. Lognormal action fluctuations spoil a fixed absolute threshold. Scaling the threshold with the total restores the result.
* For each even bin count $k=2,\ldots,32$, integrate the joint cell probabilities exactly by area. At zero-based $i+j$ below, on and above $k-1$ the probabilities are $2/k^2,1/k^2,0$. Enumerate binary high responses, sufficient by linearity. At fixed sum of the low responses their quadratic term depends only on that sum. Fill in increasing order of linear price, with one possible fractional bin. Minimize its quadratic on the closed unit interval. Reconstruct the minimizing curve and check it against the full matrix. An initial reversed prefix indexed the wrong cells and failed the bound. The corrected sum takes the prefix before reversing the order. Check 200 arbitrary curves per grid, all grid thresholds and equality at 14 and 28 bins. Tolerance $10^{-8}$. Grid entries carry no sampling error bars.
* The global maximum wins exactly once. With 24 generic unequal settings all 72 shares are distinct. A lookup rule answering yes on each designated largest share wins perfectly using one local input. Even smooth interpolation with disjoint narrow bumps works. A uniform grid of all integer compositions of $n\ge2$ divided by $n$ instead has the weaker [discrete guarantee](threereaders-proof.md). An arbitrary discrete approximation to Haar does not give uniform error control for unrestricted measurable responses.

## Prospective test

Use fixed gates, count every zero, single, double and triple, including misses. Independently check the emitted mode, splitter distribution, reference leakage, reader matching, recovery and crosstalk. A total variation error $v$ in the joint law costs at most $4v$. Bound response errors separately. A finite setting implementation needs its own proof or measured regularity. If the combined score bias can be bounded by 0.01 with failure probability 0.005, use one primary comparison over 100,000 independent launches. Reject this restricted continuous division model only if the observed mean plus $4\sqrt{\log(200)/(2\cdot100000)}=0.02059$ (rounded) plus 0.01 lies below $1/7$. Total one-sided risk is at most 1%. A single photon at 95% efficiency and zero background has expected score 0.05. This is a sensitivity calculation. No reader matching, calibration or physical rejection is reported.
