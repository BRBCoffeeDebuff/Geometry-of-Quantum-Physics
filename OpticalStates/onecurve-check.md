# Independent checks, controls and a possible decision

[Reader](onecurve.md) · [Proof](onecurve-proof.md) · [Literature and protocol](onecurve-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B onecurve.py
OPENBLAS_NUM_THREADS=1 python3 -B onecurve_plot.py
~~~

[Program](onecurve.py) · [Plot](onecurve_plot.py) · [327 rows](onecurve-data.csv)

## Reproduction

Seed 55612. Deterministic tolerance $10^{-8}$. No measured data. The CSV stores probabilities and exact expectations up to arithmetic error, with blank entries for quantities outside a given check. For sign_envelope the last two columns give the ideal upper envelope and the largest sampled response eigenvalue, respectively.

* Compare direct zero, double and triple record sums with a linear-time prefix calculation through $n=251$ for the threshold construction and through 50 for random curves. Check convergence through 100,000 photons. The final wrong-sector score is 0.1429343. Keep the three-photon endpoint counterexample.
* Build the full splitter by repeated normalized creations and compare with an independently exponentiated rotation with a port sign. Propagate 61 phase settings, a higher pair and 180 channels with mixed sources. Include ordinary independent loss and spurious clicks, arbitrary nonmonotone curves and random output rotations. Compare the one-photon two-column reduction with full evolution through total 11. Check the reduced effects for 100 random curves at each of 14 sector sizes through 1001. These calculations cannot prove the infinite tail. The proof uses the walk bound and the [separate exact certificate](freeclick-check.md).
* A signal shift $|0\rangle\to|3\rangle$, $|1\rangle\to-|4\rangle$ with readers responding only at one gives $B=1/2,D=0,F=0$. A phase reversal with inverted click bits confined to the transfer route gives $B=1,D=0,F=0$ and the original source test passes. A device controlling both arms can discard them and prepare the target. If the route is leaked, sending a single photon only in source runs and two photons through an identity channel on transfer runs fools ordinary ideal threshold readers about the transfer-run input. None obeys all the assumptions while violating the bounds.
* A coherent input of 4% vacuum weight and 96% one-photon weight, with a 0.33-radian signal rotation of those levels, gives bright probabilities 0.94625 and 0.77634 for opposite relative signs. The mixed prediction 0.86130 is their average. This falsifies simple mixing of the observations without phase control. It does not by itself violate either bound.

## Proposed single test, no data

Use independent gated launches with a randomized route after preparation. Stop each arm at 100,000 assigned launches independent of detections. On the source arm record the full three-bit pattern. On the transfer arm record neither, bright only, dark only or both. Count coincidences according to the common gate. Include every gate, checking recovery, drift, multiphoton response, hidden optical modes, background, isolation and relative delay. Compare ordinary one-photon identity with quiet efficiency 0.99, predicting $(e,B,D)=(0.01,0.99,0)$, against a channel with $F\le1/2$. A separable output on the split one-photon test has at most this overlap. The [local continuous alternative](continuousports.md) has $e\ge1/7$ under its separate conditions.

Use one-sided failure budgets 0.0025 each on $e,B,D$ and the joint calibration. Add $4r$ to the sample $e$, subtract $r$ from the bright fraction, $r=\sqrt{\log(400)/(2\cdot100000)}$, and use an exact binomial upper limit on the dark fraction (one if all dark). For illustration allow additional externally bounded biases of 0.001, 0.001 and 0.00001 in the adverse directions. Independently test the splitter distributions, reader agreement, timing and isolation with monitored pulses and blanks. Such small uniform biases over arbitrary occupations are demanding model assumptions. Finite calibration by itself cannot prove them.

Using these simultaneous limits, reject $F\le1/2$ only if $e_U<0.1$ and the larger of the two conservative bounds exceeds $1/2$. Both functions use the same simultaneous region, so this comparison costs no extra look. At observed means equal to the stated predictions and zero dark counts, $e_U=0.03289$, $B_L=0.98353$, $D_U=0.00006992$ approximately. The two fidelity bounds are 0.8396 and 0.9107. This is a sensitivity example at 99% joint coverage. It tests a restricted optical channel model. No new source of quantization or departure from quantum mechanics is inferred.
