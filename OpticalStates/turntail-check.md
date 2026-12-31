# What survives finite bandwidth?

[Reader](turntail.md) · [Proof](turntail-proof.md) · [Literature and protocol](turntail-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B turntail.py
OPENBLAS_NUM_THREADS=1 python3 -B turntail_plot.py
~~~

[79 rows](turntail-data.csv) · [Code](turntail.py) · [Plot](turntail_plot.py)

The program evaluates the two local speed integrals by differentiation, then computes the two kinds of filling by Fourier sums. Independently, it propagates a buffer of occupied modes and restricts the output projector to a level window as in [57S](twoturnmatrix-check.md). For the first channel block $C$ in that window the variance is $\operatorname{tr}(C-C^2)$ by the occupation determinants. This calculation is independent of the harmonic formula. After an all-filled check on the measured negative levels, the Schur complement and the probability of that check give the unconditional split score. It converges as the levels are included. We keep invalids. The error column is the largest absolute difference in the three variance checks and the hole mean. Mesh-only and tail rows omit the direct count. Formula is the 57S prediction, proxy is the score from the transformed analyzers, and lo and hi are bounds clipped to the unit interval. There are no sampled experiments.

| Check | 57S formula | Corrected score | Direct split |
|---|---:|---:|---:|
| Opposite roots | .78667 | .78667 | .78667 |
| Common ripple | 1 | 1 | .97113 |
| Opposite ripple | .77778 | .97921 | .96987 |
| Coupled rotation | .69406 | .85292 | .82170 |
| Matched clock readings, 16 ripples | .78667 | .97782 | .96036 |

The common and opposite controls use unit velocity modulation. The coupled rotation applies a second harmonic mixing of squared strength .09 after the matched phases. At 16 cycles and 1,024 angles, vary the level depth from 12 to 160. Final check rows agree within $10^{-8}$ and all resolved direct splits lie within the predicted intervals. At 64 ripples with 2,048 angles and depth 320, the error is below $4\times10^{-12}$. For the remaining higher frequencies only boundary quantities are plotted. The limiting statement uses the proof.

**Failed mesh.** At 16 samples the sine of the 16-cycle ripple vanishes at every sample. Its derivative does not. Both the inferred mean and the interval can be wrong. With 16 ripples the estimated mean holes changes from zero on the 16- and 32-point meshes to .0390347 at 64 points and .0390222 at 256 and 1,024. Reproducing a discrete table twice cannot exclude other invisible harmonics. Without an independent bound on omitted modes with their frequency weights, withhold the interval claim for an uncharacterized instrument.

**Possible comparison.** Use the same level, charge and recovery calibration as [57S](twoturnmatrix-check.md). Compare the opposite-root drive with the 16-ripple matched drive on fresh independent filled inputs. Choose a Pauli basis uniformly each time, recording a success only for a clean split and retaining every start. The interval gives a difference of at least .1521 before experimental errors. If independently bounded combined systematic error between arms is .02 or less, use 1,600 starts per arm and reject equal clean-split means only for matched minus reference above .076. Hoeffding gives false positive and missed prediction bounds below .007 each conditional on calibration, since $\exp(-1600\cdot .056^2)<.007$. Include time resolution, source purity, shot-to-shot variation, measurement loss, blind periods, unobserved levels and speed calibration. Calibrating the drive includes bounding its unobserved derivative spectrum. This is one test of a proposed clock extrapolation. Conventional electron physics predicts the discrepancy. A failure would challenge the extrapolation or apparatus assumptions, and would not measure a photon action scale.
