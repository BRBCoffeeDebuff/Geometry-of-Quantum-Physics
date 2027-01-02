# Does the meter remember the path?

[Research plan](../RESEARCH_PLAN.md) · [From a source to a detector](../ONE_PULSE.md) · [The dimming test](dimming-the-light.md) · [Research record](README.md#research-record)

The last experiment compared two separate flashes, their total, and half the total. Half the total is at least as bright as the dimmer flash. A meter that responds only to brightness therefore obeys a useful inequality.

**Now put the two flashes in different time slots.** A fast circuit may ask whether either slot exceeds .85. Give each slot one unit. Either one alone fires the circuit, and so do both together. Half of both gives .5 in each slot and no flash at all. An ordinary classical device has beaten our proposed limit. We assumed it could only see one number.

![The threshold on peak height produces a false positive. A uniform rotation works while some finite rotation lists fail.](turnbefore.png)

## Can we deliberately make the path harder to see?

A passive mixer turns a wave into a different combination of the same modes, conserving their total intensity. If we choose the turn uniformly after preparing the signal, a short flash and another waveform of the same brightness acquire the same distribution of shapes. This argument requires mixing **all** the modes that matter. A polarization rotation alone will never mix two arrival times.

The [uniform-rotation proof](turnbefore.md) permits any meter that responds more often or equally often as we brighten a fixed waveform. It also gives a failure case. A finite menu leaves only finitely many directions for the individual pulses. A specially tuned meter can recognize them. Checking averages and variances of the rotations would miss this.

## What a finite design costs

For a meter that sees two intensities separately and responds monotonically to each, the [first finite design](finiteaxes.md) uses 131,072 possible combined settings and 256 choices for an individual pulse. The [smaller design](sortrays.md) has 2,048 equally likely entries in either list. It keeps the same tolerance on calibration errors. An index selects one entry per pulse.

![A finite list of 2,048 directions and an enclosure of every sorted output fraction.](sortrays.png)

The trick is to imagine arranging all the possible brightness fractions in order. The same control does not have to be the dimmest for every wave. We only need a range that always contains the dimmest value, then another for the second dimmest, and so on. The lab never has to know which wave was sent. A [separate integer check](checks/sortrays_check.py) verifies the [actual control list](sortrays-data.csv) using a second covering of the entire sphere. The million-plus cells in this proof are numerical bounds, not experimental launches.

## What would a measurement decide?

Use one photon per input mode in the reference quantum model. Randomly route one arm, the other, both, or a dimmed version of both to the mixer. Count a success for a click on an individual input or silence on a combined one. Include every attempt. The conditional classical limit with the specified error allowance is 50.4%. The calibrated quantum example predicts about 52.9%. The proposed [30,000-gate comparison](sortrays.md#independent-verification-and-physical-cost) requires control of the preparation, losses, recovery, modes and setting leakage. No experiment has been carried out.

If the device is already known to measure one scalar, use the [simpler comparison](halfsum.md). If its response to two intensities is the only thing we can bound, the extra optical settings earn their place. Under ordinary quantum optics both calculations are standard number propagation. The geometry has made an assumption testable, with substantial calibration overhead. It still does not explain why a single absorber takes up a particular amount of action.

The earlier [wheel model](../WaveHistory/wheel.md) and [cluster obstruction](../WaveHistory/clusters.md) assume a specific relationship between a recorded time and a physical transfer. Look next at how long a payment may take.
