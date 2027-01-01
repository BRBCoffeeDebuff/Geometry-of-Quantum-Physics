# 74F · When color changes a meter's sensitivity

[Index](README.md) · [Prior work and test design](colorbalance-protocol.md) · [Program](colorbalance.py) · [Data](colorbalance-data.csv) · [Same curves](colorbalance-scan.csv) · [Alternative sources](colorbalance-alternatives.csv) · [Optimization](colorbalance-lp.csv) · [Power](colorbalance-power.csv) · [Trials](colorbalance-trials.csv) · [Replay](README.md#replay)

**Changing a color and changing the sensor can cancel exactly.** In the two simulated preparations below, the second color delivers either one unit of action or 1.2 on every active pulse. A lower phase sensitivity in the second device makes the curves coincide at every setting. Even the uncalibrated energy displays agree.

![Two identical reference curves. An independent comparison of energy separates the two possible whole-pulse ratios. With equal splits allowed the same data give a much wider interval.](colorbalance.png)

The extra measurement we need under a specific assumption is simple. Compare the **average energy** at the two colors on one independently calibrated scale. That can be a ratio. We need no absolute joule per pulse to ask whether the actions are equal. We do need to know how many pulses delivered something.

Here the two reference rates reveal that fraction if all active launches of a given color deliver one fixed amount to one side. Remove that premise and an equal split can look like a blank. In the very same example, we can now explain an apparent 20% difference with identical amounts. The bottom line in the graph uses the exact data. The upper two intervals include a sampling and calibration allowance.

## The model and what to compare

Fix the physical clock, receiver, paths and readout. Select two narrow angular frequencies $\omega_1,\omega_2$ on interleaved launches. Keep blanks. Let $L,R$ be nonnegative energies actually delivered to two contacts and $M_i=\mathbb E_i(L+R)$. Dividing by $\omega_i$ converts energy to action for a narrow line. The target is at the contacts. An upstream emission claim also needs the intervening losses.

For each color take a stable, possibly color-dependent sensitivity $\beta_i>0$ in radians per energy. Randomly select the setting on an unchanged deposited ensemble and read the difference output of a separate phase reference. Following [74E](doubleturn.md), take
$$
 U=\beta_i(L-R),\quad q_i=\mathbb E_i\sin^2(U/2),\quad t_i=\mathbb E_i\sin^2 U.
$$
There is also an uncalibrated energy readout $g_i M_i$ with unknown gain. These are ensemble readings. A trusted individual nonzero-event indicator would supply extra information.

Without an external link between colors, multiply both energies of color $i$ by $\lambda_i>0$ and divide both sensitivities $\beta_i,g_i$ by $\lambda_i$. This leaves every phase setting and the indicated energy unchanged. One physical detector can have a response curve with either pair of gains. Smoothness does not fix it. The true action ratio changes by $\lambda_2/\lambda_1$. This is the ordinary ambiguity of a product of an unknown signal and an unknown gain.

### When one ratio suffices

Suppose each color gives a blank or an amount $\omega_i a_i$ entirely in one port, with arbitrary unknown probability of the two destinations. Write $\pi_i$ for the active fraction. Neither the nonzero action $a_i$ nor the gain is supplied. If $q_i>0$,
$$
 p_i^*=\frac{4q_i^2}{4q_i-t_i}=\pi_i,\qquad
 \frac{a_2}{a_1}
 =\frac{M_2}{M_1}\frac{\omega_1}{\omega_2}\frac{p_1^*}{p_2^*}.          \tag{1}
$$
Indeed with $s=1-\cos(\beta_i\omega_i a_i)$, $2q_i=\pi_i s$ and $4q_i-t_i=\pi_i s^2$. The angle can include extra turns. With $q_i=0$ the pulse could be invisible and this test stops. No calibrated phase gain, principal-angle assumption or direction measurement is required.

One positive real energy ratio removes the one relative freedom left by the scaling transformation for this target. An equivalent input is the relative energy gain if the two indicated means are available. Supplying neither leaves every positive ratio possible. Supplying either still leaves the common absolute scale free. With an independently trusted count of active launches use its fraction in (1) and skip the phase tests altogether.

| Source | Frequency | Active fraction | $q$ | $t$ | Actual mean energy | Indicated mean |
|---|---:|---:|---:|---:|---:|---:|
| A or B, first line | 1 | .75 | .46020 | .71128 | .75 | .75 |
| A, second line | 1.6 | .60 | .47655 | .39220 | .960 | .864 |
| B, second line | 1.6 | .60 | .47655 | .39220 | 1.152 | .864 |

In units with $\hbar=1$, an ideal blank or single absorbed photon gives A. A classical source sending energy $\omega_i$ in whole random pulses with the same probabilities gives precisely A too. The reference follows by interfering equal arms with relative phase $U$ or by taking the expectation of the controlled phase on commuting quantum energy observables. B is a deliberately different amount law, which could also arise from an active device supplying extra energy. No observation here distinguishes an underlying quantum source from a classical preparation with the same deposit law.

### What still follows if the source can split

Define $\pi_i=\Pr_i(L+R>0)$ and $a_i=M_i/(\omega_i\pi_i)$ as the **conditional mean** action on nonempty launches. Put $S=1-\cos U$. Cauchy–Schwarz on the active set gives
$$
 p_i^*=\frac{(\mathbb E_i S)^2}{\mathbb E_i S^2}\le\pi_i\le1.
$$
This uses only the moments, since $S=0$ on blanks. It does not require a cap. Thus with $D=M_2\omega_1/(M_1\omega_2)$ one has
$$
 D p_1^*\le a_2/a_1\le D/p_2^* .                                  \tag{2}
$$
For any feasible nonzero pair of rates and positive known mean the entire interval is attainable with unknown independent gains. Choose any $\pi_i\in[p_i^*,1]$. Give every active pulse energy $M_i/\pi_i$. On a fraction $p_i^*$ of **all** launches send it entirely to one port. On a fraction $\pi_i-p_i^*$ split it equally. Pick $\beta_i$ so the exclusive pulse turns through $\arccos(t_i/(2q_i)-1)$. The balance is blank. This reproduces the data. Varying the two active fractions realizes all ratios between the endpoints.

For B we obtain $D=.96$, hence $[.72,1.60]$. Even if a complete scan of the signed difference is added, our examples match at all settings. Keep the first color and change B's second one to 60% exclusive units and 12% equal unit splits. All active amounts are now one. Keep the 70/30 odds on exclusive pulses and set the phase gain so these still turn by 2.2 radians. Both the mean and the full signed phase law agree. The extra 12% were drawn from the blank pool. [Continuum of alternatives](colorbalance-alternatives.csv).

A different failure is a loss of one sixth of the second pulse energy **before both measurements**. A 1.2-unit input then delivers one unit. No downstream test of deposited energy alone can exclude that source. This describes fractional transfer of energy. Ordinary independent whole-photon loss would instead increase the blank fraction.

## Experimental controls and precision

Aggregate many launches for a heat comparison and use calibrated electrical substitution on the same energy scale. Test dark baselines, heating location, transfer efficiency, delay, dead time, spectral width and leakage by independent injection and recovery measurements. Verify that the two phase settings differ by a factor of two and leave the stored pulses unchanged. Compare integrated heat to **all** launches of each color. A separately calibrated sample requires stability under switching. A photon count multiplied by an assumed photon energy would put the desired relation into the calibration. The allowance below includes optical versus electrical heating differences. It is a design target and has not been demonstrated for this apparatus. See the [prior work](colorbalance-protocol.md).

For four independently estimated rates with $n$ launches each use radius
$$
 e=.001+\sqrt{\log(8000)/(2n)} .
$$
The first term bounds absolute bias, the rest gives at least .999 simultaneous coverage by Hoeffding over eight tails. For each pair propagate its clipped box through $4q^2/(4q-t)$. For fixed $q$ this increases with $t$. For fixed $t$ the only interior minimum is $q=t/2$. Use the lower $t$ and that point clipped to the $q$ interval for the lower bound, and the maximum of the two endpoints at the upper $t$ for the upper. Where the denominator might vanish use the trivial upper bound one. Treat inconsistent boxes as inconclusive and check the instrument. Divide the external ratio by $1\pm.005$ to enclose the true value under the stipulated hard relative error. Insert the extremes in (1) and reject equality in the specified model only if the resulting interval excludes 1.

At $n=262,144$ per cell, $e=.0051403$. With rates at their expectations the intervals are [.9753,1.0254] and [1.1703,1.2305]. Centering a box of twice the radius on B and allowing the energy ratio to err in both directions still gives a lower limit of 1.14145. This guarantees power at least .999 for the registered challenge under the assumptions. With zero biases all 20,000 large B runs rejected and no A runs did. At 1,024 per cell only .415% of B runs rejected. This tests two particular colors and conditional assumptions. A common value at two colors never proves universality.

### Reproduction and decision

Run `python3 -B LocalExchange/colorbalance.py` in a disposable copy. Seed 74006. Identity tolerance $10^{-9}$. Independent linear programs minimizing active weight on phase grids had largest excess .000256 at 64 subdivisions and below .000001 at 1,024 for the three tested colors. The checks include a held-out 1.31 frequency, homogeneous rescaling, full turns and partial loss. The scan is deterministic.

The smallest extra calibration in this model is relative. The statistical efficiency is modest and direct, calibrated active counts would be simpler. The open premise is whether one energy per active pulse and one occupied port can be checked **before** using (1), without a known absolute coupling or maximum. A reference that turns in the same direction for both ports would see an equal split.
