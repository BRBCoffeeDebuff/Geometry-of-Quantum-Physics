# 53X · How many labels does it take to remember a phase?

[Proof](delaypolygon-proof.md) · [Checks](delaypolygon-check.md) · [Literature and protocol](delaypolygon-protocol.md)

Give a light pulse a little extra travel time on one arm of an interferometer. Two fields that used to reinforce can now cancel. Add the same delay again and they reinforce. Two real numbers rotating in a plane remember how far around the cycle we are.

Could a list of hidden labels do just as well? Allow arbitrary jumps between labels, with any fixed rates. Only the current label goes on to the next stretch of delay. Each label can even carry its own preference for the two detectors.

**One experiment gives a lower bound on the size of that list.** Choose a random delay spanning 16 cycles, record which output wins as plus or minus one, and multiply by the cosine of the applied phase. Average over all launches. Ideal interference scores 0.5. With 32 labels the best possible score is at most 0.2285. A true mean of 0.48 would require at least 95 labels under these rules.

![A jumping ring loses its oscillation. A universal ceiling for 32 labels falls with the duration of a randomized test.](delaypolygon.png)

Why? Give each label a dot recording how its response follows a cosine and a sine over the whole experiment. A long, clear fringe would require the outer edge of the dots to follow a circle closely. Each straight side costs some accuracy. The [argument](delaypolygon-proof.md) counts how much. A ring of many labels really can keep up for longer.

The delay is a physical control. The circle lives in the two numbers describing a wave. A classical phase angle can turn continuously forever in this idealization, as can the relative phase of two quantum amplitudes. This gives a reason to keep that simple geometry. It leaves the amount of light in a single record unexplained.
