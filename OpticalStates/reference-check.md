# 39G · What to measure and how this can fail

[Reader](reference.md) · [Protocol](reference-protocol.md) · [Proof](reference-proof.md) · [Results](reference-data.csv)

## A decision about a source

The reference laser has calibrated mean energy $E_0$ above vacuum in the chosen mode. Verify the mode, brightness distribution, phase randomization, switch transmission and monitor threshold independently. Match arrival times, spectrum, optical phase distribution and all other inputs. Keep the random trial label hidden from the receiver. Use fresh preparations from a stable source, full recovery, fixed gates and all launches. Randomly interleave the four assignments. Check vacuum background and drift and test the switch with control pulses. Monitor overflow must be reliable even on the brightest allowed input. A finite set of low-power controls cannot certify arbitrary saturation behavior.

The predicted receiver is [the same sweep](poisson-proof.md), including the initial momentum, offset, strength $g=1/128$, duration and readout. From [its finite evolutions](poisson-data.csv), one photon gives 0.49098206 and vacuum gives zero. The reference rate is 0.39543931. Bounding every response beyond 12 by one leaves at most $6.36\times10^{-11}$ extra on that reference. The resulting conservative model score is 0.17463061. This is a numerical prediction, conditional on modeling and integration accuracy. The analytical coherent ceiling is independent of the sweep.

Use $c=0.12793494164$ as the primary cut. Allow 0.005 total adverse shift in the score under either hypothesis. Include imperfections in the sources, common receiver, phase mixing, monitor failures, stray modes and the model prediction. For example, a reference mean error $\epsilon$ alone costs at most $0.8(1-e^{-|\epsilon|})$ by coupling Poisson variables with an independent increment. A variation distance error $\eta$ in phase costs at most $\eta$ per unweighted rate. Establish a combined bound independently or decline the decision.

With $m$ independent trials per arm the sum of squared ranges in the score is $(3+0.8^2)/m$. The distance to the cut after bias is at least $d=0.04169567$. For $m=5547$ the sum of two one-sided Hoeffding bounds $2\exp[-2md^2/(3+0.8^2)]$ is below 0.01. Use the minimum possible score over missing records for a challenge above the cut to the coherent-mixture hypothesis, and the maximum for a challenge at or below the cut to the specified photon model. Count ambiguous trials against rejection. Other settings are diagnostics only. Passing cannot identify a unique state. Calibration uncertainty beyond the assumed bound is outside this risk calculation.

The direct exactly-one test of [39F](poisson-check.md), with the **new** 0.005 allowance, needs 28 launches by the same bound. That assumes a more capable number readout. Comparing 22,188 total launches here to the earlier two-arm count at 0.04 bias would confound error budgets. With 0.04 here the half-gap would still just survive.

## Attempts to fake the score

[Controls](reference-control.csv) use coherent states alone.

* Omit the vacuum subtraction. Use vacuum as the unknown and a projector accepting only vacuum. The score is $1-0.8/e$. With the subtraction it falls by one.
* Leave the phases fixed. Probe $E=|b\rangle\langle b|$ with $|b\rangle=(|1\rangle-|2\rangle)/\sqrt2$. The unknown and reference coherent amplitudes are $-1,+1$. Their hit rates are $(\sqrt{p_1(1)}\pm\sqrt{p_2(1)})^2/2$. The resulting 0.443115 falls to $-0.025119$ after scrambling. If the receiver is independently known to commute with number, the scramble can be omitted.
* A receiver told when the unknown arrives can always accept it and ignore the other probes. An unrecorded bright warning likewise allows a filter for three or more with an unknown mean of ten to give 0.93299. Neither loophole is a quantum effect.

## Reproduce

Run [reference.py](reference.py) and [reference_plot.py](reference_plot.py) as in [replay](README.md#replay), using the 39F number table. No sampled trials or seeds. A linear program chooses all responses through 24 plus an overflow response at each proposed peak. A [separate search](reference-grid.csv) over prefix and suffix filters through 30 uses meshes of 64 to 4096 intervals and local refinement. These filters suffice because $p_n(u)/p_n(v)$ is monotone in $n$ for positive $u,v$. The grid on $[0,4]$ is a check only. The excluded probability beyond 30 is below $10^{-16}$ there. The [profile](reference-profile.csv) shows the loose and corrected optima.

The initial equality check failed by 0.0642411. Correcting the high-number cost brought the primary linear program within $4\times10^{-11}$ of the proof. The best raw mesh point still missed by $3.9\times10^{-9}$ before local refinement, which agreed in score within $10^{-12}$. The other strength settings use the same receiver-independent limit. The bright reference at 1.5 fails the conservative diagnostic rule, even though the grid suggests room with a tighter proof. The no-laser score genuinely has no separating margin for the selected sweep. Only the primary test carries a rejection rule.
