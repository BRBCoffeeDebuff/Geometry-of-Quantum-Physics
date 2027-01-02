# Two tests of one meter

[One pulse](../ONE_PULSE.md) · [Previous guide](independent-noise.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A meter sees a wave split in two. The more of the wave reaches its plus input, the more likely it is to answer plus. Could one such rule recover every familiar polarization probability while the source quietly changes direction between pulses?

**Sometimes.** The [earlier constructions](independent-noise.md) do this exactly. Here are two ways to find out when that story fails.

## Turn the analyzer

Imagine each pulse has a definite polarization, like an arrow of unit length. The arrows tilt from pulse to pulse. Their average projection on the intended axis is .8. Point an analyzer in many directions, chosen independently, and save the direction and the yes or no answer on every launch.

If the plus rate follows the usual curve exactly, the model is impossible. [The reason](thirdgap.md) takes only two averages. Once the overall slope is correct, a particular bend in the angular response has to show up. The forbidden alignment interval runs from about .775 to .833, excluding both endpoints. This result works even for abrupt steps in the response.

![The excluded region in alignment and slope and a receiver that almost hides its error](thirdgap.png)

A small [fifth-degree correction](fifthcheck.md) makes better use of the same data. At .8, one conservative design takes about 5 million launches. These include the independent source check. A weakly polarized individual pulse can evade the argument, so it matters how the average was made.

## Send a second pulse

What if the laboratory can set the exact split arriving at the meter? At the aligned setting above, the average plus input is 90%. If the meter answers plus every time, make a second pulse for each first one with at least as much on the plus side. **The answer must remain certain.**

If an independent calibration instead says that the meter gives only 90% plus on these second pulses, something in that description has failed. [The paired experiment](replaybeam.md) needs 512 pairs in the example, plus calibration. It requires access to the meter and control over the entire distribution of the splits. Two beams can have the very same average and give answers fifty percentage points apart.

## Which test would I choose?

For a programmable classical device where I can reach the meter, I would start by checking the second pulse. For a sealed meter with independent source polarimetry I would use the angular test. Neither lets me see the input of an individual photon without disturbing it.

Conventional polarization optics needs only the squared overlap of two directions for the ideal probability. Giving the wave an additional fluctuating direction and choosing a specially matched meter has yet to simplify that calculation. The new restriction is a way to audit those extra assumptions. We still lack a mechanism for an individual record, an explanation of its action scale and evidence for an extra physical time direction.
