# An eight-mean comparison of the mark

[Reader](paritymark.md) · [Proof](paritymark-proof.md) · [Literature and protocol](paritymark-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B paritymark.py
OPENBLAS_NUM_THREADS=1 python3 -B paritymark_plot.py
~~~

[Settings](paritymark-eight.csv) · [Leakage curve](paritymark-data.csv) · [Random observables](paritymark-random.csv) · [Power](paritymark-power.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 54004. Run with [the chain code](tworeadings.py) present. No experimental trials.

* In dimensions 2, 3, 4 and 6, optimize four input states as top eigenvectors for each of 240 random projective and 240 random nonprojective reader pairs per dimension. All dimension and leakage bounds held to $10^{-10}$. A 2,001-point angular scan found the two- and three-level optima to $10^{-6}$. Direct matrix constructions reached the qubit, three-level and 201 leakage targets within $10^{-10}$.
* Implement the four-level copy with two real amplitudes per flag, half-angle matrices, a controlled Pauli operation and a signed observable. The maximum discrepancy from the independent three-coordinate code on $12^4=20{,}736$ combinations was below $1.3\,10^{-15}$. The six unchanged interior turns after the second edited station simply add to the final tick, so the reduction covers the whole grid. Reading with no conditional reversal gives 0.482963 bias instead.
* The achieving leakage curve is for the two questions. Extending it to the entire table at the same leakage is unproved. The four-level copy gives $D=1$.

## Prospective single statistic

Randomly choose the two signs uniformly, configure the corresponding prefix, then choose the suffix question independently. Monitor the boundary for extra modes, timing signals and any assistance. Compare a path-qubit apparatus with a controlled extra path or polarization register as a positive control. The elementary optical comparator is coherent two-path rotation with the same phase settings and normalized power difference. The dimension inference for quantum messages requires the stated restriction on the actual carrier. A bright field is not a single qubit merely because it has two paths.

Use a bounded signed reading on every launch including zero for missing output. Verify input power, readout linearity, setting randomization and residual bias independently. With 4,096 independent trials and a certified absolute bias budget 0.005, subtract 0.052420 from the sample mean of requested sign times reading to get a one-sided 99% lower confidence limit. Reject quantum messages of dimension at most three if this exceeds $(1+\sqrt5)/4$. Feed that same lower limit into the monotone leakage formula, clipping the lower bound at zero. This uses one endpoint. A claimed bias greater than one signals a calibration failure.

At ideal transmission the alternative would be detected with at least 99% power by Hoeffding, including adverse bias. The protected bound still exceeds the three-level ceiling at 95% setting-independent transmission but falls short at 90%. No-click and double-click rules would need detector calibration for a counting experiment. A null can reflect loss or unmodeled control errors. No result here indicates a conflict with ordinary quantum mechanics.
