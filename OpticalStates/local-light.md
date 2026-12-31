# What can two counters learn from a wave?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Proofs and replay](README.md#replay) · [Previous guide](darkness-and-clicks.md)

Imagine a pulse split equally between two laboratories. Each counter lights on four out of ten launches. **How often do both light?**

| Preparation or response rule | Neither | Left only | Right only | Both |
|---|---:|---:|---:|---:|
| Independent coins, each with chance .4 | .36 | .24 | .24 | .16 |
| One photon, 80% efficiency, no background | .20 | .40 | .40 | 0 |
| Six smooth paired instructions with private noise | .20 | .40 | .40 | 0 |

For one photon the conventional derivation is short. A balanced splitter maps one input excitation to a superposition of left and right, each with squared amplitude one half. There is no component with two excitations. With efficiency .8 each side reports on .4 of the launches. The remaining .2 are silent.

The third row is the surprise. [Six possible pairs of instructions](darkpair.md) can reproduce the entire lossy scan in this simple experiment. For any one pair the ranges of power where the two stations might answer are arranged so they never overlap on an allowed split. This construction makes smooth probabilities and then tosses local coins. It does not supply energy to the counters or explain how the instructions arose. It shows why **zero doubles and a smooth average alone** cannot decide what the light was.

## Bring back the geometry of time

[Record the wave over time](route.md). Integrate the signed, power-normalized waveform and draw that history $f$ on the rim of a disk. Among all fillings choose the one minimizing the integrated squared slope. At fixed boundary this is a harmonic extension. Its cost $A$ is the sum of spectral energies divided by their angular frequencies. It has units of action.

Now ask how far that recording is from a matching one at half power. Its height changes by the factor $1/\sqrt2$. The minimizing filling scales the same way. So the cost of their difference is
$$
 A(f-f/\sqrt2)=(1-1/\sqrt2)^2 A(f)\simeq .0858\, A(f).
$$
This is a minimum over ways to fill in a *specified* history. Taking the earliest path through the apparatus would discard [interference information](../TemporalPaths/minimum.md). We have no evidence of a second physical direction of time.

The holographic question is precise here. Which interior facts are fixed by the boundary? The drawing determines the optimal extension and its cost. It does not specify how many excitations were prepared or what state the two counters share. [Physical holograms](../WaveHistory/hologram.md) require a reference and a recording medium. Turning a cost of action into bits of memory, or into an area in gravitational units, would require additional laws.

## Make the distance answer a question

In ordinary coherent optics the squared overlap of two pulses is the exponential of minus the difference cost divided by an action scale. The [clock argument](clock.md) explains why a particular set of symmetries would choose this match law up to calibration. We have to justify its application to the **complete** input at each receiver. Matching average powers does not establish it.

Use three settings. Send the whole wave left, then right, then divide it equally, interleaving the settings at random. Suppose each full rate is .8. Assume the full and half inputs have squared overlap at least .75 at each station, and the two arriving probes are a product independent of the receivers. Each receiver uses a fixed local quantum measurement with no messages or setting labels. Even if the counters were **entangled with one another** before the light arrived, the double rate at balance must be at least **8.625%**.

![Classical coordination and entangled memories achieve the same limit along the green arc. A single photon lies below it with a different input state.](quantumready.png)

The reason for a gap is easiest to see if both counters never fire together. A receiver silent on the half wave can then respond to the full wave only through its distinguishable part, at most a quarter. The common memory has to be confined to combinations where at least one station is silent on the half wave. The sum of full rates cannot exceed $1+.25=1.25$. We asked for $1.6$. [45P](halfway.md) gives the whole quantitative curve with classical advance instructions and a conditional overlap limit. [45Q](quantumready.md) proves the same optimum near the example for receivers sharing a quantum state.

The first table uses **only** the balanced singles. The 8.625% number uses the two full rates and leaves the balanced singles free. It remains a lower bound with extra requirements, although a strategy attaining it need not satisfy them. The six-instruction example escapes by violating the uniform response constraint. The split photon escapes because its two incoming arms form one joint state.

## Which assumptions matter?

| Change to the experiment or model | What we learned |
|---|---|
| [45K](quietshare.md) Allow a variable fraction to go to an unused port. | Under local classical instructions with independent private noise, an exact imitation across all splits at 80% efficiency requires at least 1.168 bits of mutual information, rounded. |
| [45L](onecut.md) At perfect efficiency let every fraction sent left reveal the fraction sent right. | Two bits of common entropy suffice for all full splits. On an eight-step grid adding the settings that divert one step raises the minimum from 1.75 to 3 bits. |
| [45M](reversals.md) Limit how often a hidden instruction can switch off as power increases. | Any fixed mean allowance still costs unbounded coordination as the tested grid gets finer. The observed mean curve can hide these switches. |
| [45N](softturn.md) Limit the turning speed of each probability arrow in mean square. | With perfect individual target rates and speed budget 4, the chance of a blank or double at balance is at least 12.5%. |
| [45O](darkpair.md) Allow losses and smooth responses. | Even exact imitation can return. Analyticity rules it out at 80% for exact zero over a scan, but by itself gives no robust experimental margin. |
| [45P](halfway.md) and [45Q](quantumready.md) Supply a calibrated similarity guarantee. | Three settings give a test with a finite margin. Changing the incoming state or leaking the setting can break that guarantee. |

[Replay the seven studies](README.md#replay). These are proofs, simulations and instrument designs. No laboratory data were collected. The [7,500-launch comparison](quantumready-check.md) tests the specified local input and readout model. It makes no new prediction against conventional quantum mechanics.

## Is it simpler?

The minimum gives one number for comparing complicated pulse shapes. That is useful. To predict two readings we added a source model, an action calibration, a rule for combining systems and a local measurement law. The elementary one-photon calculation is still shorter. Two extra physical questions remain even after getting the table right. What fixes the amount one detector receives? What makes one permanent record? Neither a surface drawing nor the detector coordination bounds answer them.
