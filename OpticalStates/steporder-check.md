# Testing the order and the sign

[Reader](steporder.md) · [Proof](steporder-proof.md) · [Literature and protocol](steporder-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B steporder.py
OPENBLAS_NUM_THREADS=1 python3 -B steporder_plot.py
~~~

[Code](steporder.py) · [Plot](steporder_plot.py) · [82 rows](steporder-data.csv)

The script applies all three steps separately in each control branch and transforms eight amplitudes. It checks all probabilities against the sequential instrument products, and pair amplitudes against a four-history expansion. Tolerance $10^{-8}$ for all orders and numerical bounds. The cases include 31 tilts and ten changes of basis with seed 55516, plus the reference and both analytic controls. Deterministic inputs and a parameter sweep supply no sampling uncertainty. The table gives the untruncated cap, which can exceed one.

The ascending control ranges from zero to $5/12$ error. At $t=0.57$ the second device gives a reversed-pair rate 0.0050765625 and a full error 0.3512900025 in every order. Rotated ideal examples give zero to numerical precision. A single reversal error this large is quite detectable even though a generic positive certification is costly.

## What a lab could reject

Independently characterize the plus and minus probes, bypass phase and controlled inverses by interference against known inputs. Randomize launches, keep all missing records and bound drift across settings. For a single held-out order preselected in advance, use independent trials of the dark port and randomized pairs. With zero events in ten million of each, a one-sided binomial limit $1-(1/300)^{1/10^7}$ for each yields $q\le0.06633$. In 2,000 fresh full trials subtract $\sqrt{\log(300)/4000}$ from the observed error fraction. Reject compatibility if this lower limit exceeds the cap. The combined failure probability is at most 1% before calibration uncertainty. Use exact upper limits for nonzero rates, charge losses against the attempted exclusion and widen all bounds by independent systematic allowances. Testing additional orders requires another allocation. This is a planning calculation. Precision of the reference is a serious limitation.

A controlled unitary model predicts the same observations. Classical field amplitudes on the entire branch network reproduce output intensity fractions. Neither comparison explains a discrete amplified record, action spacing or an individual choice of path.
