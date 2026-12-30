# Checking the vacuum comparison

[Explanation](vacuumtest.md) · [Derivation](vacuumtest-proof.md) · [Protocol](vacuumtest-protocol.md) · [Solver](vacuumtest.py) · [Figure](vacuumtest_plot.py)

Run from the root with the [optical environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/vacuumtest.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/vacuumtest_plot.py
~~~

* [Overlaps and bounds](vacuumtest-data.csv). The classical columns optimize over previously shared classical instructions and fixed quantum readouts. Missing values denote an infeasible .8 full rate or an inapplicable .75 bound. At unit normalized action and zero dark response even the full rate cannot exceed .63213. At 4 and 10 the reduced overlap falls below .75. The listed value 3.856799 is a numerical crossing, not used to certify the allowed interval.
* [Direct photon expansion](vacuumtest-expansion.csv). Normalize the square roots of Poisson weights from 1 to the cutoff, then dot the resulting vectors. At $\mu=10$ the error drops from .286 at 8 terms to below $4\times10^{-9}$ at 32. The 64-term results agree within $10^{-10}$ throughout. Tail mass and numerical overlap error are listed separately.
* [Receiver matrices](vacuumtest-matrices.csv). Seed 4518. Use complex Gaussian matrices followed by QR to build independent projectors and draw pure memory states including unequal local dimensions. Scale the vacuum rows before QR to generate a range of dark responses. Evaluate the joint amplitudes without invoking the analytic bound, then check it with tolerance $10^{-9}$. At exact darkness the scaling identities agree within $10^{-10}$. The randomized checks include relative phases beyond the aligned optical example. They are numerical validation, not optical trials.
* [Controls](vacuumtest-controls.csv) use the physical projections of 45P. At reduced overlap .75 with $|x|=.1,|y|=.45$, the input full rate .792 and .05485610 doubles saturate the scaled entangled bound using a shared coin. A setting label allows perfect full responses, zero darks and zero doubles. The marked apparatus is no longer described by the three probes. [Small dark rate control](vacuumtest-dark.csv) checks the square-root response and the conservative floor for $r=.8$.

## One prospective decision

Use independent externally triggered launches, source stabilized within the calibrated input model, settings interleaved at random, two raw threshold bits and timestamps on every launch. At the two full settings keep both the illuminated and idle detector readings. The idle input must have exactly the same mode content as the trusted vacuum apart from the analyzed detector backgrounds. At balance measure the fraction of **all** launches with two reports. Isolate control lines and phase references, characterize spectral and temporal overlap independently, separate launches beyond recovery, and keep misses and out-of-window events in the audit. Treat out-of-gate reports consistently as absent in the prespecified gate. Investigate unconditional dependence on remote settings at unchanged local inputs before interpreting any result.

Use the [45P reference table](halfway-record.csv). With efficiency .8, independent dark probability .0002, and a mixture of one photon with up to 1% two photons, $r\ge.80004,\ d=.0002,\ C\le.00336$. The ordinary coherent alternative with threshold efficiency .8 has $r=1-(1-.0002)e^{-.8\mu}$ and $C=[1-(1-.0002)e^{-.4\mu}]^2$. Only the reference uses independent dark events. The null allows correlated quantum detector memory within a launch. Require up to .002 absolute bias on each of the three measured rates, in addition to the input calibration in the proof. A power meter alone cannot verify purity or rule out a distinguishable label.

**Rule.** Use 5,200 launches per setting, 15,600 in total. Reject the stated local product-probe model only if all three inequalities hold
$$
 \widehat r\ge .784,\qquad \widehat d\le .004,\qquad \widehat C\le .0093.
$$
The first two estimates each use 10,400 bits, the third 5,200. Do not combine these counts as independent across columns.

**Why this controls error.** Under the model, $r\le.769$ or $d\ge.0083$ or $C\ge.01596$, since otherwise the [noise bound](vacuumtest-proof.md) exceeds .01596. At least one comparison therefore has a true adverse mean, after allowing bias, of at most .771 for the bright rates, at least .0063 for darks, or at least .01396 for doubles. For a Bernoulli tail with threshold $p$ and limiting mean $q$ use $\exp[-N D(p\Vert q)]$ with binary relative entropy in nats. This also bounds sums of independent, unequal Bernoulli variables by concavity of the log moment generating function in the success parameter. Use the **maximum** of these three upper bounds since rejection requires all comparisons. For the photon reference a miss needs just one adverse fluctuation, so sum the three tail bounds using .79804, .0022 and .00536.

[Design table](vacuumtest-test.csv). False rejection is below .00960, reference miss below .00605. At 5,000 per setting the first guarantee misses .01. The design was optimized against model probabilities only, with no laboratory outcomes. This is a single proposed decision. It takes more than the earlier 7,500 launches and addresses a different calibration range. A violation would exclude this combination of input states and readout assumptions. It could not distinguish a wrong preparation model from incorrect isolation or a failure of standard quantum theory by itself.
