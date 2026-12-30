# Tests for uniform directions and finite grids

[Reader](allaxes.md) · [Proof](allaxes-proof.md) · [Literature and protocol](allaxes-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B allaxes.py
OPENBLAS_NUM_THREADS=1 python3 -B allaxes_plot.py
~~~

[Sphere integrals](allaxes-data.csv) · [Finite lines](allaxes-planar.csv) · [Random receiver](allaxes-checks.csv)

Numerical integration uses polar angle with weight $\sin^{D-2}$ and direct normalization, including the discrete $D=1$ case separately. The largest discrepancy across 68 cases was below $4.2\times10^{-15}$ at tolerance $10^{-9}$. All sign patterns are enumerated for 2 through 12 planar lines. The maximizing set supplies the actual covariance. For 2 through 6 lines the [general solver](signspace.py) agrees within $10^{-7}$.

For each of ten tests, seed 5032 generates a fixed direction followed by 20,000 random bases from Gaussian matrices by sign-corrected QR. Both physical port amplitudes are propagated. Each draw contributes the conditional success averaged over outputs, reducing noise compared with a single binary detection. The largest deviation was 2.46 standard errors, below the six-standard-error diagnostic. Forgetting whether a relative $\pi$ reversal occurred, with both alternatives equally likely, reduces performance to chance. A common phase multiplying both arms has no such effect.

These sampling errors test the simulated settings average. They do not include the additional binary shot noise of a laboratory experiment. Haar control over a continuum is an idealization. Restricting the basis distribution or forgetting the chosen setting can change the problem.
