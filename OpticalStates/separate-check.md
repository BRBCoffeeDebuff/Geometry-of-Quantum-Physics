# Three splitter settings with independent phase choices

[Reader guide](separate.md) · [Protocol](separate-protocol.md) · [Proof](separate-proof.md) · [Solver](separate.py) · [Exact checks](separate_exact.py) · [Plot](separate_plot.py)

From the repository root in the [optical environment](README.md#replay), run with assertions enabled.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/separate.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/separate_plot.py
~~~

## Independent tests

* [Optimizing threshold mixtures](separate-data.csv) finds a candidate supporting line by a lower convex hull. The finite best-response limit then checks that omitted thresholds cannot help. The [coefficient table](separate-vertices.csv) and rational Taylor check prove the main example independently of the floating hull. At $\mu=1$ the full-rate optimum includes a station that fires on vacuum, allowed in this comparison.
* [Linear program](separate-lp.csv). Group all numbers at or above cutoff $n$ into one symbol, keeping their exact mass. Use arbitrary binary marginal probabilities for every symbol and a separate coincidence variable for every pair. Its lower constraints are sufficient since the minimum is jointly attainable. No threshold or quantum optimizer enters this program. At $\mu=3.8$, two as cutoff gives .24500, four gives .15562475. At 32, numerical deviation is below $10^{-8}$. Explicit enumeration of every pair of binary lists at cutoffs two and four separately checks the supporting score. Additional means 1.7, 4.4 and 6 test other edges. These deterministic checks have no sampling uncertainty.
* [Common turn](separate-common.csv). Directly multiply the phase-sensitive probabilities at 32 equally spaced angles. Only the first two harmonics enter the product so quadrature is exact apart from rounding. [Finite phase comparison](separate-phase.csv) instead explicitly constructs density matrices up to number 63 and diagonalizes their difference. The Poisson tail at the largest mean is below $3\times10^{-54}$, giving a negligible square-root error. The experimental guarantee uses the analytic tail bound.
* [Full records](separate-record.csv). The exact extremizer uses its designed responses including losses and has no added dark mechanism. The other rows use the [45R reference model](vacuumtest-check.md) with efficiency .8 and dark probability .0002. Each row keeps every launch, including silence. The one-photon and up to 1% pair references have $r-C\ge.79827$. A conventional phase-insensitive coherent counter at mean 3.8 gives about .342. Both the coherent and photon counter predictions follow from ordinary quantum optics.

## Instrument and rejection rule

Use a pulse and splitter as in [45R](vacuumtest-check.md). Privately choose one of 18 equally spaced phases independently in each outgoing arm on every launch, independent of the setting, source and receivers. Apply the operation to the entire occupied pulse. Check for unshifted sidebands, shared control leakage, a correlated incoming phase reference and any variation of waveform or transmission with the phase. Characterize the actual phase distributions, each modulator and gate independently before counting. No power calibration alone establishes a product of coherent probes. Use the same local reference arrangements for full and half settings.

The one declared score is $r-C$. The following upper limit applies for fixed $\mu$ between 3.79 and 3.81.

1. Use $k=1$. Four is a valid upper cutoff throughout. For each pair use full upper tails at 3.81 and half upper tails at $3.79/2$ in the subtracted product. Monotonicity in the mean gives an upper bound. [Integer and rational checks](separate_exact.py) give maximum below .647468.
2. The finite alphabet adds at most .000502. Reserve another .001 on this score for residual phase imperfections. This can be met for example by total variation distance below .0005 for the actual pair of phase controls from the desired distribution in each setting if the phase values are exact, all other preparation data fixed and no labels escape. For angle errors use trace distance of the actual averaged states, or a calibrated upper bound. The rounded null limit is **.649**. Failure to justify this allocation voids that limit.
3. Independently allow .002 systematic error on each measured probability including the reference, so .004 on the score. Randomly interleave 750 independent launches per setting, with gates separated beyond recovery. Record timing, idle readings, misses, and simultaneous reports. Check for remote effects on unconditional singles in separate fixed-local-input controls. Reject only if $\widehat r-\widehat C>.7235$. With $n$ launches per setting the three independent sample means have weights $1/2,1/2,-1$. The one-sided Hoeffding error for gap $g$ is at most $\exp[-2ng^2/1.5]$. [Design table](separate-test.csv) gives false rejection below .00695 and reference miss below .00669. The 650 design fails both .01 targets. Only one decision is proposed. The other threshold pairs, phase counts and mean values are theory checks.

The score uses **2,250 launches** after calibration. The [earlier 15,600-launch design](vacuumtest-check.md) allowed phase-sensitive responses without adding these modulators. They have different assumptions and use different concentration bounds. The sample comparison is between sufficient designs, not supposed optimal sizes. The result tests the specified classical optical preparation and isolation assumptions, with quantum readout. A violation alone would not identify the source, prove an action quantum or contradict quantum mechanics.
