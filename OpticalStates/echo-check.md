# 36U · Measuring a repeated drive

[Picture](echo.md) · [Proof](echo-proof.md) · [Predeclared tests](echo-protocol.md)

Prepare a single calibrated blank mode. Apply two identical powered stretches of gain two with a controlled passive rotation between them. Verify the gain and angle using independent weak waves, both real components and multiple amplitudes. A direct gate test counts the quiet fraction in a fixed window after both stages, including every launch. The [known two-amplifier experiment](echo-protocol.md) motivates the controls. This particular simulation contains no experimental data.

## Primary and separate calibration

For one blinded fixed transmission family use **zero intervening rotation**. The conventional pure squeeze has net gain four. Its zero-count probability is $8/17=.470588$. If the measured state includes one common final power transmission of one half, the predicted rate is .524379. The ideal wave-label model with no excitations at blank gives one. For the two stipulated alternatives choose half above .497484 and full otherwise. For each, Hoeffding at .002 absolute bias and .01 directional risk gives **3,716 independent launches** from $\log(100)/[2(.0537906/2-.002)^2]$ rounded up using unrounded rates. See [decision](echo-test.csv). An incorrect classification challenges that calibrated recipe. Other sources may fit neither. A larger quiet fraction alone cannot establish a unique loss mechanism.

For an independent predictive test determine $b=a(2-a)$ from the single-drive quiet rate $P$ using $4(P^{-2}-1)/(g-1/g)^2$. Predict the two-drive rate at $.31\pi$ by [step 4](echo-proof.md#4-every-word-and-every-available-input). With $a=.5$ the input rate is .838628 and the new prediction .738608. Intervals on $P$ and $g$ should propagate before deciding how much precision is available at another setting. At $a=1$ and .99 the single rates differ by just $1.44\,10^{-5}$. No power claim is made for resolving that gap. Diagnostic scans are not extra confirmatory tests.

## What can fool the apparatus

Place losses explicitly. Four percent power loss between two ideal operations in the half-transmission example lowers the perfect peak to .989045. Changing only the second gain to 1.9 gives .999014. Keep pump depletion, angle drift, timing and detector efficiency separately monitored. Calibrate dark counts, idle-port light, recovery and missed windows. Recheck the entire displaced quiet curves for the two randomized recipes. Retire the primary risk bound if the systematics exceed it. A shared pump memory could make the response to an input depend on earlier choices.

The [altered covariance](echo-broken.csv) adds $c=.24$ to each update at $a=.5$. One drive alone gives $\det V>1$ and the quarter turn cancels the cross term. Yet .01 radians below the quarter turn the proposed probability is 1.0043996. A valid detector cannot give that probability. [Centered differences](echo-slope.csv) from steps .1 through $10^{-7}$ approach the analytic slope $-.45$ within $10^{-9}$ before roundoff grows. This is a contradiction in a proposed rule, never a predicted frequency.

## Computation

Run [echo.py](echo.py) and [echo_plot.py](echo_plot.py) as in [Replay](README.md#replay). Deterministic, absolute target $10^{-8}$.

* [Curves](echo-data.csv) compare three calculations. Compose scan matrices, evaluate the trace formula, and propagate real shapes through the two stages to obtain the singular stretch $u$. For the last calculation sum the ideal squeezed occupations times $(1-a)^n$ from zero through 2,048. The worst geometric ratio of successive even terms is bounded by $(15/17)^2$ in the specified runs. Agreement is within $10^{-11}$, including the smaller gain and unit gain. [Calibration](echo-infer.csv) also records the unphysical $a=1.1$. Direct floating-point inversion near $a=1$ misses by about $2.1\,10^{-8}$ at gain two. The repeated calculation with 60 decimal digits agrees within $10^{-12}$. The rates themselves pass the original tolerance.
* [Irregular states](echo-other.csv) use an underlying one-excitation state and $.8|0\rangle+.6i|2\rangle$, two transmissions and a pair of gain-1.54 drives with rotations. The first calculation integrates the input optical scan and applies (1). Independently, propagate the measured axis back to the underlying quadrature, integrate the Hermite wavefunction probability against the Fourier phase, and include physical loss and the vacuum readout noise. Increase quadrature from 4 to 64 nodes per coordinate. Final complex differences are below $10^{-10}$. These are checks on explicit permitted preparations, not a general inverse-loss algorithm.

The device law uses one prescribed gain, one angle per rotation and a common scalar. A generic available input still needs its measured scan. The conditional reduction is in the description of repeatable transformations.
