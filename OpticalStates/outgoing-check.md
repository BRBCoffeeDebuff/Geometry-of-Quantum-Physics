# 37H · A test at the exit surface

[Picture](outgoing.md) · [Proof](outgoing-proof.md) · [Protocol](outgoing-protocol.md) · [Code](outgoing.py) · [Plot](outgoing_plot.py)

## What to measure

Keep the [37G preparations, reporting windows and calibrations](ports-check.md). Before any independent monitoring, define the optical exit planes, modes and common time gate. Include every transmitted, scattered and reflected mode for which an emptiness claim will be made. Monitor the outgoing light on the base launches with no input herald. The primary variable is any monitor click in the gate. Keep all joint detections, including coincidences, zero readings and failed launches. Log missing gates and require the decision to hold with every missing monitor bit assigned first zero then one. A detector with feedback into the receiver invalidates this description. Independently verify optical isolation, live time, timing response, polarization and spectral coverage, background, recovery and efficiencies. Monitor efficiencies here are separate from the pre-loss coordinates of the input calibration.

For the ordinary optical comparison each input is a phase mixture with mean .5, including all multiphoton terms. Let $f_j$ be the fraction of energy escaping into monitored arm $j$ by independent thinning. A number-reading device followed by partial transmission can implement the same counting law. With efficiencies $\eta_j$ the independent signal counts are Poisson with means $u_j=.5 f_j\eta_j$. With independent dark probabilities $b_j$ define $w_j=(1-b_j)e^{-u_j}$. In a single live gate the probabilities of neither, first alone, second alone and both are

$$
w_1w_2,\quad (1-w_1)w_2,\quad w_1(1-w_2),\quad (1-w_1)(1-w_2).
$$

Their sum is one. The primary statistic needs only the independently calibrated joint accidental probability $b_0=1-(1-b_1)(1-b_2)=.001$ and independence from signal. Correlated dark events require the joint calibration in place of the product. Space launches beyond recovery and fix a common coincidence window before testing. Count unobserved late modes against coverage. These formulas compare particular devices. A classical field with the same intensity and Poisson detection gives the same calibration rates.

## Predeclared comparison

At efficiency .6 in each arm, vacuum gives .001 and $(f_1,f_2)=(.1,0)$ gives .030524912. With a combined absolute bias allowance of .0015, [13,091 independent launches](outgoing-test.csv) suffice for one-sided risk .01 by $\exp[-2N(\Delta/2-.0015)^2]$ with $\Delta=.029524912$ using the unrounded values. Above .015762456 reject ideal vacuum in this pair. Below reject that particular leak. A tie or a missing-gate bracket across the boundary is inconclusive. The port calibration is separate. This is the sole primary comparison here. For a joint coverage claim using both tests split the error budget in advance.

At fixed settings an error in $b_0$ costs at most its absolute size. Additional error in $\sum_j\lambda_j f_j\eta_j$ costs at most the absolute change in this exponent. Bound drifts, imperfect timing, saturation and correlations separately. Independent rate calibration and a worst-case mode response bound are required. If the combined allowance fails, withdraw the declared risks. A no-click detector blind to one outlet can miss a nonempty field with probability .39347 per launch.

For illustration a measured rate at the nominal dark value gives a conservative one-sided bound about .02463 on the **base probability of nonvacuum** using the midpoint allowance and fixed background and efficiency. Here the allowance must already include their effect, with .6 a valid lower bound on efficiency. More generally use the lower confidence endpoints of background and efficiency and upper endpoint of the raw rate without reusing the same error twice. This design alone has little power to certify a worst-case instrument. No apparatus was run.

## Attempts to break the comparison

* [Counting sums](outgoing-data.csv). Explicit thinning and separate monitoring sums with exclusive per-mode cutoffs 3, 6, 12 and 24 reproduce the closed exponentials to $10^{-9}$ at the final cutoff. Unmodified passage gives .45173718. The held-out efficiency .2 gives .01094022 for the specified leak. Zero efficiency loses the entire contrast.
* [Phase control](outgoing-phase.csv). With a common phase the normalized difference of the two single-excitation basis states has zero weight in the base mixture, up to roundoff below $10^{-30}$. A device that emits only on that projection can pass the silence test alone. Independent phases give it weight .18394 and corrected click probability .11036. This is a counterexample to the source assumption for the monitor in isolation.
* [Rare burst](outgoing-tail.csv). Emit only on incident occupation $(8,0)$, which has weight $3.5641\times10^{-8}$. With a power supply capable of emitting $10^{12}$ quanta, the mean outgoing occupation exceeds 35,000 while the extra click rate stays below $3.57\times10^{-8}$. Increasing the burst gives no finite mean-energy guarantee. The row emitting eight needs no added energy. It already defeats uniform inference on rare inputs.
* [Arbitrary reference check](outgoing-reference.csv). Rotate the two single-excitation measurement vectors by $\theta$ and prepare $\cos u|0\rangle+\sin u|1\rangle$ on the first outcome, vacuum otherwise. This uses a phase source. Apply the Kraus matrices tensored with identity to a reference with Schmidt weights $x,1-x$. Independently compute the trace norms in the classical blocks from $\|aa^\dagger-bb^\dagger\|_1=\sqrt{(\|a\|^2+\|b\|^2)^2-4|a^\dagger b|^2}$. Agreement is within $10^{-9}$. At $\theta=u=.1$ and $x=.7$ the joint trace distance is .12905 against a bound .24454. At $\theta=0$ the distance equals $.7|\sin u|$, linear at small $u$ while the click excess is quadratic.
* [Energy balance](outgoing-balance.csv). Isometries on blank and the two one-excitation states satisfy $V^\dagger V=I$ and $H_{\rm out}V=VH_{\rm in}$ exactly in the array checks. Input amplitudes are $\sqrt{.7}$ and $i\sqrt{.3}$. The table uses clock labels 1 and 2 for separate settled readings. A delayed release changes the stored fraction from 1 to 0. Repeated destructive observation of the same pad is unnecessary. Use independent launches at the two times.

Run outgoing.py and outgoing_plot.py as in [Replay](README.md#replay). The calculations are deterministic. The grid and the proposed experimental sample size have different meanings.
