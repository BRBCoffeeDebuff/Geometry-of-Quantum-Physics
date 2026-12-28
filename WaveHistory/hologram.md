# 27U · The hologram knows the tilt. Does it know who paid?

[Core research plan](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) · [Literature and fixed design](hologram-protocol.md) · [Derivation](hologram-proof.md) · [Experiment and reproduction](hologram-test.md)

A camera looking at one of two tilted plane waves sees an evenly lit surface. The brightness alone cannot tell left from right. Mix in a flat reference wave and step its phase through four quarter-turns. The bright stripes move one way for one tilt and the other way for the opposite tilt. A flat array can now tell us something about motion through space.

That is the useful idea of **optical holography** here. The reference converts relative phase into an intensity pattern on a boundary. The same four exposures give the two real wave components used throughout this project.

## Try to tell these two experiments apart

Start with the same signal in both experiments. A tap sends part of it to the camera. A separate reference supplies the rest. Units in the table are mean photon equivalents per four-frame acquisition. Assume a balanced mixer with both outputs recorded.

| Experiment | Taken from signal | Supplied by reference | Signal continuing past tap | Total to camera |
|---|---:|---:|---:|---:|
| Weak tap | 4 | 36 | 36 | 40 |
| Strong tap | 36 | 4 | 4 | 40 |

The bright and dark stripes have exactly the same probabilities in both experiments. Even a perfect list of when and where each count occurred has the same law in the two cases under our specified pulse model. The camera can read the tilt. **It cannot tell which row it is seeing.** The continuing beam can tell us immediately.

![The bright stripes move across four exposures. In the geometric disk identical contrast permits signal shares between 10% and 90%. A 60/40 mixer distinguishes them.](hologram.png)

The reason fits on one line. The total brightness depends on $4+36$, while the fringe strength depends on $\sqrt{4\times36}$. Swapping the two inputs' powers leaves both numbers unchanged. If some polarization information goes unmeasured, every share between these extremes is possible in this example.

## Write a mark and wait

Store the measured direction in a bit, wait one second, read it and reset it. Our simulated bit has a small chance of flipping by itself. The predicted error after the wait is **3.27% in either row**. The predicted reset work also agrees. Once two experiments give the same input to the recorder, repeating the same recording process cannot tell them apart.

This is an identification failure. We deliberately vary the tap and reference supply. We do not claim that the same calibrated tap removes different mean amounts. One more measurement breaks the ambiguity. Keep the same incoming beams, change the mixer from 50/50 to 60/40 and compare which port gets more counts. The two rows now favor opposite ports.

## What this adds to the geometry

The disk in the figure explains what the camera misses. Balanced interference measures two components of a three-component description of the two beams. The missing component is their power difference. A different mixer points the measurement partly along that direction. Counting the hidden component makes the inference simpler.

Classical waves with a counting rule and ordinary quantum optics give the same predictions here. A stable mark cannot by itself establish what came from the signal, much less explain a universal quantum of action. Our use of photon equivalents already presupposes a calibration of energy against frequency.

The wider question is how much of a wave history a boundary can specify. Tilts of monochromatic waves are a beginning. We still have to ask whether a boundary record of finite duration can distinguish a shortest route in time from several interfering arrivals. [Gravitational holography](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) raises a separate question about how much information can be stored or transmitted. Nothing in the camera experiment establishes that our universe is a hologram.
