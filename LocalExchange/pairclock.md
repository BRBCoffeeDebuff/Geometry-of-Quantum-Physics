# 75F · Two launches remove the need to know which clock leads

[Index](README.md) · [Prior work and test design](pairclock-protocol.md) · [Program](pairclock.py) · [Data](pairclock-data.csv) · [Stopping error](pairclock-delay.csv) · [Spread](pairclock-spread.csv) · [Trials](pairclock-trials.csv) · [Replay](README.md#replay)

Make two independent launches. Stop at the same randomly chosen angle of Alice's dial. Use the same analyzer setting on both launches, chosen by a fair coin. On each launch multiply Alice's and Bob's two signs. Now compare the **two products**.

If the relative timing repeats exactly, the products will still disagree a quarter of the time. This familiar quantum randomness has a useful property. Its average is exactly 25% whatever the fixed delay, **even if the lead changes hands**. In the [occasional long wait](turnjitter.md) experiment the rate instead becomes 33% if the wait is chosen independently for each launch.

![The independent delay is visible while a delay shared within each pair is missed](pairclock.png)

Giving both launches the same random delay defeats the comparison. Randomizing the pairing over independently prepared pulses matters as much as the optical settings.

## Ordinary measurement first

Prepare independent copies of $\Phi$ as in [75A](followturn.md). Rotate about the same real axes as before and stop at uniform Alice angle $x\in(0,\pi)$. Let $b_i(x)$ be Bob's angle there in launch $i$ and $d_i=x-b_i(x)$. At stalls any consistent inverse convention gives the same integral, since angles carrying nontrivial time intervals form a null set for the uniform draw. Draw the analyzer choice independently of timing. Set it to $ZZ$ or $XZ$ equiprobably, the same choice on each launch of a pair. The two possible product means are $\cos d_i$ and $\sin d_i$.

Independent outcomes conditional on the schedules give the disagreement probability $D$ by averaging the product of these means,

$$
D=\frac12-\frac14\,\mathbb E\cos(d_1-d_2)
=\frac14+\frac12\,\mathbb E\sin^2\!\left(\frac{b_1(x)-b_2(x)}{2}\right).
$$

Thus $D-1/4$ is exactly the probability of the antisymmetric outcome in a swap test on the **two whole pairs**, since their overlap squared is $\cos^2((d_1-d_2)/2)$. This is an equality of probabilities after the baseline subtraction. The individual records and statistical noise are different. The measured product method uses no joint quantum storage. Both laboratories must compare their logs. The dot product of two unit planar vectors is the entire geometry used. Classical sampling given the same product means gives the same statistic.

## What a small excess guarantees

For identically and independently drawn schedules define

$$
 V=\inf_g\ \frac1\pi\int_0^\pi\mathbb E[(b(x)-g(x))^2]\,dx ,
$$

where $g$ is any repeatable monotone clock from zero to $\pi$, allowing jumps in angle as a function of Alice angle when Alice rests. Exponents of radians here denote squared angular units. The pointwise mean clock is monotone with the required endpoints (assign values at the two endpoints separately), and minimizes mean squared error by completing the square. A monotone graph can be traversed by completing its jumps vertically and parametrizing by total advance of the two dials, giving finite speeds and possible rests. Hence $V=\mathbb E[(b_1-b_2)^2]/2$. On the interval of length $\pi$, the elementary chord bounds give

$$
 \frac{V}{\pi^2}\ \le\ D-\frac14\ \le\ \frac{V}{4}.
$$

The constants are sharp. Choose between two clocks that sit at fixed Bob angles during Alice's turn, with Bob's missing motion before or afterward. Separating the two angles by $\pi$ reaches the lower ratio, while vanishing separation approaches the upper one. In particular the ideal baseline is equivalent to deterministic relative timing almost everywhere. It cannot recover a common change of wall-clock speed, or the evolution during stops of zero angular measure.

For independent choices of the 80/20 mixture, the two programs differ with probability .32. Conditional on that event their gap is uniform on $[0,\pi]$, so $D=.25+.32/4=.33$. The corresponding $V=.16\pi^2/3$ radian squared. If a common controller chooses the same program within each pair the marginal $V$ is unchanged and $D=.25$. Independence was required precisely to replace paired spread by variance about one fixed clock.

## Accounting for imperfect stopping

Under the fixed-clock null let the actual stop angles be within $\epsilon$ of a uniform nominal $x$ for each launch. Allow adversarial deviations independent of the analyzer choice. Extend $b$ by its boundary values. The two Alice angles differ by at most $2\epsilon$, and the two Bob angles differ by at most $W(x)=b(x+\epsilon)-b(x-\epsilon)$. The differences have the same weak sign by monotonicity. Hence the squared difference of **lags** is at most $4\epsilon^2+W(x)^2$. Monotonicity gives $0\le W\le\pi$ and $\mathbb E W\le2\epsilon$ by integrating each increment of $b$ over a window of width $2\epsilon$. It follows that

$$
 D-\frac14\le \frac{\epsilon^2}{2}+\frac{\pi\epsilon}{4}.
$$

A fixed clock jumping from zero to $\pi$ halfway along Alice's arc, with opposite stop errors of .005 radians, gives an excess .001604. For a smooth quadratic clock it is only .00000415. A quadratic allowance for all schedules would miss sharp changes. At an exact stall the argument uses the full vertical interval between the limiting clock values.

## Controls, uncertainty and replication

Use 8,192 independent pairs (16,384 launches), each with a fresh random setting and angle. Store both individual joint outcomes, the requested and realized times, missing flags and any pairing labels. Count incomplete pairs as zero disagreements. Require independent calibration of preparation, rotation plane, analyzer balance and isolation, timing and loss. Allow $\epsilon=.005$ radians and .01 additional absolute shift in disagreement probability. The sole registered rejection is

$$
 \widehat D>.25+\epsilon^2/2+\pi\epsilon/4+.01+\sqrt{\log(1000)/(2\cdot8192)}
 \simeq .28447.
$$

This has one-sided sampling error at most .001 under the stipulated repeatable model. For 20,000 synthetic experiments per case the two fixed cases never rejected, the independent waits always rejected including an adverse .01 readout shift at matched angles, and the shared waits never rejected. These simulation counts do not certify the calibration.

Run the linked program with seed 75006. A 16-component swap projector, explicit two-body projectors and adaptive integration independently check the probabilities. In 150,000 simulated pairs per case all discrepancies were below .0025. A held-out monotone interpolation, the lead reversal and the abrupt step satisfy the baseline. Using unrelated angles with a fixed stationary Bob gives $1/2-1/\pi^2$ disagreement. Using unrelated analyzer choices during synchrony gives $3/8$. Both produce false alarms. Grid points in the angular sensitivity curves are deterministic.

**Decision.** Pairing removes the assumption of a fixed leader. It needs independently repeated preparations and matched angles. A change in purity, an out-of-plane phase or other uncalibrated dynamics can also move this statistic. The next physical issue is to separate imperfect incident light from fluctuating timing without a privileged trajectory or a perfect phase reference.
