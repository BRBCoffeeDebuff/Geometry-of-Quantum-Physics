# 41K · A test of the shape restriction

[Reader](whichwave.md) · [Proof](whichwave-proof.md) · [Prior work and protocol](whichwave-protocol.md)

## An ideal measurement

Use the third Laguerre wave of the proof at width $\tau$, center zero, in a single diagonal stream. Program the preparation on the three particle and three vacancy orbitals that occur in its expansion. The target projector is a coherent sum of three replacements. A measurement of which replacement occurred destroys the cross terms. In a discrete simulator, isolate this six-orbital register with all spectators in their reference occupations. Measure the rank-one projector by a calibrated many-body basis rotation followed by occupation readout. Check the quiet spectator condition independently. The joint projection is a real extra receiver assumption. A general free orbital rotation cannot undo the entangled target.

One source swaps a single corresponding pair of orbitals and can reach $1/3$. The other uses all three rotations with $\sin^2\theta=1/3$ and their phases aligned, reaching $4/9$. In both cases count every launch, including silence, extraneous occupations, failure of a spectator check or an invalid reading. Score one only on the exact projection. The [midpoint rule](whichwave-test.csv) gives **432 or more out of 1,110 independent trials** to reject the single-replacement ceiling toward the optimal rotations. Fewer reject the ideal three-rotation prediction under this comparison. The bias allowance is .01 per rate and each one-sided Hoeffding bound is below .00998. Other shapes are controls.

Calibrate the occupation reference, projection efficiency, losses and cross terms independently. For example, dephasing three equal alternatives changes a coherent unit overlap within that sector to $1/3$. Test phase by preparing known superpositions and scanning relative phases before the blinded comparison. Imperfect spectral windows must be bounded by mode tomography. There is no claim that a finite-band traveling-wave apparatus currently performs this measurement. A classical projection of one complex waveform on another can give unit overlap. It provides neither the filled reference nor a probability law for its occupation readout. A directly prepared boson in the target mode passes with certainty. Ordinary quantum mechanics with the specified free inputs predicts the two smaller numbers.

## Reproducible checks

* [Grid](whichwave-grid.csv). Gauss–Laguerre quadrature samples the two-variable kernel directly for shapes 1–6 and 10 with two arrival times. The independent expression uses a sum of products of one-variable polynomials. At least $n$ nodes give exact polynomial inner products of degrees through $2n-2$. Translation contributes phases that cancel from singular values. The largest singular-value error there is below $3\,10^{-15}$. Coarser grids fail by dropping rank.
* [Fidelities](whichwave-data.csv). Construct the occupied columns with rotation probabilities $1/n$. Sum signed minors in the target direction. The optimized value is also checked without fixed pairing in an [unrestricted graph search](whichwave-opt.csv) with eight independent random starts per order and seed 4111. For occupied columns proportional to the graph of $Z$, normalization gives fidelity $|\operatorname{tr}(K^\dagger Z)|^2/\det(I+Z^\dagger Z)$. The solver minimizes the negative log and the resulting orthonormal columns are checked again by determinants. Orders 2–6 and 10 agree within the declared $10^{-8}$ tolerance at the best start.
* [Retained failure](whichwave-edge.csv). At order one the solver declared convergence around $1-1.1\,10^{-7}$ even at its best start. The graph misses an exactly vertical orbital at every finite coordinate. Its gradient tends to zero as the coordinate diverges. In the angular parameterization the endpoint is at 90 degrees, and direct minors give one exactly. This is a coordinate failure.
* [Unequal cases](whichwave-more.csv). The normalized sum of the first two shapes has largest squared singular value $(2+\sqrt3)/4$. Two streams with equal or 80/20 weights give .5 or .8. The table optimizes one angle for each choice of the second. The theorem gives the global bound.

Use Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. [Calculation](whichwave.py) and [figure](whichwave_plot.py) run from the root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/whichwave.py
python3 -B OpticalStates/whichwave_plot.py
~~~
