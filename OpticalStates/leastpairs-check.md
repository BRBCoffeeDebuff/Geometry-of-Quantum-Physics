# Verifying the dimension and the near-projective cases

[Reader](leastpairs.md) · [Proof](leastpairs-proof.md) · [Literature and protocol](leastpairs-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B leastpairs.py
OPENBLAS_NUM_THREADS=1 python3 -B leastpairs_plot.py
~~~

[Code](leastpairs.py) · [Plot](leastpairs_plot.py) · [88 cases](leastpairs-data.csv)

Seed 55526, two through nine ports, tolerance $10^{-8}$. Rotate the real effects into unknown frames, diagonalize and independently compute powers on 128 held-out vectors per case. Check top vectors, partner powers, the kernel threshold and the polar fit. The one-coordinate-short example includes the pure extra direction and additional direct paired inputs. The blurred family mixes two different projective measurements with the recorded second weight. It uses a real representation of a complex rotation to supply exact partners. The near-projection bound is untruncated in the table. Blanks denote inapplicable fits. An initial comparison transposed the array of maximizing eigenvectors twice, producing a shape error. The corrected code recomputes one power list per eigenvector. No experimental sampling is implied.

## Detecting insufficient dimension

Preselect three unit inputs intended to direct the signal to ports one, two and three. Test the mean normalized power in the respective port on separate runs. Under the partner model with fewer than six real coordinates the **sum of these three means is at most two**. This needs no proof that the prepared inputs are optimal. The subspace example achieves two and the paired model can achieve three.

For independent trials with outputs in $[0,1]$, 100 per setting, reject that smaller model at 1% if the observed sum exceeds $2+3\sqrt{\log(100)/600}$, approximately 2.263. This is the one-sided Hoeffding bound for the average of 300 measurements. Treat lost runs as zero for this exclusion. Add independently determined bias allowances and reserve coverage for calibration uncertainty. Calibrate total incident power and distinguish readout losses from genuine limitations of preparation. Testing other port counts after seeing the data requires a new allocation.

The same design with binary records is valid only if the tested model directly assigns these quadratic means to event probabilities. The test cannot verify the all-input partner premise or prove that six is the actual dimension. A three-dimensional real model with distinguishable axes and ordinary complex optics both pass the three high-power calibrations. Those two explanations differ in their hidden assumptions. No laboratory data were collected.
