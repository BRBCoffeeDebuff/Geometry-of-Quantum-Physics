# A bounded calibration and a two-stage test

[Result](thermaltolerance.md) · [Proof](thermaltolerance-proof.md) · [Registration](thermaltolerance-protocol.md)

## Test design

Use $N=256$, $x=2$, squared displacement two and the [collective comparison](onenote-proof.md) at $D=4$. Position $Q$ has ordinary standard deviation one under the target marginal and the difference displacement translates it by two. Assume these axes and the translation are calibrated, including a lower limit of two in the chosen readout units. A smaller guaranteed shift can change the integer $M$ and requires recomputation. The surface phase and stored pointer must not leak the setting. Use independent starts with a common seed preparation law across test stages.

**Calibration.** Count a uniformly random site's position outside $[-3,3)$ before marking. Include overflow. Local trace tolerance .001 would give $q\le .0036997961$. We can instead test that particular tail without any claim about trace distance. Choose the width before acquiring data. The [design scan](thermaltolerance-window.csv) shows seven widths and also a slightly stronger theoretical bound at four. We use three in the worked design to keep a visible calibration tail. The optimized auxiliary parameter .66268 is a choice in a deterministic inequality. With this tail cap, (2) gives $V\le .012607$ and dark probability at least .4936968 under separability.

**Fringe.** The balanced interferometer with the compensated collective preparation gives $P_{\rm dark}=(1-e^{-2})/2=.43233236$. Count one binary outcome for every marked start. Bound dark probability bias by .002 and outside-window bias by .00005 including all losses and classification errors. These are design specifications, not measured sensitivities.

**Decision.** The [binomial calculation](thermaltolerance-test.csv) uses 105,000 calibration starts. Continue to claim a successful certification only below 334 outside events. Use 2,010 separate marked starts and require fewer than 931 dark events. Reject separability only if **both** conditions pass. If the cap is false the calibration passes with probability at most .00474. If the cap holds and the state is separable the fringe passes with probability at most .00494. Under the specified collective alternative the chance either check fails is below .01 by the union bound. A failed calibration withholds the inference. It cannot diagnose a specific state. No data have been collected. Standard quantum mechanics makes these predictions.

## Computation

In the [pinned environment](README.md#replay) run `python3 -B thermaltolerance.py` and `python3 -B thermaltolerance_plot.py`. Python 3.12.14, no random inputs. [Code](thermaltolerance.py), [plot](thermaltolerance_plot.py). All four CSVs and the figure reproduced byte for byte.

* [Shift checks](thermaltolerance-shift.csv) use tridiagonal maximization of real translation overlap plus a reward for occupying a window of one to five step lengths. No analytic bound is fed to the optimizer. The single-step example reaches the predicted inequality within $10^{-6}$ at padding 256. Other widths can leave slack.
* [Scaling](thermaltolerance-data.csv) contrasts one common error of weight .001 with independent errors of the same marginal weight. The error state has relative momentum variance $1/N^2$. At $N=2^{22}$ the common example gives .00099999976 against a finite window bound .00101654. An independent contamination instead compounds a fixed local loss. Leading log curves in the file are asymptotic reference values only.
