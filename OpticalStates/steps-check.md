# 37E · Energy readings, broken meters and limits of an exact equality

[Reader's account](steps.md) · [Proof](steps-proof.md) · [Plan](steps-protocol.md) · [Solver](steps.py) · [Plot](steps_plot.py)

## Primary instrument comparison

Use repeated independent phase-randomized coherent pulses of calibrated pre-loss mean occupation two. Measure energy relative to blank, in units of the independently calibrated $b\omega$. The readout may be real-valued. Mark every launch whose reported energy lies within .2 of a positive odd integer. Retain no-signal trials and flag missing or saturated readings. Independently bound their effect, source energy errors, parasitic modes, dark counts, dead time and meter resolution. This requires a separate scale calibration. Rounding the observed data to an assumed grid would undermine the comparison.

* In ordinary quantum optics an ideal energy meter gives the Poisson law. The odd-window probability is $(1-e^{-4})/2=.49084218$. The counterexample reports only even readings and gives zero. The counterexample is realizable as an abstract optical instrument by measuring number, rounding, reporting and preparing the new number. On every state the conditional rounding is unbiased. An immediate second reading is identical. External work may be needed, so the example makes no claim of exact eventwise energy conservation.
* [Decision rule](steps-test.csv). Select sharp above .24542109 and rounding below. A tie is inconclusive. With absolute bias at most .005 on either probability, 40 independent launches give one-sided risk at most .01 by Hoeffding's inequality. This is the sole primary test. A null excludes the specified contrasting response at that resolution. It cannot verify the entire infinite-dimensional equality. An unknown ordinary loss may invalidate the bias budget.
* [Loss check](steps-loss.csv). At .8 power transmission, the registered count in the ideal counter is Poisson of mean 1.6. The odd-window probability is .479619, already outside the nominal .005 allowance. Dividing the recorded count by .8 restores the mean but moves the probability to .05513. Never quietly replace losses with corrected means in the equality test.

## Mathematical controls

[Moment table](steps-data.csv). With one unit angular frequency and unit action, let the input occupation be $N$ with mean two. The residual is the conditional mean square discrepancy averaged over the known Poisson input.

| Device | Mean | Variance | Residual |
|---|---:|---:|---:|
| Ideal | 2 | 2 | 0 |
| Repeatable rounding | 2 | 2.49084 | .49084 |
| Independent uniform payment on $[0,2]$ for each excitation | 2 | 2.66667 | .66667 |
| 80% transmission | 1.6 | 1.6 | .56 |
| Same transmission with restored mean | 2 | 2.5 | .5 |

An ideal two-color probe with angular frequencies 1 and 2 and means .7 and .4 gives mean 1.5, variance 2.3 and depth slope −4.6. Double only the second color's unit. The excess reading is then $2N_2$, giving squared error $4(.4+.4^2)=2.24$. A wrong choice of scale can change the entire test.

[Hidden direction](steps-dark.csv). Use equal-frequency modes, one mean excitation apiece, and exactly the same random phase. The difference mode stays empty. On the total-one subspace, the orthogonal state $(|10\rangle-|01\rangle)/\sqrt2$ is never occupied. A meter can misreport only that state by one step and pass every common-phase depth test. Independent uniform phases give it probability $e^{-2}$, revealing the defect. Exact degeneracy by itself does not spoil the independent-phase argument. Measuring total energy never resolves the two directions inside the same eigenspace.

## Numerical and practical sensitivity

Run steps.py and steps_plot.py as in [Replay](README.md#replay). Deterministic sums check the moment formula with up to 40 occupation levels per mode against the analytic mean, slope and variance. Maximum absolute discrepancy at that cutoff is below $2\times10^{-14}$, target $10^{-9}$. [Depth grid](steps-depth.csv) separately checks the derivative. At $h=.1$ the ideal one-mode result would have spurious residual .37462 from an uncorrected difference. The two-color wrong-scale control missed the $10^{-5}$ slope goal at $10^{-6}$ by giving $1.42\times10^{-5}$ error. At $2\times10^{-7}$ it gives $2.84\times10^{-6}$ and every slope passes. The data retain both refinements. Roundoff can affect the lower endpoint close to zero. No precision assumption at such spacings is made for a real detector.

[Tail check](steps-tail.csv). A meter adding a whole unit on level 20 alone has squared error $5.83\times10^{-14}$ on this probe. To guarantee 1% total variation for arbitrary superpositions through that level with windows of half-width .2, the sufficient bound in the proof asks for residual below $2.34\times10^{-19}$ in these squared units. This is an illustration of an ill-conditioned guarantee, not a necessary precision for every apparatus.
