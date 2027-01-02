# 92D · A laser limit from one count and one sign

[Index](README.md) · [Prior work and test design](phasesign-protocol.md) · [Program](phasesign.py) · [Data](phasesign-data.csv) · [Mixtures](phasesign-mixtures.csv) · [Broken controls](phasesign-controls.csv) · [Power](phasesign-power.csv) · [Replay](README.md#replay)

**Can a dim laser and a single excitation give the same answers?** Keep a reference. Randomly choose between two experiments on the last path after the preparation is complete. In one, record whether an on/off detector clicks. In the other, secretly apply either no phase shift or a half-cycle reversal and let the reader guess which. Count every launch.

In the [predeclared simulation](phasesign-protocol.md) the monitor clicks on 34.25% of trials. At that click rate, any mixture of ordinary coherent pulses permits at most **96.83%** correct guesses with the assumed detector calibration. The example with a nearly single-excitation source gives **98.18%**. These are simulated probabilities. The reference is allowed to be quantum. The statement concerns the reduced state of the path that actually gets shifted.

![The receiver compares two relative signs. The imperfect source loses the advantage at very low occupation.](phasesign.png)

## A short geometric argument

Assume a fair private bit independent of the input and its reference. Its only physical effect is the specified transformation on all shifted modes. Use a fixed input ensemble in both arms. Let $C$ be the inclusive monitor click probability, $P$ the probability of a correct bit, and $\eta>0$ a lower bound on the monitor efficiency for **every** shifted mode. Classical light here means a nonnegative mixture of multimode coherent states on that input. The monitor uses standard photoelectric counting with independent loss. The guess can be made by any quantum measurement.

1. The two possible joint pure states before the measurement differ by the parity operator $(-1)^{\hat N}$ on the shifted modes. Their inner product is therefore the mean parity $t$ of the shifted input. If the initial state is mixed, give the reader its whole purification. The same overlap holds. Binary discrimination gives $P\le (1+\sqrt{1-|t|^2})/2$. This is the sine of the angle between the two rays, rescaled from a distance to a success probability.
2. In a coherent pulse with mean occupation $\mu$, parity is $e^{-2\mu}$ and the probability of silence is at most $e^{-\eta\mu}$. Average over arbitrary pulse energies and modes. Convexity gives
$$
 t=\mathbb E[(e^{-\eta\mu})^{2/\eta}]
 \ge (\mathbb E[e^{-\eta\mu}])^{2/\eta}
 \ge (1-C)^{2/\eta}.
$$
3. Combining the two,
$$
 \boxed{P\le \tfrac12[1+\sqrt{1-(1-C)^{4/\eta}}].}
$$
A single coherent state of matched brightness and the optimal two-state measurement reach equality for a uniform monitor at the lower efficiency. At unit efficiency the parity inequality is precisely the vacuum version of the [Wigner and Husimi inequality](phasesign-protocol.md). Known optical phase discrimination and this classicality criterion do the work. The experiment can use a sign score instead of reconstructing either function. A positive mixture on the shifted path is enough for the bound, even if its extension to the reference has no positive coherent-state representation.

## A worked comparison

Put one excitation in a superposition with probability $x$ in the shifted path and $1-x$ in the reference. Its two real amplitudes are $\sqrt{1-x}$ and $\pm\sqrt x$. A balanced mixer gives
$$
 C=\eta x,\qquad P=\tfrac12+\sqrt{x(1-x)}
$$
for ideal readout and an efficiency-$\eta$ monitor. Ordinary quantum theory gives this prediction directly by adding the amplitudes and squaring. At $.43$ and $\eta=.8$ the ideal excess over the matched laser limit is .02643. At $.01$ it is only .000296. Erasing the relative phase leaves the monitor unchanged and guesses at chance. A noiseless classical field reader given the exact complex amplitudes could identify any sign at nonzero amplitude. Such access is outside the coherent-state comparison.

The realistic example uses the [registered source and gates](phasesign-protocol.md), including .005 vacuum fraction, .001 two-photon fraction, .98 readout efficiency, visibility .998 and dark probability .00001 per detector. The table is over complete launches, relabeling the ports by the applied sign.

| Readout | Probability |
|---|---:|
| No click | .02487990 |
| Correct port alone | .96933726 |
| Wrong port alone | .00576179 |
| Both | .00002104 |

The reader randomizes no-click and coincident answers fairly. For independent thinning, a photon reaches the correct or wrong detector with probability $u_\pm=.98(1/2\pm.998\sqrt{x(1-x)})$. At $n$ photons, the difference of the two sole-click probabilities is $(1-10^{-5})[(1-u_-)^n-(1-u_+)^n]$. The monitor uses $1-(1-10^{-5})(1-.8x)^n$. Average by the preparation weights. The numerical check uses a separate recursion over latched detector bits.

## Calibration can overturn the result

A coherent pulse of mean .5 permits success .96494. If the monitor actually has efficiency .4 but one assumes .8, the resulting false ceiling is .89753. [The broken controls](phasesign-controls.csv) include an entirely unmonitored mode. Apply a calibrated lower bound to every relevant spatial, spectral, temporal and polarization mode. Guard against the device sending the bit on another path. Calibrate score changes due to phase errors over the actual source, including its bright tail. A small per-photon angle error alone is not a uniform guarantee at arbitrary brightness. Measure recovery, path losses, background and timing gates in advance. If these budgets cannot be met, the result is inconclusive.

For the [one planned test](phasesign-protocol.md), use two million launches per arm. Take a .9975 one-sided exact lower limit on $P$ less .001 and the corresponding upper limit on $C$ plus .001, capped at one. Charge failed readout logs as wrong and failed monitor records as clicks. Reject the specified coherent-mixture model only if the lower success exceeds the ceiling evaluated at the upper click rate. Risk is at most .005. No claim of an anomalous quantum prediction follows.

Run **python3 -B LocalExchange/phasesign.py** in the [pinned environment](README.md#replay), seed 92004. [Optical propagation](phasesign-data.csv) and [420 random mixtures](phasesign-mixtures.csv) check the formula against direct diagonalization, including purified number statistics and bright components, to $10^{-8}$ on the tested range. The 260-dimensional numerical check has a normalization check. The proof has no cutoff. The [forecasts](phasesign-power.csv) give 12000 rejections in 12000 simulations at the primary setting with no missed logs, 98.2% with 1% lost, and zero at 2% lost. The test rejects a particular description of the shifted light. Excluding coherent mixtures alone does not identify a single photon or a universal amount of action.
