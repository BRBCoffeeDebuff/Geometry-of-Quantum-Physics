# A fixed launch budget at seventeen paths

[Reader](crowding.md) · [Protocol](crowding-protocol.md) · [Theorem](crowding-proof.md)

## What would be measured

Prepare the [reference and optical paths](arcaddress-check.md) with $d=17$. Use a fresh independent baseline choice on half the trials in probability and select uniformly among the 31 nonzero five-bit parity masks on the rest. Each on setting implements a local phase $\pi H_j/(2E)$ where $E$ is the known sharp total energy. Score the target projection after retrieval as specified in 46N. Record the setting, launch flag, success, failure and all loss, counting every missed return as a failure. This single pooled binary test uses 32 configurations and a joint reference measurement. Random allocation is part of the protocol.

Compare the ideal device to **every allowed device** for which at least one path loses a mean fraction of at least half to other locations. The upper error guarantees assume the same device and trial law each run. An intermediate device can lie in neither model class. Independently calibrate the energy shell, source, coupling phases at known levels, setting isolation, timing, measurement visibility and dark, loss and reset rates. Wrong phases or an energy-dependent transfer between receivers during the delay can invalidate the inferred internal observable. The additive bias budget must cover the difference in the total pass probability from ideal controls, including calibration uncertainty. No such precision is demonstrated here.

## Exact radius and a correction

For all nonzero masks, the root-mean-square inner-product Gram matrix of the $d$ named columns is $\alpha(I+\mathbf1\mathbf1^T)$ with $\alpha=2^{k-2}/(2^k-1)$. Any two distinct nonzero binary labels are linearly independent over two elements. A quarter of all masks give one on both, half give one on either fixed label, and the omitted zero mask contributes nothing. For weights $x$ on the other $d-1$ paths summing to $s\le1$ the squared distance is
$$
 \alpha\big(1+\|x\|^2+(1-s)^2\big)\ge\alpha(1+1/d).
$$
Equality puts $1/d$ on every alternative **including spill**. An initial check using only the other named paths gave $\alpha d/(d-1)$ and failed the independent convex computation. That larger distance requires forbidding spill. The corrected identity is used in the [decision table](crowding-test.csv).

## Numerical consequences

* The 31-pattern guarantee from (1) at $w=.5$ is .0000861790. With .0002 absolute bias the conservative intervals overlap. No uniform decision is claimed at that precision. With .000001 bias, in **78,000 launches** reject ideal behavior on two or more failures. Below two, reject the stipulated gross error. The two exact binomial tails at probabilities .000001 and .0000851790 are at most .002889 and .009950 respectively. This is the only proposed rejection test. Both precision scenarios were specified before the calculations.
* At the same trial count, even the specific 17-path circular device sending half of one path to its two neighbors fails with probability only .000000197963 per launch. Its pooled rate can coincide with ideal under either bias allowance. Even with perfect calibration the expected failure count is only .01545. This comparison includes all baseline launches.
* Ideal optical predictions here are ordinary quantum probabilities. A wave calculation of the phase overlap gives the same formula for the coherent fault. Neither the coded shifts nor the reference explain a discrete amount of energy.

## Replay and controls

Use the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The [solver](crowding.py) calls the [explicit optical propagation](arcaddress.py) and produces the inputs to the [plot](crowding_plot.py).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/crowding.py
python3 -B OpticalStates/crowding_plot.py
~~~

The [array table](crowding-bits.csv) stores parity rows as strings in path order. Use all masks through $8k$ available masks, otherwise a checked subset of $8k$ distinct masks, seed $461500+d$. This is a small numerical design, independent of the asymptotic existence argument. The [distance and failure table](crowding-data.csv) covers 4, 8, 16 and 32 paths plus 5, 17 and 64 held out. The [replacement weights](crowding-splits.csv) describe fractions of the **removed half**, with indices starting at zero.

For each vertex an active set least-squares projection supplies a feasible mixture. The minimum scalar projection of all alternative displacement vectors along the resulting unit residual gives an independent lower certificate. The solver requires agreement within $10^{-6}$, checks the circle and full parity formulas and compares complex propagation with the sine formula to absolute $10^{-9}$. The duplicate control has zero radius and a perfectly hidden fault. The three-coordinate patch can actually lose to the circle at eight paths. Its asymptotic advantage says little about small arrays. Tiny signed numerical deviations around zero have no statistical interpretation.
