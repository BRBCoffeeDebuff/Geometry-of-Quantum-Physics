# 26Y · How a small turn hides in the average

[Research record](README.md) · [Prior work and frozen test](event-protocol.md) · [Proof](event-proof.md)

Suppose you check a compass by pointing it north and measuring how much of its arrow points north. A small turn barely changes that length. Now look at how far the tip moves **sideways**. The sideways error shows up immediately.

A two-path wave has a similar picture on its sphere of states. Checking the wrong port of a nearly aligned analyzer can be quite insensitive. Recombine with the right phase and a small error becomes much easier to see. The angle here describes a change of the wave state. It need not equal the setting on a physical polarizer.

**Example.** A receiver rotates the state through 4.585° around the $+y$ axis. Its average failure in [81 matched checks](sphere.md) is only 0.1067%. On an input along $+z$ an analyzer along $+x$ now reports positive about 54% of the time, up from 50%. Turn the analyzer a little further to get a change of exactly four percentage points.

![Small errors bounded by the rotation curve, large failures beyond it and simultaneous confidence limits](event.png)

## Can a more complicated device hide a bigger change?

In a precise low-error range, **no**. Allow a fixed quantum receiver to turn a single qubit into any finite odd number of spins. Measure the majority sign along a common direction. Supply both ends of each calibration axis with the prescribed weights. Let $e$ be the true matched error rate and $\Delta$ the largest absolute change of any single such sign probability for any input qubit and analyzer, compared with perfect transmission.

$$
 \Delta\le\sqrt{3e/2}\qquad
 \text{when}\qquad 0\le e\le0.00252583 .
$$

A single rigid turn attains the bound at each such $e$. This is a sufficient range. We have yet to locate the largest one. A device that always returns the same fixed pure spin has $e=1/2$ and can be completely wrong on the opposite input. The formula would allow only 86.6% there.

The ordinary calculation for a rotation of angle $\theta$ gives a largest change $|\sin(\theta/2)|$. The average squared perpendicular component of a unit vector is $2/3$, so $e=2\sin^2(\theta/2)/3$. This unitary relation is [established](event-protocol.md#screen-before-analysis). The longer [argument](event-proof.md) explains why even a nonunitary receiver with arbitrarily many outputs cannot beat it at low matched error. To spend some of its error on extra outputs it has to give up part of the turn. At small angles that trade loses more than it gains.

## What would an instrument resolve?

Use calibrated preparations and collective rotations, once for matching and separately for $+z$ measured along $+x$. Two simulated channels each received 30,000 launches for each arm of the comparison. The four confidence statements share a 1% error budget and each allows 0.0002 absolute bias.

| Device | Matched failures | Upper limit on any change | Separate positive frequency | Interval on that frequency |
|---|---:|---:|---:|---:|
| Ideal | 0 | 2.45 points | 49.53% | 48.63–50.42% |
| Rotated | 35 | 5.53 points | 54.00% | 53.11–54.90% |

A change as large as five points is excluded only for the ideal device. The second run detects a shift on the separate analyzer but cannot certify the five-point target for every direction. That is an informative failure of precision. The rotated device has only a 16.5% chance to clear the target at this sample size without bias. [Counts](event-counts.csv) · [Prospective power](event-power.csv).

The same two real input coordinates, two analyzer angles and fixed 81-axis calibration as in 26X now control any one future probability with no fit. The rigid example needs one known axis and one angle. The quantum channel, trusted source, sign readout and probability law remain inputs. Classical rotation gives the same compass geometry once a rule converts a projection to a probability. Nothing here supplies the rule for a single event, traces the flight of light or sets its action. There is no empirical difference from the conventional account.
