# 92E · When a weaker monitor reveals more

[Index](README.md) · [Prior work and test design](oddcount-protocol.md) · [Program](oddcount.py) · [Data](oddcount-data.csv) · [Linear programs](oddcount-lp.csv) · [States](oddcount-states.csv) · [Controls](oddcount-controls.csv) · [Power](oddcount-power.csv) · [Replay](README.md#replay)

**Turn down the light reaching the monitor.** If the only question were whether any light arrived, this would hurt. Here we want to distinguish one photon from three. Both reverse sign under a half-cycle turn. Both always trigger an ideal on/off gate. Pass each photon to the gate with probability .35. One triggers it 35% of the time, three trigger it about 72.54% of the time. This gives a second way to tell them apart.

Use the [same late sign comparison](phasesign.md) on independently prepared launches. With the nominal simulation probabilities, including source and receiver imperfections, 98.18% of the sign guesses are correct. The .35 monitor clicks on 14.99% of launches. These two rates force **at least 30.85%** probability of exactly one photon among the modes exposed to the sign, under the stated dynamics and monitor calibration. The actual probability in the simulation is 42.79%.

![The lower bound falls to zero at unit efficiency. Very weak monitoring also amplifies calibration and sampling errors.](oddcount.png)

## An exact bound

The source is arbitrary. The independent private bit acts only by identity or the optical half-cycle turn. The reader has arbitrary quantum memory. The shifted system can contain any number of modes and photons. Write $p_j$ for the probability of total number $j$ in those modes. For the probability $P$ of guessing correctly put
$$
 P_*=\max(P,1/2),\quad
 r=1/2-\sqrt{P_*(1-P_*)},\qquad c_j=1-(1-\eta)^j .
$$
The other random arm measures the inclusive click probability $C$. Assume its click effect dominates the operator that equals $c_j$ on sector $j$ for known $0<\eta<1$. Independent thinning of every mode at efficiency at least $\eta$ suffices. Then
$$
 \boxed{p_1\ \ge\ \max\left\{0,\frac{c_3 r-C}{c_3-\eta}\right\}.}
$$

**Reason.** Write $o$ for the total odd weight. By [binary phase discrimination](lastsign.md), even a reader with the purification has success at most $1/2+\sqrt{o(1-o)}$. Thus $r\le o\le1-r$. Every odd contribution beyond one contains at least three. Hence $C\ge\eta p_1+c_3(o-p_1)$. In particular $C<\eta r$ means incompatible assumptions or data, even if the displayed lower bound is below one.

**Sharpness.** For $\eta r\le C\le c_3r$, set $p_1$ equal to the bound and place all other odd weight $r-p_1$ at three. Put the remaining mass at zero. A pure superposition realizes the specified overlap and attains $P$ for $P\ge1/2$. A reference can supply the complementary occupations at a fixed total number. For $c_3r\le C<1$ start with mass $r$ at three and the rest at zero. Continuously transfer both masses in the same proportion to sufficiently high odd and even numbers, preserving odd weight. This reaches any such $C$ at a uniform efficiency $\eta$, with zero single weight. Sharpness here uses $P$ as a success **lower limit**. Below half such a limit can be met by guessing blindly. If every answer is binary and the exact success is below half, reversing the answers can reveal information. At $C=1$ the lower bound zero holds, for example with perfect monitor efficiency above its guaranteed minimum and occupied higher sectors. A uniform efficiency strictly below one cannot give exactly one click probability on a normal state. With a perfect threshold detector, exchange one for three freely. There is no positive general lower bound.

## How much calibration really matters

For a number-preserving relative unitary $U$ fixing the vacuum vector, let $z=\operatorname{tr}(\rho U)$ on the shifted system. The success requires $(1-\operatorname{Re}z)/2\ge r$. On sectors other than vacuum the operator $H=(I-\operatorname{Re}U)/2$ is between zero and one, with $\operatorname{Re}U=(U+U^\dagger)/2$. If $H$ on the **two-photon sector** is at most $c_2/c_3$, then the click effect dominates
$$
 c_3 H-(c_3-\eta)\Pi_1 .
$$
Check each sector separately. The bound therefore survives arbitrary phase behavior above two. For a common per-photon turn $\pi+\epsilon$, the two-photon weight in $H$ is $\sin^2\epsilon$. A turn of $\pi/2$ fails the condition. A coherent equal superposition of zero and two then identifies the bit perfectly with no singles. [Controls](oddcount-controls.csv) show this false positive under an incorrect calibration. A sector-by-sector response on diagonal inputs alone would not guarantee an operator inequality if the monitor coherently mixes sectors. Extra paths carrying the sign also invalidate the result.

A monitor with uncertain efficiency must use a verified lower bound. Reporting .80 when the true value is .35 yields a nonsensical inference above 100% in this example. Physically attenuating a pulse happens before the click. Deleting a fraction of already recorded clicks cannot supply this number dependence.

## Check and scope

Run **python3 -B LocalExchange/oddcount.py**, seed 92005, in the [pinned environment](README.md#replay). [100 linear program comparisons](oddcount-lp.csv) keep sectors through 2, 3, 8, 40 or 100. Blank cells denote infeasible truncations. The largest agrees to $10^{-8}$ in the listed cases. The constructive proof covers arbitrarily large numbers. [540 random states](oddcount-states.csv) check the ideal and perturbed phases. The [efficiency sweep](oddcount-data.csv) keeps the input fixed and changes the calibrated monitor only.

For the [one registered comparison](oddcount-protocol.md) at $\eta=.35$ insert the .9975 one-sided binomial lower success minus .001 and upper click probability plus .001, clipped to physical limits. Use two million independent launches per arm, assign missing sign records as wrong and missing monitors as clicks. Reject $p_1\le.25$ only if the resulting lower bound exceeds .25, with combined risk .005. In [10000 simulated experiments per setting](oddcount-power.csv) the mean lower confidence bound with complete records was .29529. The test rejected in 99.85% with .5% missing, and in none at .7% missing. This changes the monitor from [92D](phasesign.md) and uses separate draws.

This is a statement about the shifted arm, including all its modes. The untouched reference can contain any number of excitations. The derivation assumes quantum number sectors and a detector law, and supplies no universal value of action. Its value is that an unknown brightness distribution need no longer be fitted.
