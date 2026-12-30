# Distinguishing two hidden energy accounts

[Reader's guide](splitloss.md) · [Prior results and design](splitloss-protocol.md) · [Theorem](splitloss-proof.md)

## Independent calculation

Run in the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No random draws.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/splitloss.py
python3 -B OpticalStates/splitloss_plot.py
~~~

The [generator](splitloss.py) exponentiates two antisymmetric hopping matrices on **all** three-mode occupations of a fixed total. It groups outgoing amplitudes by the two hidden occupations, traces those modes and resolves the lamp bit. The comparison solver separately uses the analytic binomial loss operators. No loss probability steers the first evolution beyond the two physical rotation angles.

* [Instrument](splitloss-channel.csv). For optical sectors through 1, 2, 3 and 6 excitations we compared every matrix unit by assembling the full Choi matrices. Largest unitarity error below $10^{-13}$, largest absolute entry error for the channel with bit and the individual transfer blocks below $1.6\,10^{-14}$. Perfect transmission, total loss and both extreme routings are included. Changing transmission from .30 to .32 changes at least one entry by .02 for the one-excitation cutoff.
* [Local energy](splitloss-local.csv) and [one-excitation probabilities](splitloss-data.csv). The meter distribution varies even where the full visible instrument agrees. For the [figure](splitloss_plot.py) only, negative residuals at the scale of floating point roundoff are visually negligible. The grid represents settings, never independent data.
* [Coherent input](splitloss-pulse.csv) of mean 1.6. Number readouts allow independent Poisson weighting of the evolved sectors. For share .8, raising the cutoff from 3 to 10 to 18 reduces the maximum rate error from .07832 to $1.03\,10^{-6}$ to below $2\,10^{-14}$. The missing Poisson mass bounds the truncation bias up to numerical roundoff. A classical wave with Poisson detection gives the same coherent-input rates. For an incident wave of fixed energy $\varepsilon$, ordinary splitting gives deterministic energies $.30\varepsilon$ in the exit and $.14\varepsilon$ or $.56\varepsilon$ at the meter. A binary quantum loss with the same means has a different distribution. These are different input and readout models.

## A calorimeter test

Use one independently characterized resonant excitation with energy $\varepsilon=b\omega$ per scheduled trial. $b$ and $\omega$ must be calibrated independently of the deposit histogram. Take an energy reading on the named body relative to its prepared ground value at the capture endpoint, before leakage or amplification. Use the same gate for the outgoing counter and the lamp. Monitor the support on calibration runs. Log the lamp, outgoing field result, local energy, dark or missing records and power-supply work. Count the frequency of a local indication above $\varepsilon/2$ **per launch**, including misses, independent of the lamp. A lost record is coded as no indication and included in efficiency. Do not silently exclude coincidences.

Calibrate optical transmission by independent power and number measurements, the two prospective routing fractions with separate accessible calibration paths, and energy response and false indications with known injections and blocked gates. Validate the full gate including timing, recovery, background heating, mode width, preparation impurity and leakage into the support. A missed initial excitation or heat escape mimics poor routing. The stipulated .015 bias allowance is a requirement on residual probability error, not an established sensitivity.

For the low-routing device the upper probability is $.72(.22)(.95)+.002+.015=.16748$. For the high-routing device the lower is $.68(.78)(.90)-.015=.46236$. At the [midpoint .31492](splitloss-test.csv) Hoeffding's bound gives **106 independent launches**. At least 34 above-threshold indications reject the low model and at most 33 reject the high model in this two-description decision. Each directional error is bounded by .01 under those envelopes. Other occupations and routings are numerical controls only. Both descriptions may be poor. A real thermal detector may lack a nondestructive capture endpoint, in which case the proposed gain cannot be claimed from the bit alone.

The expected difference is a difference of ordinary instruments. It is not a prediction against quantum mechanics.
