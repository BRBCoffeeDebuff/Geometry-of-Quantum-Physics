# 87L · One nearby pair constrains a long record

[Index](README.md) · [Prior work and test design](nearstart-protocol.md) · [Program](nearstart.py) · [Data](nearstart-data.csv) · [Proximity](nearstart-trials.csv) · [Calibration](nearstart-risk.csv) · [Replay](README.md#replay)

**Start two copies of the apparatus almost the same way.** If they usually give the same answer and stay close, they have more chances to give identical long records than independent fair clicks would allow. A single step can reveal this tension. That step must use independent controllers in the two copies.

![For nearby starts, two fixed rotations need less separation than twelve independent fair readings require. The probability that two unrestricted records agree can differ greatly even between the rotations.](nearstart.png)

## The one-step calibration

Keep a fixed balanced setting. On an analog bench measure both powers and the relative phase of a retained pair of modes, just before each response. Represent their normalized state on the unit sphere. Two independent uniform points fall within $h=\arccos(1-2/256)=7.16664^\circ$ of each other with probability $a=1/256$.

For the calibration start with a uniform direction and choose another uniformly in its cap of radius $h$, which realizes the law of two independent stationary starts conditional on proximity. Count a failure if **either** the current labels disagree **or** after one update the distance exceeds $h$. Let $b$ be the failure probability on those pairs. Count a double failure only once.

For twelve independent fair labels on a run, the required rate is

$$
 b\ \ge\ \frac{1-2^{-12}/a}{12}=.078125 .
$$

One fixed rotation gives .0265362, regardless of the turn angle. A small failure rate can thus exclude product labels. A large failure rate alone cannot establish independence.

## Proof without a regularity assumption

Take two independent copies of any stationary process of monitored values and labels. The monitor need not reveal the entire memory. Use any fixed definition of closeness having positive probability $a$. For unrestricted starts the probability of being close at time $t$ and then failing the calibration is $ab$, by stationarity. If initially close and none of those events happens for $n$ steps, the labels agree throughout. The union bound gives

$$
 \sum_{w}\Pr(B_1\ldots B_n=w)^2
 =\Pr(\text{same word in both copies})
 \ge a\max(0,1-nb).
$$

This is the [stationary exit argument](nearstart-protocol.md) on a pair of trajectories with label disagreement included. It does not assume a Markov process or independent steps. The expression on the left for independent binary labels at gain $p$ is $(p^2+(1-p)^2)^n$. The same calculation holds with imperfect monitors if their complete stationary measurement law is used throughout. Stationarity can be weakened to a sum of separately calibrated unconditional failure rates at each step.

The conditional calibration is a design tool. It cannot change hidden correlations or use a different update. If latent apparatus conditions are unknown, programming two nearby visible values need not prepare the requisite conditional ensemble. Instead pair independently initialized runs and measure proximity and failure jointly at the start. Retain the whole denominator and estimate both $a$ and $ab$ with simultaneous uncertainty. No conditioning on a successful detection is justified.

## Check the fixed turn and break a premise

For a fixed rotation the distance is preserved. For relative separation $t$ the chance of opposite hemispheres is $t/\pi$ by the two angular wedges on the plane of the pair. Under the cap law $t$ has density $\sin t/(1-\cos h)$. Thus
$$
 b=\frac{\sin h-h\cos h}{\pi(1-\cos h)} .
$$
At twelve launches the lower limit on word agreement from this number is .002662 to six decimal places. The target under independent fair clicks is .00024414. For a quarter turn the exact probability is .25. For a turn through $\pi/\sqrt 2$ it is .0481605. The program integrates the cyclic sign cells in the plane independently of its three-dimensional trajectory simulation.

For an independent fair coin choosing whether to swap the waves, the [earlier result](keeptheresidual.md) gives independent fair labels. One-step failure was .513775 in simulation. Giving the two calibration runs the **same** coin, then testing words from independent runs, gives .026705 and an apparent contradiction. The shared calibration violates the law of the pair. A common clock, drive or data stream is an important laboratory control. With the expanding square baker, define proximity by equality of the first four binary digits on both coordinates. Its mass is again $1/256$. The fifth digit of the horizontal coordinate decides continued proximity, giving failure .5. The measured fraction was .5002.

Seed 8712, 200,000 pairs per scenario, through 16 launches. The [record checks](nearstart-data.csv) use independent unrestricted starts. The [one-step checks](nearstart-trials.csv) use the conditional start law. All specified analytic probabilities passed simultaneous 99% Hoeffding bands with radius .004935 rounded up. This radius is coarse for the rare word probabilities. The one-step rates are the informative estimates.

## Decision rule for the calibrated sphere

For the primary twelve-step hypothesis, take 7,000 independent calibration pairs. Use a validated bias budget of .005 in $b$ including preparation, measurement and missing triggers. Reject independent fair records under the stationary calibration assumptions when
$$
 \widehat b+.005+\sqrt{\ln(100)/(2\cdot7000)}<.078125 .
$$
This permits at most 384 failures. The level is .01. The fixed-rotation power bound is .99954 or higher with the bias acting in the unfavorable direction. The [independent calibration sample](nearstart-risk.csv) gave 198 failures. Other angles and horizons are theoretical checks.

For conservative operation flag any possibly separated or ambiguous pair as a failure. Port and angular uncertainty require independent checks. For example if the separation threshold has a one-sided guard band of width $w$ under a fixed rotation, the extra flagged mass is at most $(\cos(h-w)-\cos h)/(1-\cos h)$ for $0\le w\le h$. A guard of .01° uses roughly .0028 of the .005 budget by itself. If the proximity fraction is also uncertain, use its independently certified lower bound in the rejection threshold and budget that interval's failure probability. The quoted power assumes the designed cap law.

**Assessment.** Independent projective measurements on fresh inputs and a stream of fresh classical ranks give the same word probabilities. The extra observable is a calibrated classical state monitor. A thresholded photon count cannot supply it. The result provides a finite way to challenge a proposed stationary receiver, with no new law of light. A direct connection to the finite sweep still requires its continuous deposits, measured state and reset to specify one stationary process.
