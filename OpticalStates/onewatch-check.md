# What must the fourth route establish?

[Explanation](onewatch.md) · [Screen](onewatch-protocol.md) · [Proof](onewatch-proof.md) · [Code](onewatch.py) · [Plot](onewatch_plot.py)

From the root using the [optical environment](README.md#replay), with assertions enabled, run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/onewatch.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/onewatch_plot.py
~~~

## Checks before any data

* [Poisson reconstruction](onewatch-sum.csv) sums the photon masses times $.91^n$ independently of the exponential monitor formula. A cutoff of 16 terms is inadequate for high brightness. At 256 terms the agreement is within $10^{-10}$ over the stated examples. [Continuum certificate](onewatch-cells.csv) uses no photon-number truncation.
* [Grid of unrestricted response pairs](onewatch-grid.csv) maximizes $(r-C-.5)/(1-e^{-\eta x})$ at discrete positive strengths through 27 under ideal continuous averaging. For $\eta=.09$ a step of .5 gives .53949, refining to .005 gives .54351 around 5.74. A proposed coefficient .50 would fail even at .10 efficiency under continuous phases. A value below .5 also fails at sufficiently high brightness by the [bright limit](pulsebudget-proof.md). The finite checker, rather than the grid, supports the chosen line.
* [Reference rates](onewatch-data.csv) use the same threshold detector model as [45S](separate-record.csv) with the monitor added. If $u$ is its effective efficiency, $d=.0002$ its independent background and $p$ the fraction of two-photon pulses among otherwise one-photon launches, the reference monitor rate is $1-(1-d)(1-u)(1-pu)$. For $u\in[.09,.11],p\in[0,.01]$ the lowest reference score occurs at the upper endpoints by monotonicity and linearity in $p$. It exceeds .737. The monitor is not needed to count photons individually. A coherent wave of action 3.8 with ordinary detectors scores .16774. Two bypass controls and a setting leak violate the assumptions and can look more impressive than the photon reference.

## One proposed rejection

Randomly interleave 400 independent launches per route (1,600 total). Use the three settings, phase controls and unconditional timestamp and missed-event checks of [45S](separate-check.md) with **46** phase choices per arm. Record every monitor result on its own route. Require calibrated main waveform transmission, identical input preparation across routes, independent setting choice, no messages, no recovery effects between launches and at most .001 residual phase error on $r-C$. Verify the monitor path loss, polarization and bandwidth response and its lack of blinding or roll-off on the allowed source family. An independent physical envelope covering high powers is necessary. If one cannot establish it, report the design as conditional. Use up to .002 absolute additive bias per measured rate and .0051 on the score.

Reject if $\widehat r-\widehat C-.55\widehat M>.618$. [Size and power](onewatch-test.csv) use Hoeffding with weights $1/2,1/2,-1,-.55$ and squared sum 1.8025. The worst-case one-sided bounds including the bias are below .00426 for false rejection and .00316 for reference miss. At 325 per route the first guarantee exceeds .01. No further score or setting is selected from data. The 24-phase method is a paper comparison only. No physical data were acquired.

## The shorter conventional alternative

If the same trusted instrument can use two calibrated efficiencies .8 and .1 with a common mode response, let $Q_s,Q_w$ be its strong and weak **blank** probabilities. A coherent mixture gives $Q_w\le Q_s^{1/8}$ from concavity of $u^{1/8}$ applied to $u=e^{-.8x}$. Equal independent backgrounds multiply both sides before comparison and preserve the bound for the observed probabilities. [Photon reference](onewatch-control.csv) exceeds it by about .082 at both pair extremes. A single on/off rate in isolation could always be matched by an appropriate coherent pulse.

This conventional control is simpler if its efficiency ratio is trusted. The four-route test asks a different question about what two receivers with correlated memories can accomplish with just one additional trusted response. It still assumes coherent optics and ordinary quantum detection.
