# 74Q · A rotation replaces the frequency encoder

[Index](README.md) · [Prior work and test design](turnclock-protocol.md) · [Program](turnclock.py) · [Data](turnclock-data.csv) · [Survival](turnclock-cdf.csv) · [Refinement](turnclock-checks.csv) · [Trials](turnclock-trials.csv) · [Replay](README.md#replay)

**Let the incoming wave turn into an empty mode.** Give each arm its own initially empty companion and a reference intensity. As the companion fills, compare its intensity with the reference. Write down the first arm to reach equality and the time. No controller reads the gain and computes a frequency. The wave itself supplies the factor that used to be programmed.

At 70/30 with reference shares .35 and .65, halfway through a quarter turn the two companions carry .35 and .15. The first has just reached its reference. It wins. It has not received one unit of action. This is a comparison operation. The mechanism for a lasting record and a reproducible amount is still missing.

![The first threshold is reached halfway through a quarter turn in the example. The same speed gives faster first crossings with more reference modes.](turnclock.png)

The first arm and time together can have exactly the statistics of a fixed quantum measurement. **The intensity that caused the crossing fails that same test.** So can the waiting time alone if the rotations get out of step. There is an instructive difference between two and three physical modes.

## Geometry and assumptions

Use a classical input $g$ with $\sum_i|g_i|^2=1$, $p_i=|g_i|^2$, and a separate independent normalized complex field $z$ with uniform simplex shares $X_i=|z_i|^2$. Two calibrated total intensities must match. Fix $m\ge2$ physical modes, including any with zero input. Define $u=t/t_f\in[0,1]$ for a freely calibrated duration $t_f$. In each arm use the real mode rotation
$$
 (g_i,0)\longmapsto(g_i\cos\theta_i(u),g_i\sin\theta_i(u)).
$$
The input phases may vary independently. The two displayed outputs conserve their combined intensity and rotate between **modes**. No physical polarization rotation or synchronization of independent wave phases is required. The schedule of the coupling is a physical clock supplied by the apparatus. The reference is on a separate intensity meter so no cross term involving the phase of $z_i$ is measured.

Write $a_i=\sin^2\theta_i$ and assume smooth nondecreasing exposures from zero to one. Trigger when $p_i a_i\ge X_i$. A zero-input arm almost surely never triggers. A trigger exists by the deadline because the totals match. Exact simultaneous first crossings have zero probability for this ensemble. Manually prepared equality can generate multiple triggers and needs a rule of its own. Detecting a threshold, comparing times and retaining one record are extra operations. The rotation does not calculate a label by itself.

## Which first records are possible?

All arms are still waiting if $X_i>p_i a_i(u)$ for every $i$. The remaining simplex has linear scale $1-\sum_i p_i a_i(u)$. Its relative volume and incoming flux through face $i$ are
$$
 S_p(u)=\left(1-\sum_i p_i a_i(u)\right)^{m-1},\qquad
 f_i(u)=(m-1)p_i a_i'(u)\left(1-\sum_j p_j a_j(u)\right)^{m-2}.
$$
For the flux differentiate the volume as just the lower threshold on $i$ advances. Intersections of moving faces contribute no first-order volume at positive remaining scale. The sum is $-S_p'$. For two modes the exponent zero in the density gives factor one. The survival formula is the [known simplex formula](turnclock-protocol.md).

**A common rotation.** Put $\theta_i(u)=\pi u/2$. The first time satisfies $\sin^2(\pi u/2)=R$, the established minimum. Thus
$$
 S(u)=\cos^{2(m-1)}(\pi u/2),\qquad f_i(u)=p_i[-S'(u)].
$$
This is a change of clock in the known race. An ordinary fixed quantum measurement can measure the arm in the original basis and draw a delay with this common survival law. Equivalently its event effects are $[-S'(u)]\,du\,|i\rangle\langle i|$. They are positive and integrate and sum to the identity. This settles the marginal and time law on a single excitation. If applied to one side of a pair as a local quantum measurement, the same effects give a setting-independent local marginal for equal reduced states. They do not specify the post-measurement state. The classical comparison has no derived extension to entangled pairs. The ordinary delay model does not explain why these exposures, shares or this speed are present.

**Different rotations.** There is an exact classification for this experiment.

* For $m=2$ the joint density is $p_i a_i'(u)$ for any schedules. The same quantum construction works with a different delay for each arm.
* For $m\ge3$ the whole first record is compatible with a fixed quantum meter on every one-excitation input **if and only if the exposures agree at every time**. Sufficiency follows from the common formula with $S=(1-a)^{m-1}$. For necessity choose two axes $i,j$ and compare a fair lottery of the axes with a coherent equal combination of the two having a random relative sign. They describe the same density operator, so every fixed measurement must give the same survival curve. At any time the lottery averages $(1-a_i)^{m-1}$ and $(1-a_j)^{m-1}$. The superposition gives the power of the average. Strict convexity on $[0,1]$ forces equality of exposures. If all gains must be positive take limits of small nonzero admixtures.

This conclusion depends on the uniform **fixed-total** reference law. It does not require all physical detectors to have equal response times. A standard meter can always have arm-dependent delays. It is this particular threshold implementation that loses that freedom beyond two modes.

## Two ways to reveal too much

* **The triggering intensity.** With a common schedule the exposed amount at the first crossing is $p_wR$. In the two-axis lottery it exceeds .5 with probability $2^{-(m-1)}$ by the minimum law. For the equal combination it never exceeds .5. Their density matrices still agree. Even the binary case fails. Any extra event refining an ideal arm projector must have effect between zero and that projector, hence must be a constant multiple of it. A readable intensity with an input-dependent distribution within a sharp label cannot do this.
* **Another crossing.** If each arm keeps responding through the deadline, the lottery yields no second trigger. On the equal combination the chance of a second is $1-2(1/2)^{m-1}$, since both active shares must be below .5 and the events of exceeding .5 are disjoint. This is zero at two modes, one half at three and 98.4375% at eight. In the balanced simulations the corresponding fractions were 0, .49799 and .98453. These are comparisons of fields against programmed thresholds. They are not photon coincidences.

At two modes the equality of the two totals makes the two final differences negatives of each other. Exactly one arm crosses almost surely without any stopping message. At three modes the third residual component matters even when the third incident amplitude is zero. Adding that physical reference changes the device. Software relabeling does not.

## Test with a clock

Use three physical reference modes. Compare a random sign superposition on the first two with a fair lottery of those axes. The third input remains empty. Arm 1 uses $\pi u/2$, arm 2 uses $\pi u^2/2$. At $u=.5$ take $a_1=.5$ and $a_2=\sin^2(\pi/8)$. The lottery minus superposition survival gap is
$$
 (a_1-a_2)^2/4=1/32.
$$
The two theoretical survival rates are .489277 and .458027. Ordinary local measurement gives a gap of zero. For a classical wave the two recipes are distinguishable preparations and the rotation model predicts the gap. Record each launched trial, including misses at infinity. Independently calibrate the common duration, input ratios, thresholds, source leakage, delay jitter and unintended mode couplings. A misset rotation speed can create or erase this difference. Count violations of the per-rate calibration budget including dark and lost triggers.

Use 51,116 independent trials in each group, absolute rate bias at most .002 each, midpoint cut $1/64$ and no second formal test. Above the cut rejects equality, below rejects the specified rotating model, ties are undecided. The one-sided bound in either direction is $\exp[-n(1/64-.004)^2]<.001$ given the calibration. Of 20,000 [simulations](turnclock-trials.csv) at adverse bias, 19,994 of the different-profile batches and one equal-rate batch exceeded the cut. This compares two specified input and record models. A difference in a programmed classical apparatus is expected. It does not establish a violation of quantum mechanics.

**Checks.** Run `python3 -B LocalExchange/turnclock.py` in a disposable copy, seed 74017. The program rotates the complex fields, checks energy conservation and locates first crossings by bisection on intensity signs. Each profile has 65,536 draws per input, reusing the same latent draws across schedule controls. The [41-point survival scans](turnclock-cdf.csv) agree within .012 in every case. [Time refinement](turnclock-checks.csv) compares 14, 26 and 34 bisections and removes random input phases on the last pass. The first known selector is prior work. The tests concern the time law, changing schedules and the extra records.

**Decision.** Keep the common rotation as a simpler classical realization of the label and a possible timing law. It removes the state-dependent frequency encoder and the sweep. It retains equal normalization, a special reference distribution, a prescribed clock and a threshold comparison. Any explanation of a single durable record must now account for how other arms are prevented from writing one.
