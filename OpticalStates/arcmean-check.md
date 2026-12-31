# 44C · Testing the finite arc score

[Reader](arcmean.md) · [Derivation](arcmean-proof.md) · [Design](arcmean-protocol.md)

Use the [pinned setup](README.md#replay) from the root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/arcmean.py
python3 -B OpticalStates/arcmean_plot.py
~~~

[Program](arcmean.py) · [Plot](arcmean.png). NumPy seed 4403. Rotation samples reused between models are paired diagnostics, not separate trials.

## Checks

* [Chain optimization](arcmean-optimization.csv) uses SLSQP on nonnegative angles summing to $\pi$. A spread-out start resolves the minimum within $10^{-8}$ including $N=9$. From $(\pi,0,\ldots,0)$ the solver reports success at a stationary but inferior value. For $N=4$ this gives 0.25 against 0.146447. The analytic proof is independent of the optimizer.
* [Synthetic rates](arcmean-data.csv) use three-dimensional orthonormal pairs from Gaussian orthogonalization. The competing models use tensor cubes, a latitude twist by $0.2z^2$ and depth 15 of [the singular map](localangle-proof.md). Compute probabilities from output chord differences or products. At $N=9$ the smooth twist gives mean mismatch $0.030311\pm0.000008$ for 80,000 directions, one Monte Carlo standard error, against 0.030154. Its root mean squared probability error at the held-out cosine $2/5$ is 0.0164. The estimated upper bound 0.2984 is loose. Bounds in this table use synthetic sample means without a confidence correction. The proof uses population means.
* [Resolution study](arcmean-staircase.csv) changes the staircase depth and the rotation separately. At depth 15, $4Q(h)/h^2$ rises from about 1.054 at $h=\pi/9$ to $2.141\pm0.022$ at $\pi/2187$. A fixed polygonal approximation ultimately stops resolving new structure. Divergence was proved for the limiting singular map, not for any fixed mesh.
* [Hidden distortion](arcmean-hidden.csv) uses a tent of width 15° and slope increment 0.75. The direct three-setting check on 80,000 random triples uses $10^{-10}$ tolerance for triangle and perimeter inequalities. It complements the exact construction.
* [Precision](arcmean-precision.csv) budgets a 0.01 root mean squared probability error using both sides of a broken path. A preliminary estimate used the larger path count alone. Both errors can use positive increments, so we retained the more conservative root sum of the two squared counts. With six steps, the 60° target would require an upper bound on the excess below $8.13\,10^{-7}$. Even assuming no systematic error and an empirical mean exactly at the floor, the simple one-sided 99% Hoeffding design takes about $3.49\,10^{12}$ trials. At the 70/30 setting the geometric rounding term by itself fails that target for six steps. These are sufficient budgets for this estimate, not experimental lower limits.

## One comparison with finite contrast

For each fresh launch rotate an ordered pair at $h=\pi/6$ together, uniformly. Prepare at the first and analyze at the second. The ideal qubit prediction is $\sin^2(\pi/12)=0.0669873$ misses. Three independently prepared copies and the product of the signed answers give $(1-\cos^3(\pi/6))/2=0.1752405$. Classical transmission has the one-copy intensity fraction. A classical parity sampler with the calibrated binary law can reproduce the alternative. The two devices use different resources.

Include all attempts with missing or ambiguous outcomes scored as misses. Calibrate rotations, angular jitter, visibility, copy independence, readout and loss on separate standards. For combined probability bias at most 0.0108253 per hypothesis, reject the single-copy prediction toward the parity alternative for **35 or more misses in 297 independent launches**. [Exact worst-case tails](arcmean-sampling.csv) give size below 0.00963 and miss below 0.00999. All other variants are simulation controls. This tests a specific difference. It cannot establish optimality over a continuum. No laboratory experiment was run.
