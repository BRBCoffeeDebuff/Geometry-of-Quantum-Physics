# 35R · What a laboratory could reject

[Reader's guide](retap.md) · [Proof](retap-proof.md) · [Preselected comparison](retap-protocol.md) · [Code](retap.py)

## A single preselected contrast

Use a source calibrated independently for a three-unit input in one mode, vacuum in the others. Choose a balanced splitter, then a tap sending three quarters of the chosen output to a monitored port. Keep every launch. The score is one if the monitor received no energy and zero otherwise. A direct monitor of three eighths of the initial power provides a calibration check. Observe the other ports as well to test completeness of collection. All energies are in units $a\omega$.

* Ordinary ideal quantum optics, or three classical tokens assigned independently, gives $(5/8)^3=.244140625$.
* The [35Q alternative](quiet-proof.md#what-can-still-go-wrong) allocates zero or three to the chosen output with probability $1/8$ each. With probability $3/4$ it gives $3/2$. Under the same downstream power response the predicted quiet probability is $(1+s^3)/8+3s^{3/2}/4=.220703125$ at $s=1/4$. This treats the downstream tap as a binary readout. It does not assert that the fractional device extends to arbitrary consistent networks of calibrated taps.

Choose the ordinary model above .232421875 and the specified alternative otherwise. The difference is .0234375. For .003 total adverse bias in each model the [sample size](retap-test.csv) is $\lceil\log(100)/(2(.0234375/2-.003)^2)\rceil=30{,}291$ by the bounded independent-sample inequality. Each wrong-direction probability is at most .01 for this fixed pair. Calibrations require separate data. No other setting was selected for a decision.

Use interleaved blanks, independent power and spectral checks, source number verification, known dark, saturation and recovery behavior, and full accounting of unmonitored modes. Set the live window and the handling of unreadable flags in advance. Count every missing launch against the bias budget. Do not retain only triples in the final readout. For an ordinary monitor with efficiency $\eta$, no dark counts and independent response to photons, replace $1-s$ by $\eta(1-s)$. At $\eta=.8$ the ordinary result is .343, exceeding the allowance by a large margin. This substitution does not calibrate a detector on hypothetical noninteger energies. A separate bound on the downstream quiet response over the relevant domain is indispensable. If the apparatus cannot supply it the numerical comparison loses its stated guarantee. Direct calorimetry of both branches would be preferable if sufficiently accurate.

## Quantitative meaning of the polynomial

If measured discrepancies in the route comparison, conditional calibration errors and other adverse effects together permit $|\mathbb E Z^j-m_j|\le\epsilon_j$, then

$$
 \left|\mathbb E P_x(Z)-\sum c_jm_j\right|
 \le \sum_{j\ge1}|c_j|\epsilon_j .
$$

The zeroth moment is exactly one. At a fractional $x$ this gives a lower bound on the largest necessary error by dividing the magnitude of the negative target by the sum of nonconstant coefficient magnitudes. For example, at $p=1/2$ and $x=1.5$ the [bound](retap-cert.csv) is .00005208. At $x=4.125$ it is only $3.69\times10^{-19}$. At a known integer $n$, divide the right hand side by the minimum of the nonnegative polynomial over $Z=q^y$ with $y\in[0,n]$ at distance at least $\delta>0$ from every integer. When that set is nonempty this bounds the probability of such an error in the allocation. For $n=1$ with an independently calibrated mean, a direct bound uses the minimum of $1-y+sy-s^y$ over $[\delta,1-\delta]$ instead.

A discrepancy budget must include uncertainty in the assumed scale and energy bin. For example $|s^y-s^{y'}|\le|\log s||y-y'|$. Apply the same bound with $s$ replaced by $1-p+ps$ for variation of the direct target. A bin straddling a proposed total does not give exact support $Y\le x$ at its center. Widen the support, bound the polynomial excursion on the added interval, or restrict the theorem to the ideal preparation. At $x\le N$ an absolute error in $p$ costs at most $N(1-s)/(1-p_{\max})$ times that error for $p_{\max}<1$. To turn several comparisons into one test use simultaneous error intervals, for example allocating a total error probability across every setting, energy bin and route by a union bound. No such data were used here.

## Controls that expose the assumptions

1. **Totals hidden by averaging.** Let 3, 4 and 5 occur equally often, followed by a balanced ordinary split. In the joint probabilities of $(Y,X-Y)$ add .02 at $(2,1),(1,3),(3,2)$ and subtract .02 at their transposes. All entries stay nonnegative. Both marginal distributions, the total law and the two endpoint probabilities at each total are unchanged. Thus every unconditioned single-branch tap passes. [Conditioning on the observed total](retap-mixed.csv) reveals the change. This example does change the conditional mean.
2. **Memory.** A tap told the original $x,p$ could output a blank flag with probability $(1-p+ps)^x$ ignoring $Y$ entirely. This illustrates a dishonest flag. Even with a genuine zero measurement, for the altered allocation the tap can keep probability one of silence at $Y=0$, use $s^3$ at $Y=3$, and use $(s+s^2)/2$ at $Y=3/2$. It can route all the available energy onward on a quiet trial and otherwise send some to the monitor. This reproduces every desired blank probability while violating the calibrated history-independent response. Tagging the path in a hidden mode can matter.
3. **Removing a setting.** With $n=3,p=1/2$ and no separate endpoint tests, [one perturbed law](retap-min.csv) puts 14.45% on half-integers while passing the first five settings. Its sixth error is only $5.60\times10^{-7}$. With both endpoint probabilities known a different example passes the first three settings and differs on the fourth.

## Numerical audit

Run retap.py and retap_plot.py from [the replay environment](README.md#replay). No pseudorandom trials. The [optical calculation](retap-data.csv) uses successive normalized creation operators from [weak.py](weak.py) on each actual branch, including vacuum. The direct, cascaded and analytic values agree within $10^{-9}$. The polynomial and perturbation calculations use Python decimal arithmetic with 94 significant digits. The analytic sign proof is independent of that precision.

An independent linear program minimizes the maximum deviation of the prescribed moments on positive laws over 24, 96 and 384 uniform subintervals of the allowed energy range. [Grid results](retap-grid.csv) give the solver's slack, raw mass normalization error, minimum weight, solver status and the **recomputed** error after clipping any negative weights and normalizing. These fits supply numerical upper estimates on the least error, without certifying optimality. On the 96-interval grid for $x=4.125,p=.5$ the raw normalization missed by $1.71\times10^{-8}$ despite requested feasibility tolerance $10^{-10}$. An initial $10^{-8}$ quality check failed. The $x=4,p=.3$ row even returned error over $10^{-7}$ after repair although an exact supported solution exists. Small coefficients and nearly dependent powers defeat the optimization. We kept the failed checks visible and use neither solver tolerances nor zero printed slack as proofs. The final [plot](retap.png) contrasts the bound and actual fits, with high settings much harder to resolve than the first.
