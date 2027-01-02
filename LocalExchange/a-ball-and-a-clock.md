# A ball, a clock and the wave equation

[Plan](../RESEARCH_PLAN.md) · [Research record and replay](README.md) · [Previous guide](beyond-pairs-of-waves.md)

**Can a recording at one point tell you something about a whole ball of light?** Suppose the light travels freely. Choose the ball's radius R and put a probe at its center. Record one signed field component for the time light takes to cross the diameter. Take a weighted average of that recording. With the right weights you can read out exactly one spatial average of the field at the midpoint of the recording.

You have to wait until the end. You learn one number about the ball. You cannot reconstruct a photograph from that number.

## Draw the weights

1. Choose a weight for each point in the ball based on its distance from the center.
2. Cut the ball into parallel slabs. Add up each slab's weight. Put the middle slab at the middle time and move from one side to the other at the speed of light.
3. Use these totals to weight the recording. Compare with the weighted photograph. Normalize each set of weights to sum to one.

Why should it work? A traveling plane wave changes phase with distance along its direction of travel. It changes phase at the same rate when time is converted to distance by its speed. A ball looks the same from every direction. Its slices along the wave's motion therefore supply the right timing whatever the direction. Adding waves preserves the equality. The [local proof](pointwindow.md) uses the usual spherical solution formula.

![Chord-derived weights and the space and time comparison](pointwindow.png)

## What should the weight do?

| Goal | Spatial weight before normalization | What can fail |
|---|---|---|
| Minimize free electromagnetic vacuum noise for a unit response to a constant magnetic field | Draw a chord at each radius r. Weight by its length, proportional to $\sqrt{1-r^2/R^2}$. | Two frequencies can give zero response. A match can miss a violation. |
| Test the wave equation without those coincidences | Use the cube of the distance left to the edge, $(1-r/R)^3$. | At high frequencies the sensitivity falls very rapidly. |

[71J](ballprofile.md) proves the noise minimum even when the direction of the spatial test is allowed to vary. [71K](pointwindow.md) includes linear probes operating throughout the spacetime region swept out by a ball contracting at light speed in either time direction. These statements assume the conventional free Maxwell vacuum correlations and a specified linear coupling. The comparison taper in 71J and 71K cubes **one minus squared radius** in unit coordinates. It differs from the second row here.

[71L](onewindow.md) removes false matches by averaging differences of two points. A growing wave exposed a loophole in the first attempt. [71M](cubicball.md) simplifies the construction to one ball. The square fails where the cube succeeds. For a tempered field, agreement at **every** spacetime center for this one ball size is equivalent to the scalar wave equation. This is the key distinction between an exact mathematical statement and a finite laboratory test.

![Cube in space, slice weights in time and the loss of sensitivity](cubicball.png)

### A comparison within reach of a programmable wave experiment

Set the spatial wave number times radius to 3. With the expected speed the angular frequency times half-duration also equals 3. At the crest of a unit cosine the difference between the two normalized readings is zero. Change the temporal product to $\sqrt{10}$ while holding the spatial one fixed. The difference is now **−0.02590**. [A simulated design](cubicball-trials.csv) uses 1,600 independent launches, noise .04 RMS and total bias at most .001. With the specified Gaussian errors a threshold of −.005 gives each error probability below .000336. A clock error can imitate the sought effect. Verify it independently.

This is a classical calibration experiment. Standard free quantum fields pass the same linear comparison. Describing a quantum measurement still requires specifying its coupling and back action. A camera recording intensity alone does not read signed amplitude.

## How did the detector question lead here?

[The preceding work](beyond-pairs-of-waves.md) allows an uncertain common multiplier of a quantum field. Every polynomial average can agree between two models even while bounded detector readings differ. We asked what a local meter could reveal.

* [71D](twodomains.md) breaks an assumption about applying an unbounded scale operator after the meter. General detector blindness under weaker assumptions remains open. [71E](onepacket.md) proves that if bounded apparatus operations can approximate even one specified field excitation, the ambiguous class is excluded under the stated locality assumptions.
* [71F](threebins.md) uses only two local meters with three labels each. For the ambiguous class, at very large separation the joint frequency table can contain at most two independent patterns. An independent third pattern excludes that class. This assumes the specified field space, locality for products and an ensemble that actually samples the preparation.
* [71G](meterdistance.md), [71H](betweenballs.md) and [71I](realangle.md) bound how far apart the meters need to be. In the free field the largest normalized correlation of real localized packets in distant equal balls is asymptotically $(3/8)(R/d)^4$ at distance d. The quiet chord profile realizes this leading coefficient. At separation 2.8 radii the rigorous finite bound, plus .003 instrument error, meets the .01 table error budget for the proposed test. No apparatus reaching that precision has been demonstrated.

## Does this explain quantum physics end to end?

**No.** The geometry turns a spatial average into a clock reading and gives an error bound for a specific comparison. It is simpler to draw than the Fourier calculation, while the familiar differential equation is shorter to state. Both need a speed and a calibrated field component. The quantum noise calculation additionally uses the quantum two-point function and the local measurement results use quantum operators.

The [time-history minimum and the expanding boundary](light-on-an-expanding-sphere.md) are related ways to describe propagation under particular assumptions. Slice integration is a projection. It implies neither a physical extra time direction nor a holographic reconstruction of the interior. It gives no reason for a detector to take one fixed unit of action or leave a single irreversible mark.

The next question concerns a common action scale. [Energy exchange alone](../Fields/energy.md) can hide a random common multiplier. The next screen must check what **locally exchanging field amplitudes with independently calibrated energy and phase** adds. Keep relative agreement, an absolute unit and an individual record separate.
