# Character checks and a control experiment

[Reader](sixthturn.md) · [Proof](sixthturn-proof.md) · [Literature and protocol](sixthturn-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B sixthturn.py
OPENBLAS_NUM_THREADS=1 python3 -B sixthturn_plot.py
~~~

[Spin traces](sixthturn-spins.csv) are computed by accumulating cosines of successive frequencies of each parity. The maximum discrepancy in the normalized trace through degree 10,000 was below $3\times10^{-15}$ against $10^{-9}$. Degree six shows the unmixed alias. The complete integer bound is analytic.

[All tested types](sixthturn-data.csv) and [minima](sixthturn-minima.csv) cover 1,253 diagrams, including the scalar in each size, through 13 boxes on 3 to 8 paths. Use a zero last row to remove identical determinant twists. The branching calculation interlaces rows down to two coordinates and counts frequencies. The other method takes the Jacobi–Trudi determinant using coefficients of
$$\frac1{(1-z)^{m-2}(1-tz+z^2)}$$
at pair traces $t=2,1,-2$. These standard character identities are used only in the diagnostic calculation. Both integer procedures agreed exactly on dimensions and traces, including the seven-path degree-13 holdout. The program checks every bound. Its half-turn column is normalized so that an ordinary mark costs one. No grid is counted as random trials.

[Opposite pair](sixthturn-pair.csv) gives actual dark fractions, including the unscaled half-turn rates. The ordinary **half-turn** dark rate is $2/m$, while the ordinary sixth-turn and continuous rates are $1/(2m)$. The opposite pair with a sixth turn gives $(2m-1)/(2m(m+1))$. The pair can label a path exactly by reading its two aligned coordinates.

[Proposed test](sixthturn-power.csv). Use a stationary controlled wave apparatus with three physical paths. Select independent Haar settings, retain every launch and count any ambiguous return as dark. Establish absolute rate error .002 or smaller at joint calibration failure probability .025, including mixing law, angle, common bypass phase, loss and readout, using reference sources of both specified types. A single calibrated low-frequency wave does not certify arbitrarily high orders. At least **897 dark in 5,000** rejects the ordinary mark at conditional size below .023. Power against the specified opposite mark exceeds .99999 including adverse bias. Calibration brings the overall size below .05. This one rejection concerns two engineered responses. A classical wave meter measuring an intensity ratio needs its own noise analysis. No physical effect beyond coherent interference is predicted.
