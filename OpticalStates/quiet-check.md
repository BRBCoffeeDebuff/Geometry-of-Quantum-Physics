# 40Z · Global change and local blanks

[Reader](quiet.md) · [Proof](quiet-proof.md) · [Comparison](quiet-protocol.md)

## The physical comparison

Take three filled chiral ladders with spacing $\hbar\Omega$. The first two are the receivers. Apply the full first-harmonic swap of 40Y between the third and first, followed by a real channel rotation. The resulting particle and hole directions are
$$
 u=\cos\alpha\, e_1+\sin\alpha\,e_3,\qquad v=-\sin\alpha\,e_1+\cos\alpha\,e_3.
$$
The orientation of $v$ at 45° differs from the declared one by an irrelevant overall sign in a state with exactly one pair. Compare $0^\circ$ with $45^\circ$. These are two known preparations. The final rotation mixes source and receiver, so it need not preserve the mean charge of the named ports. Both have $E=p=1$.

An instrument records the occupations just above and below each receiver's filled edge. In the ideal examples only these levels can change. Reconstruct the pattern before any reset. Include a separate source monitor for calibration of the global reference, never to select which trials enter a comparison. Count an intact receiver reference only for a complete valid local acquisition finding every tested negative level full and positive level empty. Score invalid as zero, keep missing launches, and bound unexamined higher levels independently.

| Angle | Local reference | Zero net receiver charge | Net +1 | Net −1 | Optimal local error against reference |
|---|---|---|---|---|---|
| 0° | 0 | 0 | 1 | 0 | 0 |
| 22.5° | .125 | .25 | .728553 | .021447 | .0625 |
| 45° | .25 | .50 | .25 | .25 | .125 |
| 90° | 0 | 0 | 0 | 1 | 0 |

These predictions follow directly from free fermion propagation. At 45° the particle and hole each have a half chance of appearing in the receivers. A net-current detector confuses both present with both absent. A local observer missing one channel can still see a signal most of the time. With four channels and two inaccessible directions both the particle and hole can remain hidden. The numerical fourth-channel comparison uses three receivers and one inaccessible direction, retaining the one-quarter ceiling.

**One proposed contrast.** On independent reset copies randomly interleave 418 launches per main angle. An excess of at least 53 intact local patterns at 45° over 0° rejects equal rates. Below that cut the specified contrast is challenged. The midpoint is .125 and the combined absolute mean bias budget is .02, giving one-sided risk at most $\exp[-418(.125-.02)^2]<.01$ each way. [Decision table](quiet-test.csv). No other angles or cost bounds are statistical decisions.

Calibrate energy levels and initial filling independently, test the complex channel rotation with separate sources, measure resolution and false empty or filled reports using known particle and vacancy occupations, and test recovery and leakage outside the measured levels. These contributions, incomplete cycles and any non-Slater preparation must fit inside the budget. Verifying a near-minimum overlap separately calls for an upper energy bound, including tails, and lower reference-departure bound on independently prepared copies. The statistical guarantee is conditional on those calibrations. No measurements have been made.

## Independent checks

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/quiet.py
python3 -B OpticalStates/quiet_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Generator seed 290040 for perturbations. Seven tables and one figure reproduced byte for byte in a fresh directory.

* The [solver](quiet.py) projects each occupied orbital by direct angular quadrature. For Laurent bandwidth at most $d$, the changed levels are inside $[-d,d-1]$, whose occupied inputs all come from $[-2d,-1]$. The reduced projector is pure there because every deeper level stays occupied and every higher one stays empty. Diagonalization supplies an occupied frame. Determinants of row replacements give vacuum, single and double amplitudes, including when the vacuum determinant vanishes. A separate occupancy determinant using rows of $C$ or $I-C$ after restriction gives a [receiver curve](quiet-curve.csv). Compare with a sum over all unobserved configurations in [exact cases](quiet-data.csv). Energies are also computed from the Fourier speed. The $10^{-9}$ tolerance covers all resolved tests.
* Across [150 perturbed loops](quiet-perturb.csv) up to bandwidth four, minor, trace, local blank, reference and projector errors stay under $10^{-13}$. Of these, 23 three-channel cases met $p\ge.99,E\le1.02$. The smallest computed overlap of the specified constructed transfer was about .98065, above the [proved .958125](quiet-bound.csv). No fitted reference direction was used to choose the two physical arms in the primary comparison.
* [Resolution](quiet-grid.csv) shows a genuine failure of inadequate cutoffs. A third harmonic with strength .65 costs 5.85. At depth one and six samples the occupation estimate gives .65. At depth four and six samples aliasing even pushes some eigenvalues outside the allowed interval. These are invalid calculations. At depths three and four and at least 24 samples the expected energy is recovered within tolerance.
* [Two distinct transfers](quiet-broken.csv) can form a non-Slater superposition at the exact spectral minimum. Its nonzero minor disproves a universal claim that the first excitation alone selects a pair of directions.
