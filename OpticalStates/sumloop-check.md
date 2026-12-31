# Does the shortest description survive the full network?

[Guide](sumloop.md) · [Proof](sumloop-proof.md) · [Test registration](sumloop-protocol.md)

Use Python 3.12.14 with [pinned packages](README.md#replay) and run `python3 -B sumloop.py` and `python3 -B sumloop_plot.py` here. [Calculation](sumloop.py) and [plot](sumloop_plot.py). Four tables and one figure reproduced byte for byte.

* [Propagation](sumloop-data.csv) constructs each real splitter, the transfer of each kick, all momentum covariances and the output inverse squeezer. It subtracts the best linear prediction of the lost phase from the accessible momentum. This is the exact Gaussian conditional mean. The separate projection formula agrees to $10^{-8}$ including the irregular and deep-loss cases. Indices start at zero. The pair $(-1,-1)$ represents the split difference $(1,-2,1)$ at first, second and last slots. Zero raw entries can be floating underflow.
* [Location scan](sumloop-scan.csv) fixes overall survival .5, moves the first gap's fraction of total leakage from zero to one and compares a kick of two before versus after it. [Gain control](sumloop-control.csv) omits compensation. For the primary pair the displayed amplitude difference becomes $-.21878$ despite identical intended totals. Vacuum overlap here includes **all** outputs. The empty-loss case in the propagation table uses a specific finite-energy decoder. A different prepared ruler can already be perfect without loss.
* In the primary case the middle measurement is only a **label for the time of the kick**. No observation occurs then. A measurement inserted at that time changes the model.

## Blind comparison

Coherently control one real displacement of two final amplitude units at the first or middle time. Apply the inverse squeezer and phase correction with $n=50$ mean excitations on each member, then project onto the originally dark superposition. Average over all readings. Independently characterize initial coherence, vacuum variance, gains, total loss, phase locking, partner storage, detector efficiency and missing events. Calibrate the two possible gain schedules internally before blinding the fringe analyst. Each apparatus uses the compensation appropriate to its own gaps. Budget .003 absolute combined error including missing events. A loss location dependent phase mistake can imitate the effect.

The two-gap apparatus $(.75,2/3)$ predicts dark probability .19969 and the concentrated apparatus $(.5,1)$ predicts .01923. In [56 independent starts](sumloop-test.csv), at least five dark events reject the concentrated design, fewer reject the two-gap design. Worst endpoint risks .00810 and .00865. This single contrast assumes the prescribed finite recovery. It does not demonstrate optimality. The zero-versus-one readout comparison is a separate calculated benchmark, with error .03649 for either design and infimum .03506. No physical records have been collected.
