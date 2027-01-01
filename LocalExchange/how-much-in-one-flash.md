# How much action is in one flash?

[Research plan](../RESEARCH_PLAN.md) · [Follow one pulse](../ONE_PULSE.md) · [Programs and replay](README.md#replay)

**The strongest result works with four energy readings.** A second division can expose an amount that one division could hide. This tells us where a proposed unit of action enters the theory.

## The puzzle of one and a half

Arrange four meters in two pairs. At each fork, add all the readings on the left and all those on the right. Take the difference and square it. Compare many trials having the same total at that fork.

Suppose the average squared difference equals the total. In the chosen units, a whole amount of one could go left or right. An amount of half could never obey this rule. Even if it all goes to one side, the squared difference is only a quarter.

Try to fit one and a half into the two pairs of meters. Either both pairs receive something, leaving one below a unit, or a single pair takes the entire pulse. The latter gives a squared difference of 2.25 every time. We needed 1.5. One fork could solve this by sometimes splitting the pulse. At two levels the next fork exposes the problem.

[The calculation for any finite tree](splitdepth.md) allows surprisingly irregular totals. Six levels force all amounts below 13 to be whole. At 13.5 the conditions can be met. At 13.9 they cannot. At 14.1 they can again.

![Dots and bars show possible received amounts. A small tolerance widens the dots into bands.](splitdepth.png)

**How much physics did we put in?** At one frequency, divide energy by angular frequency to express it as action. In these physical units our rule says the average squared difference is a constant times the total action. The constant already has the units of action. We would need to explain the fluctuations and predict their slope for different materials and frequencies to derive a universal unit.

The shortest conventional calculation is to give each of $n$ equal pieces an independent random sign. Squaring their sum and averaging leaves $n$ because all the cross terms average to zero. The same law holds in ordinary single-input quantum optics. Running the calculation backwards can force a whole total while leaving many possible ways of dividing it.

## What if the meters just flash?

A [previous experiment](where-the-phase-goes.md#can-one-launch-do-the-job) compares light traveling along two paths with light traveling by a separate reference path. A dark difference output checks that the waves match. Several lamps lighting at once warn that more than one excitation may be present.

Even if we record all 24 pattern probabilities in those three settings, the energy in a solitary flash can escape us. In [two explicit sources](equalclick.md), one particular lamp flashes alone in 20.4256% of direct trials. Its mean absorption on those trials changes from 1.03 photons to 4.95 with **all pattern probabilities identical**. A rare bright pulse can carry enormous energy while producing the same single mark. In contrast, ideal zero error in the original certification excludes those bright pulses in the stated photon model.

There is a practical fix for the average. [Split that port equally among four guarded lamps](splitreceipt.md). Two photons have three chances in four of hitting different lamps. Larger groups are even easier to notice. If one lamp lights in 56.96% of all launches and several light in 0.96%, then the mean absorption when a single lamp lights is at most

$$
1+\frac{0.0096}{3\times0.5696}=1.00562\quad\text{(rounded)}.
$$

The geometric condition is a minimum angle between the waves that can reach the meter and the waves that can feed just one lamp. If an extra input can steer all the light into one lamp, the guarantee disappears. This estimate uses a photon model and population rates. A particular solitary flash could still involve many photons.

## Can we estimate the unit without assuming a count?

[Three analog meters](threeenergies.md) offer a different picture. Draw their readings as arrows 120 degrees apart and add the arrows. Equal readings give zero. The length measures imbalance. An extra statistic measures how strongly the sum points toward the three corners. It separates two ways of sharing the same total that have the same average squared length.

![The same spread in a triangle can come from unequal or equal pieces.](threeenergies.png)

These averages can identify a common step if the readings can be subdivided into ever finer interchangeable cells. That assumption is strong. A fractional example reproduces the three averages exactly and fails on further subdivision. The finite tree above replaces the subdivision assumption with a rule about local noise. It cannot determine all the routing probabilities.

## Where this leaves the geometry

| Question | What the geometry contributes | What the experiment still assumes |
|---|---|---|
| Which wave arrived? | A dark output measures a squared distance from a reference. | Path preparation, phase reference and calibrated optical evolution. |
| How much action reached a lamp? | A minimum angle limits hidden average absorption. | Count response, admitted modes and fixed energy per photon. |
| Can a whole total be inferred from continuous readings? | A triangle or a tree turns visible imbalances into tests of equal amounts. | Interchangeability at all scales or a calibrated fluctuation law at each division. |
| Did we explain a particular outcome? | The allowed totals get narrower. | The microscopic process that picks and preserves one record is still missing. |

The [time-history work](what-sliding-loses.md) keeps different launch times and their relative phases available for interference. [Boundary descriptions](what-one-delay-fixes.md) can express continuous action through data on a loop. Neither supplies the fluctuations in the tree. We have no evidence here for an extra physical time direction, gravitational holography or a departure from quantum mechanics. For prediction with known photons the conventional calculation remains shorter.

The next practical question is how much of the local noise test survives imperfect analog readings. Checking it separately at every possible real total is a demanding experiment.
