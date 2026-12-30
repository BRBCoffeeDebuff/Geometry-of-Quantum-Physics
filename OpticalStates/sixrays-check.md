# A test using two arrangements and four phase preparations

[Reader](sixrays.md) · [Proof](sixrays-proof.md) · [Protocol](sixrays-protocol.md)

## Comparator and measurement

On every launch choose a trusted equatorial qubit uniformly from the four directions $u=\pm x,\pm y$ with no side information. Supply one copy to the three-output device. Randomly choose one of the two orientations after the candidate classical message would have been made. Use balanced two-path projections on the three outputs and record the full triple of signs or any incomplete, late, multiple or absent registration on the launch clock. No launch is dropped. Compare the specified quantum channel with **any one prior measurement and later classical decoder**. The two settings and one score below form the proposed primary test. There is no measured dataset.

For complete directional records form $S=2u\cdot n-(2c-1)$ with $c=\cos(15^\circ)$. Assign zero to all other records. Since $E[u]=0$ and $2E[uu^T]=I_2$, the mean score is the $Q-(2c-1)A$ of the proof. The classical ceiling is $1-c=.0340742$. The ideal quantum mean is .0638891, gap .0298149. At independently calibrated reader efficiency .98 and transverse visibility .995 the forecast mean is .0557200. All quantities are dimensionless. Untrusted setting-dependent classical readout errors are covered by the classical ceiling if no side channel reveals the input.

## Illustrative precision budget

For the .98, .995 design take **791,613 independent launches**. Reject the classical hypothesis for mean score above
$$1-c+.005+4\sqrt{\log(100)/(2N)}.$$
A range of four and Hoeffding's inequality give one-sided size at most .01 if any excess due to imperfect preparation and leakage is bounded by .005. Allow a separate .005 downward forecast error. The [design table](sixrays-design.csv) uses $N=\lceil 8(\sqrt{\log100}+\sqrt{\log10})^2/(\mathrm{gap}-.010)^2\rceil$ when the gap exceeds .010. This gives at least 90% power under the forecast. Other rows are sensitivity calculations, not additional rejection opportunities. If the prerequisite tolerances fail, this forecast does not apply.

Independently characterize the source states, including extra modes, by tomography and launch diagnostics. A trace-distance error at most .00125 on the entire supplied system would by itself cost at most .005 in score. A leaked phase label or a second copy invalidates the test. Verify independence and timing of the random choice. Use separate calibration of phase references, transfer maps, path balance, loss and invalid patterns, dark windows, background and recovery. Keep raw local timestamps and missing records to check drift and setting leakage. A low score alone cannot identify which component failed. A high score rejects the specified classical replacement given the trusted input. Ordinary quantum mechanics predicts the high score.

## Reproduction

In OpticalStates with the [pinned environment](README.md#replay) run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B sixrays.py
OPENBLAS_NUM_THREADS=1 python3 -B sixrays_plot.py
~~~

[Pulled-back effects](sixrays-effects.csv) and [266 input comparisons](sixrays-inputs.csv) including seed 4921 agreed within $2.3\cdot10^{-16}$. Reversing the assigned directions missed by .3125. [Parent check](sixrays-bound.csv) reconstructs the joint effects, checks eigenvalues, and separately optimizes over a grid of 24 hidden directions and all 49 ordered outcome pairs at ten rates. The finite optimization is a lower bound on attainable visibility. It matches the analytic ceiling within $10^{-10}$ and returns one for repeated settings. Four tables and one figure replayed byte for byte. No inference treats grid points as experimental samples.
