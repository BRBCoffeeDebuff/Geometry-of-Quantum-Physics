# Power against a missing interval

[Reader](weighclock.md) · [Proof](weighclock-proof.md) · [Literature and protocol](weighclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B weighclock.py
OPENBLAS_NUM_THREADS=1 python3 -B weighclock_plot.py
~~~

[Sharp curve](weighclock-data.csv) · [Optimization](weighclock-checks.csv) · [No atom](weighclock-offsets.csv) · [Design](weighclock-power.csv) · [Code](weighclock.py)

An independent optimization maximizes the measured six-phase payoff over joint amplitudes on ten possible totals including $10^8$. A linear cost on probabilities clips this tail. The search uses no analytic sector weights or penalty parameters. SLSQP from a flat start agrees to within $6\times10^{-14}$ for 24 comparisons including held-out width 0.037. Neither a simulation sample nor a frequency grid counts as trials. Tiny offsets are checked by the analytic construction.

### Single prospective rejection

Test only the null that at least 20% are outside $[2,3)$. Assign independent stationary launches at random to the [six-phase game](sixclock-check.md) or a monitor upstream of the phase operation on identically prepared states. In the game keep all launches, assigning a uniform symbol if absent or ambiguous. The monitor needs only a bounded response with expectation
$$
Y=\beta S+\gamma C,\qquad \beta=0.2578995763726251,\quad \gamma=0.02549209311858669.
$$
For instance read the commuting orders and form the weighted sum per trial, or return a random bit with conditional mean $(\beta Q+\gamma\min(K,3))/B$ and multiply it by $B=2\beta+3\gamma$. If the orders themselves are reliably resolved, directly histogram the target window. The indirect test is of interest only for restricted monitor outputs or as a cross-check.

Use 678,155 score trials and 401,655 monitor trials. Reject if the observed fraction correct minus mean monitor output is **above 0.72593896969**. The null ceiling is 0.72335794728 before systematic allowance. Independently require that the combined expectation error in the difference has magnitude at most 0.0005 with calibration failure probability at most 0.025. This includes phase leakage, order support, response errors and source drift. A lost monitor output can be conservatively assigned $B$ for validity, with corresponding loss in power. Validate order response over the full mode space including saturation, and bound control leakage with eigenstate trials. Finite spot checks alone do not establish such a uniform guarantee.

With independent observations of ranges 1 and $B$, put $v=1/n+B^2/m$. Hoeffding's one-sided tail at displacement $h$ is at most $\exp(-2h^2/v)$. The rule includes 0.0005 and $\sqrt{v\log(40)/2}$ above the null ceiling. Size is at most 5% including calibration. The ideal fixed-total preparation has conditional power at least 95% allowing adverse systematic error within the bound. This is a demanding precision target. Reducing width to 0.1 already loses the guaranteed margin at the same 20% and calibration allowance. Other rows are sensitivities. This certifies only the incoming distribution under the trusted physics. No measurements were made.
