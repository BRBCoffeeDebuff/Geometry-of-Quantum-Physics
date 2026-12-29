# 38L · Does one signal leave one excitation?

[Prior work and plan](payment-protocol.md) · [Proof](payment-proof.md) · [Counting and experiment](payment-check.md) · [Guide](chain.md)

A detector reports either a blank or a signal. Send in vacuum. Now count the excitations in the outgoing wave shape that the meter touched. Does one signal mean there is one excitation to find?

**No. The way the detector changes the wave matters, even when the chance of a signal is identical for every incoming wave.** Here the bit is the result of a probe test. It can occur on vacuum because the controls supply energy. Counting the outgoing wave is a second measurement, separate from counting energy deposited inside the probe.

Take the [line probe of 38K](meter.md). It gives a signal on 29.29% of vacuum launches. On those signal trials, the outgoing mode has zero excitations about 13.81% of the time, exactly one about 60.36%, and two or more about 25.84% of the time. Even a blank can leave an excited wave.

## A phase that the signal rate cannot see

Consider devices that preserve the distribution of the measured field component when the bit is ignored. For the original signal law, **at most 96.60%** of signal trials can leave exactly one excitation in that mode. There is a simple way to attain this ceiling in the mathematical model.

At any field value take the square root of the probability of a signal as its amplitude. That amplitude vanishes at zero. One can reverse its sign on the negative side without changing its square. With equal signs the two sides cancel against the one-excitation wavefunction, which is odd. With opposite signs they reinforce. The two choices minimize the same mean occupation but produce opposite parities.

![The linear probe, even update and odd update give very different outgoing populations with the same binary calibration. Varying the phase while keeping the minimum mean cost fixed moves the single-excitation fraction from zero to 96.60 percent.](payment.png)

| Device with the same bit probabilities | Mean outgoing occupation per vacuum launch | Exactly one in the mode given a signal |
|---|---:|---:|
| Linear probe | 0.50000 | 60.36% |
| Positive square roots | 0.40309 | 0% |
| Sign reversed across zero on signals | 0.40309 | 96.60% |
| Discard the wave and prepare a specified replacement | 0.29289 | 100% |

The last row enforces one excitation by preparing it. It breaks the requirement of preserving the field component. The middle rows specify mathematical operations. Implementing them in real time on a line is a separate question.

**What the geometry earns.** Two amplitudes trace a point on a unit circle. Its speed as the field varies gives the least unavoidable mean occupation for this model. The intensity alone cannot tell how the amplitudes reconnect at a zero. Even minimizing the cost leaves that choice open. Conventional oscillator physics gives the same answer. We still assume a vacuum wavefunction, a number scale, and a measurement rule. No departure from quantum mechanics has been observed.
