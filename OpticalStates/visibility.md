# 48V · A fading fringe can mean two different things

[Plan and references](visibility-protocol.md) · [Proof](visibility-proof.md) · [Reproduction](visibility-check.md) · [The hidden sources](fullclock.md)

One wave waits for a tick and then meets the next. To make their interference half as visible, we can randomly turn the delayed wave by plus or minus sixty degrees. Or we can give the two paths different markings, like two arrows sixty degrees apart, in an extra channel the detector ignores.

A one-photon fringe sees the same reduction in both experiments. A counter seeing several photons can tell the difference. **The random phase belongs to the whole launch. The marker travels with each photon.** Two alternatives that exchange which photon went which way acquire the same total phase. The marker can still tell their paths apart.

![The single registration rates split for path marking and coincide for random phase. Recording time parity saves visibility settings.](visibility.png)

For the two hidden sources at 90% efficiency the phase test gives 37.20% single registrations for both. The path marking gives **38.09% versus 38.50%**. The same total rates can be achieved by deliberately unbalancing an input splitter. None of these tests reads out the hidden polarization.

## A rule for the number of settings

Suppose there can be at most eight photons. Keep one exit and allow unknown correlations in the pulse. We want to learn the whole distribution of how many were sent. At each choice of marking, average over phases as specified in the [proof](visibility-proof.md).

* Keeping just the total at that exit needs **five** different nonzero path overlaps.
* Recording the total separately in even and odd time slots needs **three**. Finer timestamps cannot reduce this worst-case minimum.
* If we can completely distinguish the two paths with a marker, one setting suffices. Simply closing one arm with the appropriate loss calibration can be easier still.

These figures count overlap values only. Each value can involve many phase patterns and many trials. They concern an exact table, a specified apparatus, and a known number cap. Closely spaced choices can be almost useless with finite data. A collector with both exits would just count the joint total.

The geometry of labeling and the geometry of arrival time save measurements here. The probability law and the discrete photons were assumed. The result cautions against inferring the physical origin of a fading interference signal from its visibility alone.
