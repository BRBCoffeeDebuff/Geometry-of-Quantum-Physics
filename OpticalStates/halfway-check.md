# Three settings and a comparison with ordinary counting

[Reader guide](halfway.md) · [Proof](halfway-proof.md) · [Protocol](halfway-protocol.md) · [Code](halfway.py) · [Figure](halfway_plot.py)

Replay from the root with the [optical environment](README.md#replay).

~~~sh
python3 -B OpticalStates/halfway.py
python3 -B OpticalStates/halfway_plot.py
~~~

## Numerical and physical controls

* [Solution](halfway-data.csv). At given full sum the script inverts the concave upper curve by bracketing. Below the zero threshold the table gives the maximal zero-coincidence pair before the extra disabling coin in the proof. [Pure-state effect optimization](halfway-angle.csv) independently searches the remaining angular parameter at fixed product and checks both endpoints. It agrees to $10^{-8}$.
* [Mixture optimization](halfway-lp.csv). Optimize over a probability distribution on the Cartesian grid of clipped half probabilities. For $s=.75$ and $S=1.6$, moving from 8 to 128 steps reduces the excess above the sharp minimum from .001181 to .00000225. The finite grid restricts the simulator and gives **upper** approximations to the minimum. No sampling errors attach to these grid points.
* For the ideal individual target the measured square-root overlap squared is $(\sqrt{.8\cdot.4}+\sqrt{.2\cdot.6})^2\approx.832$. That passes the individual check at .75. The [coordinated thresholds](quietshare-proof.md) give these same rates with no doubles, but assign opposite outcomes with certainty for some full versus half comparisons. They do not satisfy the conditional overlap limit. A second control uses independent coins with these same marginal rates, yielding .16 doubles.
* Optical matching matters. Coherent pulses with normalized action 1 or 3 have squared overlaps .91779 and .77309 respectively. For 10 the value is only .42407. The .75 promise holds for a coherent pulse with $\mu\le-\ln(.75)/(1-1/\sqrt2)^2\approx3.35$ at exact alignment. A phase shift or distinguishable side channel can decrease it. The target .8 and .4 individual curves already violate the stronger promise at $\mu=1$. The .75 example tests the added joint restriction.
* A quiet vacuum adds structure. At fixed instruction an effect with exact zero on vacuum annihilates it. On a coherent full state it has probability at most $1-e^{-\mu}$, by projecting away vacuum. Thus $\mu=1$ also fails to reach a full .8 in that model. In the one-photon experiment the full local state is one photon and the balanced **reduced** state an equal mixture of that photon and vacuum. Their squared fidelity is .5. The actual joint state at balance is not the product of those reductions. Substitution of a coherent overlap based on the mean energy alone would compare different preparations.

## Proposed instrument

Hold the source, local waveform and gates fixed. Randomly interleave full left, full right and equal division. Measure both raw threshold bits per externally clocked launch. Keep silent trials, timestamps and both reports, calibrate losses and relative phase independently of all test data, and use a clock period beyond recovery. Bound residual bias from pulse mismatches, dark gates, timing, afterpulsing and drift by .002 per input probability to the score. Do not infer a conditional overlap guarantee by just fitting the test rates. The proposed local wave model needs an independent preparation bound, fixed receiver effects, no switching clues and independent private noise given its initial records.

[Reference records](halfway-record.csv) use .8 efficiency with independent .0002 dark probability and the [two-port counting model](quietshare-check.md). The nonvacuum input is a mixture of one and up to 1% two photons in the same mode. The two coherent references have means one and three. The constructed local optimum, independent coins and threshold rule are response tables before any additional backgrounds. Their idle ports are set silent as an abstract completion, without claiming a coherent-state realization of that third input.

[Score](halfway-score.csv) is $W=S-2.4C-1.4$. Use the separate full-port click frequencies for $S$ and all balanced coincidences per launch for $C$. The specified local null gives at most zero before bias. The one-photon reference gives .199696 and the 1% admixture .195216. Intermediate mixtures follow by linearity. The two laser scores are negative as expected. The discontinuous correlated threshold gives .2. A positive score alone cannot identify a photon.

**Decision.** Use [2,500 independent launches per setting](halfway-test.csv) and reject the stated conjunction for $W>.0976081$. The bias allowance is .0088. For gap $g$ after adverse bias, Hoeffding gives one-sided tail at most $\exp[-2ng^2/(2+2.4^2)]$, below .00621 on each side. The 2,000 design exceeded .01. This is a single planned score. Other examples are mathematical controls. No physical data were acquired.
