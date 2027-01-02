# 59L · Timing and persistence checks

[Reader](firstlabel.md) · [Proof](firstlabel-proof.md) · [Literature and protocol](firstlabel-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B firstlabel.py
OPENBLAS_NUM_THREADS=1 python3 -B firstlabel_plot.py
~~~

[132 clocks](firstlabel-data.csv) · [48 sharp cases](firstlabel-after.csv) · [Source](firstlabel.py) · [Figure](firstlabel_plot.py)

Direct evolution multiplies the undecided wave by diagonal amplitudes, checking a classical schedule assigning each label its allowed ticks. The intact miss uses the component orthogonal to the uniform mode, independently checked by the surviving masses. The maximum tabulated error is below $8\times10^{-15}$ at tolerance $10^{-9}$. Separate two-step amplitude trees reach the maximal bound for errors 0.001, 0.01 and 0.05 and four excursion thresholds. The one-tick late-label control is tabulated from its exact formula. No seeds or samples.

At three paths, $q=0.5$, $n=3072$ the maximum cumulative discrepancy is about 0.000109 and the full timing discrepancy is 1/3. The intact miss probability per launch never exceeds $2.65\times10^{-8}$ at a given tick. This refinement changes the device timing schedule. It is distinct from merely changing data analysis.

### One timing comparison

Choose twelve physical ticks on three equal paths. Compare a meter addressing the next path in the cycle with a complete random-path measurement attempted at conditional rate $(q/n)/(1-(t-1)q/n)$ on tick $t$. The unconditional time distribution is identical, with no report on half the launches. For every launch score zero on silence, otherwise score the indicator of the scheduled label minus 1/3. The rotating meter predicts 1/3 and the path-independent clock predicts zero. The score has range length one. For 500 independent launches the two-sided 95% Hoeffding radius is below 0.061. Allow 0.03 in combined absolute error for timing spillover, missed launches, wrong labels, path imbalance and drift. Reject a prespecified clock at deviation above 0.091. Calibrate the tick boundaries and path delays with separate timing pulses and use the external launch count. Other resolutions and the phase interruption tests are diagnostics. The observed phase of the cyclic pattern must be fixed ahead of time. An ordinary time-gated detector could give this signal.

A separate permanence experiment could interrupt a random subset at its first label. With zero failures on 3,000 independent launches, including separately verified non-announcements, a one-sided 95% upper bound on $e_A$ is $1-0.05^{1/3000}<0.001$. This gives the 1% excursion guarantee at threshold 0.1 **before** calibration errors. Any added per-launch error bound is multiplied by ten. This inference requires nondemolition. Apply multiplicity correction if promoting both comparisons to confirmatory tests in one experiment.
