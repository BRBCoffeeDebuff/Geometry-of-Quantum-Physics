# 39F · A different receiver changes what counts as evidence

[Short guide](one-signal.md) · [Prior results and fixed test](poisson-protocol.md) · [Proof](poisson-proof.md) · [Calculation and test](poisson-check.md)

**Ordinary laser light can pass the earlier 25-point cut.** The earlier comparison asked whether a continuous classical receiver could absorb enough. Now leave the receiver quantum in both experiments and ask whether we can recognize the light.

Each launch goes either to a swept receiver or to a meter that flags three or more photons. Subtract the bright-flag rate from the receiver's hit rate. With the [same sweep](bright-check.md), the calculations give

| Source and receiver | Hits minus bright flags, percentage points |
|---|---:|
| Continuous classical wave and classical receiver of 39E | At most 0 |
| Coherent laser pulse, mean one, quantum receiver | 31.51 |
| Best mixture of coherent pulses, same quantum receiver | About 34.28 |
| Exactly one photon, same quantum receiver | 49.10 |

These are model calculations for ideal measurements. A positive difference can originate in the way the receiver works. Using the 25-point cut to identify the source would be a mistake.

![Contrast versus the brightness of a coherent pulse and the separate number-dependent receiver and monitor responses.](poisson.png)

## A simpler argument than simulating every pulse

Start at the bright end. Three photons always set off the monitor. Even if the receiver responds every time, those launches add nothing positive to the difference. With zero photons the receiver cannot gain momentum in this design. That leaves just **one and two**.

A laser pulse of specified intensity gives a known distribution of photon numbers. Plot the fractions of ones and twos as the intensity changes. Randomly alternating different pulses can only average points in that picture. No average can do better than the best individual point. This is the familiar geometry of a convex set.

With independent bounds on the receiver's responses to one and two photons, [the calculation](poisson-proof.md) gives an upper limit of 38.13 points even without knowing its detailed behavior at higher numbers. That is a conservative limit. The 34.28-point figure uses the particular equations of motion.

## Which experiment is worth doing?

To identify the source, use a calibrated meter that can report **exactly one** if available. A coherent pulse can give that answer at most 36.79% of the time. An ideal one-photon source always gives it. With the same allowance for adverse error, a conservative design needs 35 launches against 60,350 per arm for the two-arm test with loose calibration. A meter that only distinguishes below three from at least three need not identify one separately.

Keep the sweep for learning how a receiver changes a wave. For source identification, the simpler quantum-optics test wins when both instruments are available. Neither calculation explains where a quantum of action comes from. Both assume it.
