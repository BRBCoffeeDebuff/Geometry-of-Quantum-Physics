# Testing a third-step receiver

[Reader](thirds.md) · [Proof](thirds-proof.md) · [Literature and protocol](thirds-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B thirds.py
OPENBLAS_NUM_THREADS=1 python3 -B thirds_plot.py
~~~

[Constructions](thirds-data.csv) · [Level contributions](thirds-levels.csv) · [Dimension scan](thirds-rank.csv). Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Seed 54015. The program reuses the tested one-step tensor from [54L](commonstore.py). It builds the other two blocks from the tripartite coefficients and spectral factorizations of the deficits.

For $a,b$ equal to $(3,4),(5,6),(8,10),(6,8)$ the last two include additional equal-weight spectator labels. Check normalization, every energy transition, both full product marginals, the encoding and decoding Gram matrices and all complex amplitudes after two uses. Independently contract the original normalized tensor with the decoder for an entangled input. The largest discrepancy is below $2\times10^{-15}$. The 252 dimension checks are necessary inequalities only. The first implementation simply transposed the two register labels for row 1. That failed local energy conservation. Reversing the energy order on both sides fixes it. Equal ranks still fail the analytic test. Changing relative phases leaves energy probabilities alone and spoils the joint projection with the original reader.

### Prospective comparison

Prepare the specified 18-term shared state and a trusted Bell pair. Independently calibrate the receiver and sender transitions, the absence of auxiliary paths, reserve phases, per-mode efficiencies, spectral spacing, source errors, residual inputs and meter response. Use independent sacrificial runs to check the field distribution and energy balance. In the intact runs test the Bell pair, returned reserve and receipt jointly. Flag components outside the specified decoder range and count every failed gate or missed trial. Verification of the shared state can be done jointly after the protocol.

The primary comparison is the drop in joint success when an independent fair random sign multiplies all one-photon terms. A sign reversal has target amplitude $1/3-2/3=-1/3$, so the randomized pass rate is $5/9$. Direct transport in a fixed one-photon sector gives no change. The earlier three-quarter model gives $5/8$ after randomization. With 16,384 independent launches per arm and absolute total bias at most 0.005 per arm verified independently, reject this specified two-thirds apparatus if the change differs from $4/9$ by more than $2(0.005+\sqrt{\log(400)/(2\cdot16384)})<0.038$. Conditional false rejection at most 1%. This is a test of an engineered realization. Standard quantum theory predicts the same rates. No joint error budget across different notes is claimed.
