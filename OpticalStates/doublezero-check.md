# What both detectors report

[Finding](doublezero.md) · [Derivation](doublezero-proof.md) · [Frozen comparison](doublezero-protocol.md) · [Replay](README.md#replay)

## Independent simulation

[Solver](doublezero.py) completes the two monitored rows numerically, propagates a split input through the eight masks and checks power conservation with dumps. [Independent optimization](doublezero-opt.csv) varies the fraction allocated to X and computes the largest permitted scale via a singular value. At fixed allocation to X the two identical auxiliary columns cost least with equal residual weights by convexity of $1/p$. Nine aspect ratios agree within $10^{-8}$. [Plot data](doublezero-data.csv) compare equal brightness with maximum sensitivity. No sampling in these checks.

[Other joint laws](doublezero-other.csv) show that changing only the coupling leaves the single-port predictions unchanged. [Checks](doublezero-check.csv) keep phase errors of .03 and .10 radian on auxiliary A. For an ideal incident pair and a .10 radian error, XA now has left power $2(1-\cos .10)/18$ and its previously forbidden coincidence is nonzero. This effect belongs in the physical dark-port bound. The target-only rate is unchanged. The second-order rule for one-photon marginal probabilities survives this phase error.

## Primary comparison

Prepare one incident excitation or a mixture with 90% one and 10% two excitations in the same mode, with the same gate. Use the unbalanced optimum. Enumerate loss and both receiver addresses for each incident photon, with per-photon efficiency .8, then independently include dark probability .002 in each receiver. A port reports at most once per trial. These are the ordinary single-input multinomial occupations followed by threshold detection. [All records](doublezero-masks.csv) label settings by open bits X,A,B. At 100 the unconditional predicted fractions are

| Input | Neither | Left alone | Right alone | Both |
|---|---:|---:|---:|---:|
| One | .553336 | .045464 | .400309 | .000891 |
| Mixture | .528743 | .046105 | .420663 | .004489 |

Preassign the gate and timing tolerance before measuring. Reference both receivers to the same launch with a window wider than calibrated differential jitter and narrower than the trial spacing. Space trials beyond recovery, check cross-talk, dark correlations, afterpulses, preparation probabilities, higher occupations, path losses, polarization overlap and drift independently. Retain blank and mistimed records in the denominator, bounding their effect within the .0002 aggregate allowance on the predicted coincidence probability. Under independent identical launches take 10,000 trials with X alone. Choose the mixture at **27 or more** coincidences. [Exact binomial tails](doublezero-test.csv) at the adverse bias limits are below .000029 and .00378. The 8,000-trial design misses the .01 goal narrowly. No experiment was run. A null challenges the specified source and counter model only.

For a diagnostic of $I_C$ itself use equal independent counts $n$ at each of eight masks. Hoeffding applied to the signed sum gives a two-sided error limit $\epsilon$ with risk at most $2\exp(-n\epsilon^2/4)$. At .003 absolute statistical error and .01 risk use 2,354,808 trials per mask or more. A separate systematic allowance is required. Low count rates make a dedicated binomial analysis attractive. This diagnostic includes the target trials and cannot be counted as independent confirmation of the primary result.
