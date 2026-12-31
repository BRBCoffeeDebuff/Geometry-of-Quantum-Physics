# One sphere in finite calculations

[Reader's guide](oneshell.md) · [Decisions](oneshell-protocol.md) · [Proof](oneshell-proof.md)

Use the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The [data generator](oneshell.py) and [plot](oneshell_plot.py) run from the repository root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/oneshell.py
python3 -B OpticalStates/oneshell_plot.py
~~~

* [Interpolation](oneshell-grid.csv) uses seed 4606 and 205 independent-of-fit settings per example including the endpoints and two splits within $10^{-7}$ of them. Complex coefficients from a normalized Gaussian draw generate test inputs. Products of coherent reference vectors generate the readings. Fourier extraction and Chebyshev interpolation predict the withheld probabilities at the **same strength**, 1.4. At $N=6$, 1,183 settings give maximum error $2.2\,10^{-14}$ or less. At 1,800 it is still below $5\,10^{-14}$. These tests check interpolation. The proof supplies uniqueness away from the shell. No nonlinear numerical recovery outside the shell is inferred.
* **Failed run retained.** Reversing the wrong triangular array axis admitted total excitations above $N$. The first comparison failed by .0177 for $N=1$. The corrected generator explicitly checks support. The original inputs are retained as the wrong-cutoff column. At $N=6$, too few splits give error above $10^{-7}$, too few phases above .001 and losing the common phase above .10. These examples reject the tested reconstructions, without proving minimality.
* [Mixtures](oneshell-data.csv) use direct factorial probabilities, 101 splits and three strengths. The difference polynomial is checked within $10^{-14}$. The same table gives the blank and first excitation for a trial at strength one.
* [Cost bounds](oneshell-cost.csv) use 220-digit decimal arithmetic for small differences, with independent bounded scalar optimization of the sum of squared differences of outcome square roots. Relative error in the optimal strength was below $2\,10^{-7}$ for all reported cases. The last column is the base-ten logarithm of the unrounded necessary budget on the unit sphere. [Random directions](oneshell-directions.csv), seed 4626, use 2,000 powers and angles per row and two splits, including the held-out excitation numbers 32 and 64. None beat the analytic optimum. Grids and draws here represent numerical comparisons only.

## What the instrument could do

Choose between blank and $|1,0\rangle$, with all other degrees of freedom matched. The full reference in path one gives the same ideal quiet probability $1/e$ at unit strength. Simply move it to path two and measure joint silence with gated threshold detectors. Conventional loss of the single excitation gives $e^{-t}(1-\eta+\eta |z_1|^2)$ before dark events, where $t$ is calibrated **after** losses and $\eta$ is the single-particle transmission including detection. For blank the rate is $e^{-t}$. Independent dark events multiply both by the quiet probabilities. A classical coherent pulse at unit strength in the first arm gives $e^{-2}$ with this second-arm reference and no loss, different from both. A reference-strength error or false herald can imitate a change of preparation.

Use blocked gates for dark calibration, known references for brightness and leakage, independent source diagnostics for $\eta$ and multiparticle contamination, and sufficient time for recovery. Retain every scheduled launch including no light and simultaneous responses. Monitor drift and reserve at most .01 absolute residual bias per hypothesis, as [specified](oneshell-protocol.md). This gives [bounds](oneshell-test.csv) of at least .34987 for blank and at most .03977 for a single excitation. In 96 independent trials, **19 or more** joint silences reject the single-excitation description and **18 or fewer** reject blank in the two-model decision. Hoeffding at the unrounded midpoint bounds each directional error by .01 under the calibration assumptions. It is possible for both models to fit poorly. The other settings are numerical checks with no separate rejection decisions. The high-excitation resource bounds assume ideal instruments. A false silence spoils an exact null.

This finite test contrasts known source descriptions. It cannot validate an unbounded pure-state promise or demonstrate physics beyond the conventional optical model. See [46G](dimsphere.md) for what the full surface can do under a trace bound.
