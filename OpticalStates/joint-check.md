# 37O · A direct comparison on a 70/30 splitter

[Reader guide](joint.md) · [Theorem](joint-proof.md) · [One finite split](joint-finite.md) · [Protocol](joint-protocol.md) · [Code](joint.py) · [Plot](joint_plot.py)

## Instrument

Prepare a phase-stable coherent pulse in one local spatial and polarization mode with blank in the other input. Calibrate the 70/30 power split independently by linear measurements. Use two matched receivers with a genuine zero and a resolved calibrated output in action units. Keep every triggered gate and the pair of reports. Compare direct trials with a randomly interleaved bank of phase-matched replicas at reduced power. Sum reports **within each destination** before comparing distributions. Validate the split bank's independence, matching, recovery and phase response separately. Neither a binary threshold alone nor an assumption about the number of time bins measures the total action. Silence alone suffices for the primary contrast if blank classification is calibrated down to the smaller half-step.

The reference has independent Poisson outputs of means .7 and .3. Coherent-state quantum optics gives that law for ideal number measurement by transforming amplitudes through the splitter. Independent classical Poisson arrivals of that strength with random port marks give the same law. The specified alternative reroutes a fraction of events into equal payments at both ports. It can be emulated by conventional electronics. A passive classical intensity meter alone would output .7 and .3 each time. Heralded single photons use a different preparation and can give much smaller coincidence probabilities. See [existing benchmarks and detector assumptions](../PhaseRouting/FollowUp/literature.md). No discrimination between quantum mechanics and the geometric account is claimed.

## Primary and held-out comparisons

The primary record is $1_{\{Y_2=0\}}$. Compare the observed proportion with .70556913, above favoring the ideal model, below favoring the shared-increment alternative. Their expectations are .74081822 and .67032005. Use [2,083 independent launches](joint-test.csv) after calibration, computed as $\lceil\log(100)/(2(\Delta/2-.002)^2)\rceil$ for difference $\Delta$. This is a one-sided .01 Hoeffding risk bound for either simple model with adverse probability bias at most .002. Keep an interval spanning both possibilities for every invalid or ambiguous gate. An interval meeting the boundary is inconclusive. A failure can reject the specified calibration or model. It cannot identify the mechanism of a fault. No other comparison has been assigned this error budget.

Determine input strength and gain ratio on separate runs, including collection, attenuation and frequency response. A rate uncertainty $\delta$ changes $e^{-\lambda}$ by at most $|\delta|$ for nonnegative rates. Add dark activation, missed half-steps, pulse fluctuations, synchronization and recovery errors at their worst effects on blank probability. Use isolated-port and vacuum controls to bound optical and electronic cross-talk. An ideal double output due to two independent counts must remain in the data. Check gate length, reset correlations and saturation. Without independent error bounds the nominal risk is unsupported.

| At strength 1 | Reference | Shared | Double second amount |
|---|---:|---:|---:|
| Entire gate blank | .367879 | .367879 | .367879 |
| Exactly one **total unit** | .367879 | .367879 | .257516 |
| More than one total unit | .264241 | .264241 | .374605 |
| One on first, zero on second | .257516 | .220728 | .257516 |
| Zero on first, one on second | .110364 | .073576 | 0 |
| Half on each | 0 | .073576 | 0 |
| Both positive at any amount | .130476 | .248230 | .130476 |

Rows describing particular allocations overlap the total rows. At held-out strength .25 the second port's silence rates are .927743 and .904837 for reference and shared. At strength 3 they are .406570 and .301194. A rule that doubles the second amount only away from 70/30 passes the primary and every test of the same power fraction. At 50/50 and strength one it has excess zero and score spread .03125.

## Numerical checks

* [Records](joint-data.csv) sum independent streams as two-dimensional mass arrays, in half units. Compare with a compound-vector transform, independently checking both log diagnostics against single-increment formulas. [Truncation](joint-refine.csv) varies the upper count per stream from 4 through 40. At 70/30 and strength three the ideal maximum error for the selected transforms and probabilities falls from .03878 to below $10^{-9}$. All final cases pass $10^{-9}$. No sampling noise.
* [Subdivision](joint-grid.csv) uses positive roots of the full-wave probabilities. Independently evaluate the cell laws on the half-unit grid. The cell coincidence probability times $M$ and the cell squared discrepancy times $M$ match the root formulas within $10^{-9}$. For an ideal 70/30 device the coupling bound at tolerance .2 falls from 1 with four cells to .0600 with 256 and .003764 with 4,096. [Input errors](joint-bias.csv) are simultaneous intervals around simulated probabilities, without an assumption about the number of trials. The general guarantee is much less practical than the primary contrast.
* [Time profiles](joint-shape.csv) use six harmonics, shifting the time origin with 1, 6, 24, 192 and 1,536 nodes. The disk profile at .6 gives the last mode .015018 of the action. Doubling its payment gives mean score $F_2-e^{-t/4}F_1=.00044193$ at one, compared with .00474434 for equal shares and zero for an omitted sixth mode. A phase-dependent defect missed at six origins gives .00022115 at 1,536. A log-periodic error invisible at unit strength gives .00042336 at 1.5 for the disk profile. The simulated dependence uses $x=t p_6$ normalized by the sixth share of that chosen profile. The averages sample the specified settings. No finite grid excludes arbitrary defects.

Run joint.py and joint_plot.py following [Replay](README.md#replay). All calculations deterministic. The plots and tables are simulations and bounds, with no laboratory data.
