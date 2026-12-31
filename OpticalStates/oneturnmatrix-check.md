# Fourier, derivative and occupied-level checks

[Reader](oneturnmatrix.md) · [Proof](oneturnmatrix-proof.md) · [Literature and protocol](oneturnmatrix-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B oneturnmatrix.py
OPENBLAS_NUM_THREADS=1 python3 -B oneturnmatrix_plot.py
~~~

[183 rows](oneturnmatrix-data.csv) · [Code](oneturnmatrix.py) · [Plot](oneturnmatrix_plot.py)

**Numerical methods.** Use a fixed 70/30 rotation, except for the six-channel held-out mixer with seed 55718. First compute the surface cost and signed matrix by Fourier coefficients. Compare with the integral of the differentiated matrix using exact product and chain rules. Independently propagate each occupied wave in time and project onto a window of levels $[-D,D)$, using an input buffer down to $-2D$. This calculation starts from the prescribed mixer, without using the winding or fitted direction. For output occupation matrix $Q$, the probability that every observed negative level is occupied is $\det Q_{--}$. Its product with the Schur complement $Q_{++}-Q_{+-}Q_{--}^{-1}Q_{-+}$ gives the positive occupation matrix weighted by that event, by the bordered determinant identity. Tracing out positive levels estimates the unnormalized matrix in the proof. In a finite window occupations can leak from either edge. The trace of this estimator need not equal the one-particle probability until those errors vanish.

The derivative error is a Frobenius norm. The sea error is the greater of the matrix norm and cost discrepancy, using the observed mean particle plus hole counts. Clean denotes no holes. Failure denotes one minus the top eigenvalue of the weighted channel matrix for degree one. Distance is half the absolute eigenvalue error of the signed matrix from the closest pure projector. Entries around $-10^{-14}$ for a failure probability reflect roundoff. The 51-point plot scans only use the short Laurent polynomials, already resolved at depth eight.

**Refinement.** Mesh sizes 64 through 1,024 test the angular calculation separately. Holding 512 angles fixed and increasing the depth from 4 to 48 for the displaced zero $.32+.44i$ reduces the sea error from .01535 to below $10^{-13}$. At depth 32 or more the declared tolerance $10^{-8}$ passes for all nine drives. These grids are deterministic. They do not count as physical trials.

| Drive | Surface cost | Signed distance | Failure including extra pairs |
|---|---:|---:|---:|
| One turn, including the displaced clock | 1 | 0 | 0 |
| Rotate the active channel with squared strength .02 | 1.04 | .040 | .0396 |
| Rotate two other channels at the same strength | 1.04 | .020 | .0200 |
| Modulate the first phase by $.42\sin(2\theta)$ | 1.08724 | 0 | .04360 |
| Six channels with five rotations | 1.12813 | .01638 | .06974 |

In the spectator check the smallest circulation eigenvalue is −.02. With the phase modulation all signed weights remain exactly ideal even though extra pairs are possible. Reversal, two positive shifts and a constant mixer give winding −1, 2 and 0. They are controls outside the theorem.

**What would an instrument measure?** On an engineered time-dependent network, use phase-referenced probes on each input to reconstruct the complex scattering rows, including unobserved exits if possible, and infer circulation from the boundary derivative. An independent probe of the time reference, bandwidth and unitarity is necessary. On an electronic implementation calibrated spectrometers must measure the actual excess charges, including holes, in both outputs on independently prepared ladders. A source or reservoir must supply the compensating charge. A finite closed ladder conserving particle number cannot acquire one net electron. An empty lower edge in a truncation is not such a source. Record temperature, missed starts, multiple excitations, finite bandwidth, dark events and resets. The calculation compares the two readings conditional on their premises. They are different measurements and neither implies a photon count.

**Illustrative discriminator for the failed local-deposit claim.** If someone identifies the two local circulations themselves with each individual net receipt, the 70/30 example predicts $(.7,.3)$ every time. The filled model predicts a vertex every time. With a separately calibrated analog meter in units of the elementary charge, score one only within .10 per coordinate of either vertex in a valid trial, zero on failure. Calibration including repeatability of the drive must bound the probability of invalidity or error above .09 per coordinate anywhere in the two readings by .05 jointly. Include all failures. Then the two hypotheses give mean at most .05 and at least .95. On 16 independent launches classify as vertex at nine or more successes. Each error is at most $\exp(-2\cdot16\cdot.45^2)<.002$ conditional on calibration. This is one proposed comparison, with no postselection. Calibration from a thresholded count alone would assume the conclusion. A null result concerns this apparatus and the proposed receipt identity. Neither outcome tests the absolute origin of the action scale.
