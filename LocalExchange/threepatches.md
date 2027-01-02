# 87H · Three movements leave uncovered readings

[Index](README.md) · [Prior work and test design](threepatches-protocol.md) · [Program](threepatches.py) · [Data](threepatches-data.csv) · [Blocks](threepatches-trials.csv) · [Angles](threepatches-angles.csv) · [Exact checks](threepatches-small.csv) · [Power](threepatches-risk.csv) · [Binary test](threepatches-binary.csv) · [Replay](README.md#replay)

**Three different movements can fool the two-click test. They have a harder time hiding the whole power split.** Use a rarer first answer and measure the final ratio of the two powers. Each possible movement can carry the small initial patch only into a limited band of readings. Let the device choose its three most favorable bands after we collect the data. Count how many early positives it still cannot explain.

![In two simulated blocks, the three movements had zero unexplained readings while fresh ranks had 57. Bar heights count all starts producing the indicated joint record.](threepatches.png)

## What to measure

In a calibrated local oscillator or wave emulator use first threshold $p=1/64$. Convert the normalized second share $u$ to polar angle $\theta=\arccos(1-2u)$. The full record includes the trigger, first label, two powers, time, calibration status and any missing output. The score is an **absolute count of starts** with both first label A and an angle outside the best cover. No conditional rate or dropping failed launches. A missing reading provides no evidence against the device. It consumes error budget.

This analog alternative requires a fresh independent uniform second rank. It tests the receiver. Two independent projective photon detections give the corresponding binary probabilities but do not supply a continuous hidden share. Classical optics with the same readout and controls predicts exactly the same geometry.

## Geometry and rejection rule

Set $p_\pm=p\pm .00025$. At this fixed gain allow any switching among three reference maps of angular stretch at most $K=1.05$ on the first cap of radius $a=\arccos(1-2p_+)$. Switching can depend on the seed. Each good run deviates at most $\eta=1^\circ$ from its chosen reference. The final polar angle error is at most $\delta=.5^\circ$. Calibrate angle itself, including near the poles where converting power error to angular error is sensitive. Bound gross errors by $\epsilon=.0001$ per independent start, including missed records and timing faults. Systematic calibration confidence is separate.

By [87G's cap bound](firstcap.md), each group of measured polar angles has diameter at most
$$
 D=2(Ka+\eta+\delta)=33.4008^\circ\quad\text{(rounded)}.
$$
Indeed polar angle is distance to the north pole, a function of Lipschitz constant one. Therefore the minimum number $M$ of measured early positives outside three freely placed closed intervals of length $D$ is at most the number of gross faults. Use the exact expression.

**Reject at $M>8$ in 20,000 independent starts.** The binomial upper tail at rate .0001 is .00023719. Neither the weights nor the three maps need to be estimated. A device changing continuously among many maps is outside the null.

Sort recorded angles $x_i$. For the best coverage with $k$ intervals from position $i$, skip $x_i$ or begin an interval at it and add the best coverage with $k-1$ intervals starting after $x_i+D$. Take the larger. An interval covering the first retained point can always shift to start there without losing later points. The [program](threepatches.py) checks this recurrence against every subset of up to three starts in 330 small tests, including ties.

## Power after fitting the intervals

For the alternative assume independently on every start a uniform first rank and an independent fresh uniform second rank. Even if the first cut drifts, every good launch with first rank at most $p_-$ has label A. The second ideal angle has density $\sin\theta/2$ on $[0,\pi]$. Work in radians.

If $M\le8$ and at most eight gross faults occurred, then some three intervals of length $D'=D+2\delta$ cover all but at most 16 of these **ideal** early positives. Widening covers readout error. The possible extra eight missing or corrupted ideal positives are counted against power.

A union of $k$ such intervals has probability at most $\sin(kD'/2)$ for $kD'\le\pi$. Among sets of that total length the most mass is in the central band, by symmetry and monotonicity of the density on either side. For $k=3$ the bound is .78371. At least .0033255 of all ideal starts are early positives missing **any given** triple of widened bands.

The bands, however, are chosen after seeing the sample. If some cover works we can shift each used interval to the first ideal positive it covers. Repeated or empty intervals may be discarded. For $k$ distinct anchoring starts there are $\binom Nk$ choices, all must be early positives, and conditional on their readings the remaining trials are independent. A union bound gives

$$
 \Pr(M\le8)\le
 \Pr\{\mathrm{Bin}(N,\epsilon)>8\}+
 \sum_{k=0}^3\binom Nk p_-^k
 \Pr\{\mathrm{Bin}(N-k,p_-[1-\sin(kD'/2)])\le16\}.
$$

This does not assume independent errors after restricting to good records. The ideal starts must be independent and the total gross count must obey the stated tail bound. The [calculation](threepatches-risk.csv) gives power at least **99.976%** under these assumptions. The same expression with a different count of intervals applies while the total widened length is at most $\pi$.

## What if the bench only returns binary answers?

Take four separate angle windows in degrees, $[0,27]$, $(63,72]$, $(108,117]$, $(153,180]$. The 36° gaps exceed $D$. At least one entire window is vacant for good early positives under the three-map model. Recover the two outer masses from individual late cuts and the two interior masses by subtracting two cumulative probabilities each. Late cuts must compare the **same measured variable in law**, with independence of the late choice and no threshold-specific deformation. Use angle $t$ as setting $(1-\cos t)/2$. This design requires extra assurance about the comparator.

One conservative separate design uses 40 million independent starts per cut at the six interior endpoints, with gross bias at most .0001 per joint field. Bernstein's inequality at sampling radius .00009 and upper field mean $p_++\epsilon$ gives simultaneous error probability at most .000483 over six fields. Subtract .00019 per contributing field from each window estimate. Reject only if all four lower bounds are positive. The fresh ideal window masses after shrinking for half a degree of read error exceed twice the relevant margin, as checked in [the table](threepatches-binary.csv). This suffices for power above 99.95%. These are sufficient costs of two specified designs, with no assertion of statistical optimality. Do not combine the two significance levels.

## Independent checks and the surviving alternative

Seed 8708, 100 blocks of 20,000 starts per scenario. In the [three-turn control](firstcap.md) with the new first cut every block fit. So did every clustered-input block and every block with four altered angles and four deletions. Every fresh block failed to fit, with 50–83 unexplained starts. Every four-turn block and every random uniform-cosine block failed to fit too. [86Y](allthepairs.md) explains the latter exactly. Enough fresh motion can make the heights look fresh without replacing the wave. These are simulations. The numerical integration of the central-band mass agrees with the closed expression to $10^{-9}$. The binomial guarantees come from the inequalities.

**Assessment.** Geometry now gives a robust finite falsification of a restricted class of apparatus models. It has moved the source of independent choices into the control law. It still supplies no action spacing or microscopic reset. A useful next step is to bound the amount of newly supplied control randomness from analog data.
