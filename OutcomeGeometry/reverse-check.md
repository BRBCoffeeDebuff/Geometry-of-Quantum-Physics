# 35U · A joint test for a missing prediction

[Reader note](reverse.md) · [Proof](reverse-proof.md) · [Preselected comparison](reverse-protocol.md) · [Code](reverse.py)

Prepare two identical quanta in port 1, one in port 2 and vacuum in port 3. Use one frequency, matched arrival modes and polarization, separately calibrated sources and a passive mixer that advances the equal superposition by a quarter turn, leaving both orthogonal directions alone. Its amplitude matrix is $U=I+(i-1)J/3$ with $J$ all ones. Verify the complex single-input matrix interferometrically. Read all three output energies separately in units of the calibrated step. Use a fixed time window and count every launch.

Give the record score $+1$ for $210,021,102$, $-1$ for $120,201,012$ and zero otherwise. The place in the three-digit string identifies a detector. The sign only tracks the order of the three amounts.

| Model | Plus group | Minus group | Mean |
|---|---:|---:|---:|
| Ordinary identical bosons | 21/81 | 30/81 | −1/9 |
| Specified reciprocal alternative | 27/81 | 24/81 | 1/27 |

The other four records have the same probabilities. The [rule](reverse-test.csv) chooses the alternative above $-1/27$ and ordinary bosons otherwise. With .002 total adverse score bias per hypothesis, $n=1{,}774$ independent launches suffice for each directional error probability to be at most $\exp[-n(2/27-.002)^2/2]<.01$. This is a single predefined comparison. Other networks are numerical checks. Real detectors require gain and step calibration, bounds on admixture of distinguishable states, path mismatch, input impurities, splitter errors, missed and multiple counts, dark events, dead time and saturation. Assign zero to all unreadable events and charge the uncertainty to the budget. Changing an arbitrary fraction $f$ of records costs at most $2f$ in the expected score. Even .1% arbitrary corruption can exhaust the allowance. If this budget fails, recompute both model predictions with the calibrated response or withdraw the guarantee. A discrepancy alone cannot select an alternative microscopic theory. No data were taken.

## Independent calculations

From the [replay environment](README.md#replay) run reverse.py and reverse_plot.py. The [main table](reverse-data.csv) compares the probability inversion using only single-step intensities with repeated creation operations through eight particles in two modes. Tests include identity in occupation probabilities, complete exchange, .5, .7 and held-out .23. Lower-order deletion is checked in every case. The [asymmetric control](reverse-binary.csv) passes deletion and double stochasticity but fails reciprocal rows. The higher-port tables are checked by symmetry, column and row sums, every single-port histogram, removal, and explicit calculation of the reverse mixer.

For the two perturbed examples the code independently enumerates the permanent using the Gaussian integer entries of $dU$. For input $x$ and output $y$, repeat column $j$ of $U$ $x_j$ times and row $j$ $y_j$ times. The boson probability is the squared permanent divided by $\prod_i x_i!y_i!$. Compute numerator and denominator as integers, accounting for $d^{2n}$ in the denominator. The [three-port](reverse-joint3.csv) and [four-port](reverse-joint4.csv) tables include those rational results. The numerical null spaces use singular values with threshold $10^{-10}$, and all probability checks use absolute error below $10^{-9}$. The symbolic dimension count and exact signs are independent of numerical rank. No pseudorandom sampling.
