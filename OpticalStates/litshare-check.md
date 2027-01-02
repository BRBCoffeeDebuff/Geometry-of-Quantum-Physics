# A comparison with all eight records kept

[Reader](litshare.md) · [Proof](litshare-proof.md) · [Literature and protocol](litshare-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B litshare.py
OPENBLAS_NUM_THREADS=1 python3 -B litshare_plot.py
~~~

[248 cases](litshare-data.csv) · [Joint probability calculation](litshare.py) · [Plot](litshare_plot.py)

For four sites, explicitly rotate a prepared state of four qubits and sum squared amplitudes over the spare. Separately contract the initial tensor with the three yes or no projectors. Check each of eight pattern probabilities and normalization at absolute tolerance $10^{-9}$. Blank inputs also admit an independent product of sine or cosine squares. The proof is used only after computing the records. The columns first, second and third are unconditional probabilities of a unique flag on that **slot**. The last two columns give its mean fraction with failures scored zero, and the guaranteed minimum. Cost and budget test the stronger inequality before conversion to a mean.

* 92 nearly complete or whole deliveries use blank memories or a coherent all-ones amplitude $0.001i$ on top of the all-zero component. The latter yields a failure probability of $10^{-6}$ at whole delivery.
* 144 rows use common complex states, distinct local axes, offsets and slopes, and 24 unequal divisions. NumPy seeds 55006 and 55100 through 55123. All 24 ordered triples per case are included.
* Nine adjusted rotations achieve the perfect-report boundary up to the speed of two. A separate inverted response gives the zero-share counterexample at two. One permanent lamp on gives 25% failed counts. Forcing slot one onto that lamp leaves six assignments and deliberately violates the guarantee. This last row must fail both inequalities.

The left panel uses the blank cases. Its connecting lines only guide the eye. The right panel's blue curve ends at the limit from below. The endpoint admits both the green and orange designs. These are deterministic evaluations, with no inferred experimental sample size.

## Held-out test

Use a calibrated three-output pulse distributor, a uniform hidden four-way permutation and isolated lamps. Record the active lamp pattern and each delivered amount in a common action unit, for example energy divided by angular frequency for a narrowband calibrated source. Use independent reference instrumentation upstream of each readout and bound any tap loss or backaction. Preserve the site identities and inactive result to check setting leakage. The random permutation must not change the incoming division or be readable through another field. Characterize the peak generator on separate trials, including electronics and all degrees that can reach a report. A vacuum test detects the simple inverted control.

With fixed calibration $s\le1$ and zero failures among 100,000 independent identically distributed launches, use the one-sided exact binomial upper bound $p_U=1-.01^{1/100000}=0.00004605064$. Then $EL\ge0.99164639$ at 99% count confidence. For misses use the corresponding upper beta quantile. Reject this joint model if a separate upper confidence limit on $EL$ falls below the floor calculated from the upper bounds on speed and failures. For example in another 100,000 independent bounded observations a one-sided Hoeffding allowance at 1% is 0.004799 plus calibration uncertainty. A mean of 0.98 with a systematic allowance of 0.002 would fail under those conditions. The two statistical bounds together cost at most 2% by the union bound. Allocate extra error for uncertain calibration and split the total across any additional claims. This example prespecifies one operating point. Drift, loss, hidden timing tags and setting-dependent activation can dominate the statistical allowance.

The device uses quantum measurement probabilities. A classical stochastic reader with the same conditional sensitivity obeys the replacement argument as well. This tests a mechanism for reading a fraction. Single photon anticorrelation alone supplies neither the fraction measurement nor the speed calibration.
