# 67F · Two marks and one dark port

[Index](README.md) · [Prior work and test design](twodark-protocol.md) · [Program](twodark.py) · [Data](twodark-data.csv) · [Optimization](twodark-check.csv) · [Controls](twodark-control.csv) · [Trials](twodark-trials.csv) · [Replay](README.md#replay)

A lamp starts with half a payment saved. To write twice it must receive at least one and a half payments from the next two pulses. If each pulse carries one unit, that means taking at least **three quarters on average**. Unequal waves cannot cancel perfectly at a balanced mixer. This gives us a way to test the energy assumption without measuring the split on the same pulse.

Suppose the same lamp alone reports twice in 39.41% of direct tests, adding the cases of A twice and B twice. The split-wave payment model below needs an average **2.38%** or more dark-port reports in the two interference tests. Ordinary photon counting in our noisy example predicts **0.55%**. This is a conditional comparison of models. We have no measurements and the energy and detector assumptions are essential.

![Taking three quarters forces a minimum at the dark port. The bound loses force as the available store increases.](twodark.png)

## The smallest experiment

Prepare two independent narrowband pulses in succession. A balanced splitter feeds two arms with a fixed phase reference. Use fresh random switches downstream. Place the direct receivers in the arms on one setting and recombine the two waves into sum and difference ports on the other. Calibrate the phase so that identical input waves cancel at the difference port. Call this the dark port even when it receives some light.

| Schedule | Measurement | Recorded term before multiplying by three |
|---|---|---:|
| M | Mix at the first gate, then end | −1 for a dark flag |
| DM | Direct first, mix second even after a miss | −1 for a dark flag |
| DD | Both direct | $+c$ for the same sole lamp twice |

All other scores are zero. Keep every pattern, including both flags at the mixer. Decide to mix with probability one third after the first fields are fixed. After a direct gate decide again with probability one half after the second fields are fixed. This makes the three schedules equally likely without revealing a future decision. No survival condition on the first report is allowed. A block is the experimental trial.

## Why the interference bill is unavoidable

The classical alternative carries complex amplitudes $a,b$ into the choice plane, normalized by $\|a\|^2+\|b\|^2=1$ **per pulse**. The norm counts transferable energy. Allow different temporal shapes and unrestricted memory. Use the full calibrated linear mixer with no unmeasured exits. For a selected arm's share $u$ the normalized dark energy obeys
$$
 R=\tfrac12\|a-b\|^2\ge f(u)=\tfrac12-\sqrt{u(1-u)}.
$$
This is the [known visibility bound](twodark-protocol.md) by Cauchy–Schwarz. Equality uses aligned, proportional waves. The function is convex and increasing above one half.

Let $K\ge0$ be the maximum available store per direct lamp at block start and between gates. Each paid mark costs one unit by its gate boundary. No outside work, returns from a spent mark or transfers from the other arm may fund it. On a DD repeat, whichever lamp won, its two incomes satisfy $u_1+u_2\ge2-K$. Thus Jensen's inequality gives
$$
 R_1+R_2\ \ge\ 2f\!\left(\max\{\tfrac12,1-K/2\}\right)
 =1-\sqrt{1-(1-K)_+^2}=g(K).
$$
Here $x_+=\max(x,0)$. Both $R$'s describe the dark energies that the incoming waves would have produced at the alternative mixer. They are computed along the direct history. Nonrepeat blocks have nonnegative cost. At $K=.5$, $g=1-\sqrt3/2=.1339746$ in two gates.

The first incoming field has the same distribution in M and DD. The second has the same distribution in DM and DD because they share the entire first direct procedure and the second choice is fresh. The second pulse may depend on the first report. Consequently the two observable mean dark energies add to at least $g(K)P_{\rm repeat}$. This needs no assumption that a first mixed pulse would leave the second one unchanged.

Assume an independent monitor calibration giving mean dark flag at least $\lambda R$ for every admitted input and every prior state, $\lambda=.90$ here. A dark click need not itself be a full payment in the energy budget of the **direct** lamps. With $c=\lambda g(K)$ the mean score satisfies
$$
 W=c\,P_{\rm repeat}-P_{\rm dark,M}-P_{\rm dark,DM}\ \le 0.
$$
This bound is sharp for the idealized observations at $K=.5$. Draw the desired direct record in advance. On repeats send 75% to that lamp on both gates, otherwise split equally. A repeating lamp has .25 left after the first payment and zero after the second. Equal splits cover all records with at most one mark per gate and no repeat. Fix the phases for maximal cancellation and use a linear dark response. There is no need to anticipate the settings. At $K<.5$ even other patterns may require imbalance. At $K\ge1$ the repeat bound itself disappears.

## The conventional prediction beside it

Use one occupied mode and vacuum elsewhere. Per gate prepare zero, one, two photons with probabilities .01, .98, .01. The ideal one-photon direct weights are $(.5,.5)$, and the mixed weights are $((1+V)/2,(1-V)/2)$ with calibrated contrast $V=.988$. Model the contrast reduction independently for each photon. For example each photon can carry a privately randomized phase sign. Common phase noise for both photons would change the joint law. Count at efficiency .90 with independent false probability .0001 per recovered counter per gate.

For total one-photon weight $p$ in a subset of $l$ lamps its silence probability is
$$
 B(p,l)=.9999^l\,[.01+.98(1-.9p)+.01(1-.9p)^2].
$$
The probability of A alone is $B(.5,1)-B(1,2)=.4438914$. The repeat probability is twice its square, .3940792. Each dark probability is $1-B(.006,1)=.0054992$. Thus $W=.0365186$ against zero. With ideal photons and perfect readout the repeat rate would be one half and the dark rate zero. Standard optics simply propagates two amplitudes and applies the specified number and detection laws. It makes no claim that both arms receive classical half payments on each launch.

The [.01 two-photon component](twodark-data.csv) is part of the comparison source. The strict classical bound uses unit waves. If classical inputs can carry more energy, the same bound cannot be asserted just by substituting a mean. Neither a click efficiency measured on photons nor an average power calibration establishes a dark response lower bound for every classical waveform.

## Verification and ways the test fails

* Direct enumeration over photon routes, losses and false flags agrees with all four analytic probabilities per gate within $10^{-10}$. The [numerical minimum](twodark-check.csv) computes dark energy through a complex matrix and varies how to divide the required income between gates. Its error is below $10^{-8}$. The unrestricted two-share grid at $K=.5$ overestimates the answer by .01034, .00233 and .000569 at 31, 127 and 511 intervals respectively.
* [The controls](twodark-control.csv) retain attempted repeats that ran short. Suppressing these marks from fixed half waves gives no repeats at $K=.5$. An external supply can pay them all. Revealing the schedule lets the source send unequal waves only on direct tests, apparently beating the bound. An uncalibrated or bypassed monitor also invalidates the inference.
* **Even without a choice leak**, take ideal exclusive marks at efficiency .8, drawn ahead. Send identical waves down both arms. Set each gate's total energy to its direct mark bit plus half the repeat bit plus .04. The mean at each gate is $.8+.5(.8^2/2)+.04=1$. Every indicated payment clears, yet interference is perfect. The varying total carries information hidden by the mean. This control concerns the repeat and dark score, without matching the entire bright energy distribution.
* At the held-out $V=.95$ the prediction falls to .00233, below the registered threshold. Loss of coherence can prevent the test from working.

[Simulated observations](twodark-trials.csv) give $W=.03629$ in 300,000 independent blocks, seed 67006. Each four-bit word records the two flags at each gate, bright then dark at a mixer, with the absent second gate in M padded by zeros. The registered rejection threshold is above .018. Allowing .004 adverse mean error, Hoeffding's bound with score range $3(1+c)$ gives false rejection below $3.1\,10^{-5}$ and miss risk below $1.4\,10^{-5}$ under the stated models. Include uncertainty in the monitor response, power, mark cost, capacity, phase, switches, missed events, crosstalk and recovery. Error budgets are assumptions awaiting independent data. This is neither a Bell test nor evidence against quantum mechanics.

**Decision.** The least possible dark energy is the squared distance between the two arm amplitudes divided by two. The physical statement comes from connecting that distance to the bill for two material records. The need for a measured payment remains. Can the bright and dark energies together replace the requirement of unit input on every launch?
