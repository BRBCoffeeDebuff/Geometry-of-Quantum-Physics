# Numerical optimization, counterexample and a held-out response

[Reader](oneorder.md) · [Proof](oneorder-proof.md) · [Literature and protocol](oneorder-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B oneorder.py
OPENBLAS_NUM_THREADS=1 python3 -B oneorder_plot.py
~~~

[67 rows](oneorder-data.csv) · [Code](oneorder.py) · [Plot](oneorder_plot.py)

For one difference minimize mean absolute rate on ten meshes over $[0,2]$ with cosine moment constraints at the first two harmonics. Symmetric reflection removes sine moments. Even grids include one and attain $2/3$. Odd grids deliberately miss it. At 2,049 intervals the optimum is 0.666666803. The linear-program dual and primal agree to $10^{-8}$. This is a mesh optimum only. The pointwise certificate handles all frequencies.

Separately evolve the three-by-three generators by matrix exponentials on the nine settings and on $(.842,-1.64,1.108)$ radians. Coherently control the eight binary branches and read their Hadamard transform. Compare to direct sine-square probabilities on diagonal cases, including common shifts, rescaling and an extra common order. Check a mixture of two sign sectors at eleven weights. The first attempted negative-orientation test used the unmodified positive Fourier reader. It fails on two of the three labels. That control is retained as wrong_reader. The negative sector must be decoded in the conjugate basis for the hypothesis of perfect calibration to hold.

Check the scalar and mark inequalities on 100,000 further real triples around zero and a positive vertex at five scales with NumPy seed 55513. These are stress tests, not statistical evidence. All finite identities and inequalities use absolute tolerance $10^{-8}$. Eleven coupled-control examples check the analytic price and perfect words. At $k=16$ the price is 0.04, no mark occurs with probability 0.997125 and the wrong-count rate is 0.997632. The commuting inequalities are inapplicable in those rows.

## Observable comparison

Apply the controls individually against a phase reference, test both application orders on the prepared and accessible rotated states, and bound the spectral tail of the actual generator magnitudes. A common generator shift can preserve every uncontrolled reading and change $B$. An energy or phase reference is essential. Testing a few settings cannot certify commutativity on an unbounded Hilbert space. A realizable comparison could use independently wired modes and finite certified spectra. On separate held-out trials use the same coherent binary coupling as in [55L](threephases-check.md).

For one test with a certified $B\le1$ and zero errors in one million independent word launches, the 99.5% one-sided upper limit $1-.005^{1/1000000}$ implies $q\le0.134794$. On 2,000 independent marker trials add 0.036395 for a one-sided Hoeffding allowance at the same confidence. At least 343 confirmed wrong counts rejects the model at 1% family error before systematic allowances. Count missed words as errors, missing marks as possible successes. An extra 0.01 uncertainty in the price ceiling adds 0.18 to the allowed error. A trusted finite generator model and substantially better stability constants would make a practical difference. These resources are much larger than for the positive, normalized comparison.

This is a conditional comparison of apparatus laws. Conventional quantum evolution generates the successful and the failed examples. The cost is dimensionless, and no new event process or physical action scale has been demonstrated.
