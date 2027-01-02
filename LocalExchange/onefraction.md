# 85Y · One fixed meter can challenge the sweep

[Index](README.md) · [Prior work and test design](onefraction-protocol.md) · [Program](onefraction.py) · [Data](onefraction-data.csv) · [Binomial checks](onefraction-trials.csv) · [Replay](README.md#replay)

**Watch one fixed analog meter.** In the three-port 60/30/10 model at duration eight, suppose the fraction in port one is always exactly zero or exactly one. Once you have seen **28 of each**, reject the specified continuous model at the 1% level. This rule counts every launch and allows repeated looks at the data. The short count rule applies only to exact readings with no intermediate values. For real data use the products below.

A thresholded counter would give a misleading answer to this experiment. It can manufacture zeros and ones from continuous fractions. The meter must measure the normalized action change itself.

![The factors for individual readings and the cumulative comparison on independent runs of the model and a matched exclusive control.](onefraction.png)

## What this simplifies

[85X](twogroups.md) needs two randomly formed groups to recover an array-wide score with a separate center reading. [77I](singlemeter.md) changes a connection to isolate genuine splitting. To challenge this particular continuous model one fixed connection suffices. Choose a single port or fixed sum of ports and measure its calibrated fraction $Q\in[0,1]$. It is the expectation of a fixed projector in each evolved wave. [85W](manymeters.md) and the [85X chord](twogroups.md) give the necessary condition
$$
 \mathbb E[Q(1-Q)]\ \ge\ c\min(\mathbb E Q,1-\mathbb E Q).
$$

For the specified case the ray sensitivity is below 6.05. In dimension four the comparison radius is $1/\sqrt2$ and $\mathrm{Beta}(1/2,2)=4/3$. Thus $c=.042$ is conservative since
$$
 \frac{3\sqrt2}{16(6.05)}
 \left(1-\frac{1}{4(6.05)^2}\right)^3>.042
$$
by the cosine lower bound on the balanced ramp. The code also checks the last inequality with rational arithmetic. Any use with a different apparatus requires its own calibrated bound. Fixed links need not be equal for this condition.

## Two running products

Start both at one. On observing $q$, multiply the first by $F(q)$ and the second by $F(1-q)$, where
$$
 F(q)=\left(1-\frac{2q}{1-c}\right)^2
     =1+\frac{4}{(1-c)^2}\big[cq-q(1-q)\big].
$$
Stop to reject when **both products reach or exceed 100 at the same time**. There is no fitted mean. One of $\mathbb E F(Q)$ and $\mathbb E F(1-Q)$ is at most one by the moment inequality. Under fresh independent launches of the same preparation the corresponding nonnegative product is a supermartingale starting at one. The probability that it ever reaches 100 is at most .01 by [Ville's inequality](onefraction-protocol.md), or by stopping at its first crossing through any finite horizon and taking the increasing limit. Rejecting requires that product to cross. There is no factor of two because only one fixed side needs to be valid. The minimum itself need not be a supermartingale.

Each exact zero leaves the first product unchanged and multiplies the second by $r=(1.042/.958)^2$. Each one reverses those roles. The exact check $r^{27}<100\le r^{28}$ gives the opening rule. If a reading is fractional it must be included, even if it destroys both products.

For an interval $|Q-q|\le e$ use the smaller factor
$$
 F_{\rm low}(q,e)=\left(\frac{[|1-c-2q|-2e]_+}{1-c}\right)^2
$$
for the first product and use $1-q$ for the second. Each product is bounded above by its ideal counterpart on every prefix. An unknown reading in $[0,1]$ gives zero to both and makes this particular test powerless thereafter. Do not discard it or restart after it. A randomized calibration guarantee must hold simultaneously over the run and its failure probability adds to the statistical error. The 1% statement assumes deterministic bounds. Account for any search over meters or durations separately.

## What the tests found

The [program](onefraction.py) uses the [85W propagator](manymeters.py) on a fixed 1,024-cell Sobol grid. The reference mean of the first port is .34928024. A competing device that assigns the whole amount to this port with that probability and zero otherwise gives the same mean. On exact readings, rejection by $n$ launches has probability
$$
 \Pr(28\le\mathrm{Binomial}(n,.34928024\ldots)\le n-28).
$$
At $n=128$ this is **.999530**, from a direct sum and an independent CDF calculation. At 64 it is much smaller. This is power against a specific alternative, not confidence in the physical mechanism.

In 8,192 simulated experiments with 128 launches each, seed 85025, the fraction rejecting by the end was .99951 for the ideal exclusive control, .99585 with radius .001, .66553 with radius .005, and zero with radius .02 around the same endpoint readings. Those tolerance sweeps vary the assumed calibration intervals, without adding noise. The simulated continuous model never rejected in these runs. Neither did an all-zero first port. That constant response is allowed by this one test even if the full nominal pulse would rule it out. The [data](onefraction-data.csv) record 129 as a sentinel for no crossing by launch 128.

**A failed independence check.** Choose once per experiment between two patterns. With probability .8 alternate zeros and ones, randomizing which comes first. Otherwise report .5 throughout. Each time separately has mean .5 and mean product .05, comfortably above the required .021. Yet about 80% of the experiments reject. The dependence destroys the conditional product bound. Drift, memory and hidden changes of gain therefore need independent checks.

## What a laboratory could conclude

Fix the first port, the reference sweep, the uniform preparation and the time scale before taking data. Calibrate each input action, meter linearity, offset, dynamic range and sensitivity. A program-controlled wave analogue can do this before testing actual reservoirs. For example, absolute radius .001 requires reliable resolution of one part in a thousand of the input. Record the complement and center separately when diagnosing a failure. The primary test uses only one fraction.

A rejection targets the specified bounded continuous response and its calibration assumptions. Passing this test cannot show which other detector received action. Classical waves and unitary amplitudes give the same predictions for the fractions. The test establishes no origin for a fixed action amount or a discrete readout.
