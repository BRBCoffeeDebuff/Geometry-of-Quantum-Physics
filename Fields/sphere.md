# Can a large receiver fake a small spin?

[Research record](README.md) · [Before calculating](sphere-protocol.md) · [Proof and independent checks](sphere-proof.md)

Imagine a compass factory that tests every instrument by pointing it nearly north. Even a pointer glued in place might pass. In [the last test](majority.md), a collective receiver with 85 outputs could throw away the input and still make fewer than one error per million on four particular directions.

**Test both ends of the compass needle.** A device that ignores the input now fails half the checks. A more cunning device could still work well on the chosen directions and badly between them. We can rule out much of that freedom with 81 weighted axes. There is no need to open the receiver and count the spins.

![Axes on a sphere, smallest error by spin, and the device with a fixed output](sphere.png)

## What goes into the instrument

Supply a trusted spin half pointing along a randomly chosen axis, with a fair coin deciding which end. The receiver converts this qubit into an odd number of spins. Rotate them all together and read the majority sign along the same axis. Count the fraction $e$ of wrong answers in the long run. Draw axes from [this weighted table](sphere-axes.csv), using the [analytic weights](sphere-proof.md#the-81-axes) for the exact result.

A second way to do it uses a trusted singlet. Keep one half as a reference and send the other through the receiver. A matching pair of signs now counts as a failure because a singlet gives opposite signs. This version lets us choose the axis after the channel acts. Record both signs, the settings, timing and every failed or missing readout. A device which gets the intended axis through a side channel is outside this test.

## What the error tells us

Think of the receiver's many spins as a collection of possible total spins. Some can cancel in pairs, leaving just one effective spin half. The ideal part is where this remaining spin and the reference form a singlet. Write $w$ for the probability of being outside that part in a hypothetical joint projection on the two systems. The instrument never has to make that projection.

**The 81 axes guarantee $w\le 6e$.** Testing every direction on the sphere cannot improve the 6 in general. A familiar approximate quantum copier with three outputs makes exactly one error in six and lies entirely outside the ideal part. For a real example of the arithmetic, 0.2% true error would bound the outside weight by 1.2%. Coherent errors are allowed, so this weight need not label a subset of actual launches.

The proof uses a trick. For small spins our directions integrate the failure rate exactly. For all larger spins we put a smooth curve underneath a sharp majority vote. The curve has only a few powers, so the same directions still integrate it exactly. Even this underestimate is large enough. A tempting 25-axis version misses the target by just 0.0000863 in one physical channel.

## What a run can settle

Two simulated instruments used 20,000 launches each with seed 262400. The first was ideal. The second switched to the copier with probability 0.1. We set the family of two tests and the bias allowance before sampling.

| Channel | Predicted failure | Equal signs | Observed | Simultaneous upper bound on $w$ |
|---|---:|---:|---:|---:|
| Ideal | 0 | 0 | 0 | 7.51% |
| 10% copier | 1.667% | 318 | 1.590% | 17.05% |

For independent launches reject $w\ge0.1$ only when $6(\hat e+b)<0.1$, with $b=\sqrt{\log(200)/(2N)}+0.001$. The one-sided Hoeffding bounds give at least 99% joint coverage if independent calibration limits all net adverse bias to 0.001 per instrument. Only the ideal run clears the threshold. At 49,262 trials each, $2b<0.1/6$, enough margin even allowing another $b$ of upward fluctuation from zero. This last margin is a design calculation. The upper limits use only one tail per instrument. Use the [drift correction](sphere-proof.md#calibration) for separate angular uncertainty.

[Sign counts by axis](sphere-by-axis.csv) · [Totals](sphere-counts.csv) · [Separate crossed settings](sphere-local.csv). For two independently chosen Cartesian settings per station the largest change of a local frequency on varying the other station was 0.00815. The exact model predicts zero change. These diagnostic counts have no timestamp, loss or recovery model. Real local checks must retain arrival times and missed events. Independent random answers also fail half the time. Postselection can defeat the calibration.

## What this costs

A single input qubit has two pure-state angles. The receiver can have arbitrarily many internal coordinates. We need 81 common axis settings with known weights, control of both poles or a trusted singlet, a stable quantum channel independent of the settings, collective rotations and a calibrated binary record. The one matched error rate constrains a joint weight. It does not determine all probabilities or the underlying spin count. Even a small coherent rotation can move an individual probability by much more than $e$.

Ordinary quantum mechanics gives the calculation directly by averaging spin projectors. An ordinary device given the preparation label could simply copy that label. Geometry helps choose the measurements and compress the calibration. The state space, composition, probabilities and sign readout all came in as assumptions. There is no new evidence for a route through time, a universal quantum of action or a physical collapse. These are mathematical results and simulations.
