# Recovering order probabilities by phase scans

[Reader](onearm.md) · [Proof](onearm-proof.md) · [Literature and protocol](onearm-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B onearm.py
OPENBLAS_NUM_THREADS=1 python3 -B onearm_plot.py
~~~

[Fourier and explicit probabilities](onearm-data.csv) · [Conjugate factors](onearm-conjugate.csv) · [Overlap circles](onearm-circles.csv) · [Code](onearm.py)

The program samples the exact predicted return on a phase grid longer than the polynomial degree, recovers every coefficient by discrete Fourier transform and compares with the multinomial formula. Seed 5210 supplies a random four-mode basis at order five. The largest error over the 78 retained coefficients was below $2\times10^{-16}$. Off-support coefficients are checked too. A 32-angle circle integral verifies the first negative amplitude for one conjugate pair. The large-order tests use longer scans to prevent aliasing and a second computation using differences of binomial variables. The numerical tests verify the consequences and controls of the proof. They do not establish the starting assumptions.

**A discriminating example.** On a 75/25 mixer at total order two the $k=1$ alternative has probability 0.10546875 at order minus one on the dimmer arm. A calibrated signed-order detector could reject that particular alternative with zero such outcomes in 30 independent launches, since $(1-0.10546875)^{30}<0.04$. Count missing or untrusted launches against rejection. This ideal comparison requires reliable sensitivity to negative order, or a coherent phase reference and a spectral cutoff for Fourier recovery. At a balanced mixer $k=1024$ gives only 1.755% on that same line. Finite resolution is a serious limitation. Conventional nonnegative number measurement already excludes negative orders by its premise. No physical negative-energy particle is being proposed.
