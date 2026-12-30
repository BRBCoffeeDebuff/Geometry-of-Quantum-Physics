# Reusing the reserve with two independent messages

[Reader](repaid.md) · [Proof](repaid-proof.md) · [Literature and protocol](repaid-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B repaid.py
OPENBLAS_NUM_THREADS=1 python3 -B repaid_plot.py
~~~

[Cycle results](repaid-data.csv) · [Complete energy paths](repaid-branches.csv) · [Rank tests](repaid-rank.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 54013 for the projection stress tests.

At $d=2,3$ and $L=2,3,5,8,13,32$, construct distinct sender and receiver tables. Check local energy and isometry on the occupied columns. Evolve half of one Bell pair, retain its output, and evolve half of a second independent pair with the same resource. The final joint overlap with both pairs and the original reserve is one to $10^{-9}$. The code keeps every number, reconstructs the distribution from the amplitudes and checks its mean and vacuum fraction. With a uniform random phase from the $L+1$ roots inserted on the first field the one-use joint overlap is $\sum_n P_n^2$. This follows independently because paths with different number acquire distinct phases and their target contributions are $P_n$. The numerical average agrees to $10^{-9}$. A phase ramp on one share after return preserves both local marginals but makes the joint resource orthogonal to the original. Local tests alone miss this change.

For 24 combinations of dimension and lowest-block rank at weight 0.4, directly compute the best subspace overlap by singular values. Compare the eigenweight formula and 3,072 randomly oriented subspaces. All respect the bound within $10^{-9}$. This tests the geometry. Physical protocols need not realize an arbitrary subspace optimizer.

### One possible test

Start with $d=L=2$, a shared equal one-excitation superposition, trusted independent Bell input and a sharp single-step fresh supply. In calibration trials check source columns, energy spectra, mode purity, spare inputs, phase stability, detector linearity through two photons, darks and loss. Swap in a field counter on separate launches. The predicted probabilities are 0.25, 0.50 and 0.25. On intact cycles read the final store and compare the joint projection onto the Bell output and returned two-site resource with and without a randomized field phase. This requires a joint check of the reserve after transmission, outside the one-way protocol. All failed preparations after the herald, misses and incomplete cycles count as failures. Check second use on sacrificial repeats.

Predeclare the one-cycle change in joint overlap, predicted $1-0.375=0.625$. Direct delivery with two one-photon modes gives zero change under the same common field phase. Use 1,024 independent cycles per arm. Assuming total bias at most 0.02 per arm from independent calibration, reject the specified cycle if the difference differs from 0.625 by more than $2(0.02+\sqrt{\log(400)/(2\cdot1024)})<0.149$. Conditional family error at most 1%. Number and reuse checks are diagnostic. A null challenges this implementation and may reflect phase drift. Ordinary coherent quantum evolution predicts the full change. For a separate test of the robust inequality, a 4% zero-receipt rate requires joint overlap at most 99% here. That precision needs a different design. Neither test is evidence that an instrument has selected a permanent outcome.
