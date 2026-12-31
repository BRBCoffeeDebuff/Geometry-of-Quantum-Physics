# Interference contrast, missing events and aliases

[Reader](orderbit.md) · [Proof](orderbit-proof.md) · [Literature and protocol](orderbit-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B orderbit.py
OPENBLAS_NUM_THREADS=1 python3 -B orderbit_plot.py
~~~

[Direct propagation](orderbit-data.csv) exponentiates the real skew splitter generator for orders 0–30 and 79, applies the phase on the final signal path and recombines both control branches. The largest absolute probability error across five settings was below $2\times10^{-15}$ against a $10^{-9}$ tolerance. [Mixtures](orderbit-mixtures.csv) use seed 5215 and include two deterministic challenges. The quarter-turn readout is invariant under inversion. [Aliases](orderbit-alias.csv) show that order 62 passes all three rim checks at denominators 4, 5, 6 exactly in ideal arithmetic. [An occupied auxiliary path](orderbit-blank.csv) changes the return at signal order two from 78.87% to 39.82% for one unwanted unit. These are deterministic numerical checks and simulated mixtures.

## One prospective comparison

Use independent launches of the same preparation, a conditional calibrated two-path mixer versus bypass, and one control bit per launch. Record every dark or missing result as a failure. Check the splitter with classical power, both phases with a reference fringe, and the switch and readout with independent controls and dark trials. These checks alone cannot certify the representation on an unknown device. Require $|t-1/\sqrt3|\le.002$, each phase within .003 radians and nonnegative visibility at most one. With $h=1/\sqrt3+.002$, orders at least six have score at most $h^3$, odd orders below six at most .018 and orders zero and four stay negative. Allow .001 absolute error on the bright probability for residual bias. Under $p_2\le.9$ this gives
$$P_+\le(1+.9h+.1h^3)/2+.001=0.77143048\ \text{(rounded up)}.$$

[Exact binomial designs](orderbit-power.csv) use unrounded values. For the single 24,000-launch comparison reject at **18,643 or more bright**. Conditional size is 0.02418 or less. Reserve .025 for simultaneous calibration failure. With pure pairs, visibility at least .995 and the same errors including losses, power exceeds .999. Other sample sizes illustrate cost. Do not choose among them after observing results. Correlated drift or a failed control invalidates these numbers. A rejection excludes the specified contamination within this model. It would agree with quantum optics.
