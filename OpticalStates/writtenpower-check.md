# Finite directions, a scalar threshold and an input label

[Reader](writtenpower.md) · [Proof](writtenpower-proof.md) · [Literature and protocol](writtenpower-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B writtenpower.py
OPENBLAS_NUM_THREADS=1 python3 -B writtenpower_plot.py
~~~

[Code](writtenpower.py) · [Plot](writtenpower_plot.py) · [249 rows](writtenpower-data.csv)

* For dimensions 2 through 128 evaluate the central chi-square distribution of the edge radius squared by generalized Gauss–Laguerre quadrature. Reweight by the spherical likelihood for the alternative. Solve the blank and pulse probability equations for threshold and shift. At 96 and 160 nodes both agree within $10^{-8}$. At $u=0.25$ and $p=0.18945655$ the computed cost ratios for 2, 4 and 128 real coordinates are 2.87759, 2.97656 and 3.08831. In sphere rows the second and third numeric outputs store quadrature order and log-score threshold.
* Independently draw data in a particular direction rather than sampling the radial likelihood. For 160,000 samples the measured pulse rates are $0.18939\pm0.00098$ at dimension two and $0.19051\pm0.00098$ at 128. Also test a 10,000-launch run. Seed 55619, six standard errors. Numerical trials verify the candidate rule, not the minimax proof.
* The common scalar reader was checked at five powers with 250,000 samples each. A reversed sign on the normal quantile originally failed this check. The corrected shift vanishes at zero power. Evaluation uses a log-tail inverse at high powers. The unlimited-direction result at the reference power is $t_*=1.44645$, ratio 3.09221. The 256-axis finite lower bound using population rates is 2.84408. Revealing the signed direction before the test allows a one-sided matched filter giving 0.09236 at the harmonic minimum, compared with a hidden-sign optimum of 0.05771 on just one axis. A literal blank-versus-pulse tag would make the comparison meaningless.

## Proposed finite-menu test

Choose uniformly among 256 independently calibrated orthonormal real waveforms and then between opposite signs. The blank uses the same schedule with zero drive. Require a trusted noise calibration, no shape or activation tags, common recovery time, a bound $u\le0.26$ in the measured metric and a uniform cap on the hidden norm for the tested inputs. The mixture bound also holds for different fixed magnitudes below that cap on $u$, since the signed-axis likelihood contributions remain independent under blank. Include deviations in mode overlaps, sign choice, electronic background and timing in independent bias allowances. Keep every trial.

Predeclare one comparison at 20,000 independent assigned gates in each set. Use the [same simultaneous risk allocation as 56R](extralight-check.md), with 0.002 absolute bias on each rate and 0.004 joint calibration risk. Reject a proposed cap $t$ only if the conservative lower pulse rate exceeds $G_t(\delta_U)+\epsilon_{256}$ at the upper input action. At 200 blank clicks and 3,789 pulse clicks this requires a shift cap of at least 1.183, or a total cost ratio at least 2.345 for some tested direction, at 99% coverage. These are prospective frequencies. The inferred cost assumes the specific Gaussian encoding. It is not a calorimeter reading.
