# 38Z · What if the hand of the clock can keep going?

[Short guide](one-signal.md) · [Frozen comparison and literature](unwrapped-protocol.md) · [Proof](unwrapped-proof.md) · [Test and code](unwrapped-check.md)

Picture a wheel marked every full turn. Replace the wheel by a very long tape printed with the same repeating pattern. A sensor that responds to the pattern still sees the same marks. Can it tell whether it is looking at a wheel or a tape?

In our model the light and the receiver exchange motion through **one repeating wave**. Losing one light excitation advances the receiver's momentum by one unit, even on the tape. On the tape its initial momentum can be anywhere in a small interval. Going from 0 to 1 costs one energy unit. Going from 0.125 to 1.125 costs 1.25 because the energy is the square of momentum. Both changes have the same size. The second has a poorer match to the light.

Use a pulse tuned for the first change. At strength 1/32, the predicted chance of success is **99.93%** from rest and **0.28%** from 0.125. Spread starting momenta uniformly between −0.25 and 0.25 and the rate is **12.44%**. Each percentage counts every launch. Even a miss can send motion the other way.

![Calculated transfer peaks narrow as pulses lengthen. The signal from the same broad packet fades.](unwrapped.png)

## How much tape?

Keep the shape of the pulse rectangular. Halve its strength and double its duration. The wave picks out a narrower band of momenta. A fixed ordinary wavepacket eventually misses almost every time. To do as well as a wheel at rest, the starting momentum has to concentrate even faster than that band shrinks. Then the receiver wave must spread over many repeats of the pattern. [An uncertainty bound](unwrapped-proof.md#the-price-in-length) quantifies the trade. At strength 1/256 one calculated packet occupies a root-mean-square extent of about 326 turns and succeeds 99.61% of the time. That length is in a phase coordinate. It gives no flight distance in our laboratory.

## A failed way to tell wheel from tape

Take a wheel with a tunable starting offset. Use a different offset on each run, drawn from the tape's momentum distribution. The entire momentum and photon histogram agrees. One can scramble the phases **between** those offsets without changing any of these records. The equivalence even survives a sequence of probes if their operations all respect a shift by one turn. This would fail for a device that can register which copy of the pattern it sees.

Ordinary wave mechanics already predicts this. Fourier analysis gives the unit change from a single harmonic, energy matching gives the narrow peak, and the assumed quantum of light still supplies a scale. An integer change alone establishes neither a circular state space nor the origin of the unit. Next ask whether a differently timed or frequency-swept pulse could accept the whole band without paying elsewhere.
