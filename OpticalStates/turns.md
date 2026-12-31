# 39I · One turn cannot split like a wave

[Short guide](one-signal.md) · [Prior work and frozen comparison](turns-protocol.md) · [Mathematics](turns-proof.md) · [Tests](turns-check.md)

**Could we get whole units just by wrapping the time history around a circle?** Imagine that the signed waveform drives a hand on a dial. A positive signal advances it. A negative signal takes it back. Require the hand to end where it began every period. It must then make a whole number of net turns.

There is an immediate catch. The waveforms in our [original time geometry](clock.md) already take the hand back by exactly the distance it advanced. Their net turn is **zero at every brightness**. Treating the hand as an angle makes no change to their distance. To give this idea its best chance, let us allow a new kind of input.

## Feed a steady one-turn signal into a balanced mixer

Leave the other input blank. An ordinary mixer produces the original speed divided by $\sqrt2$ at each output. The two energies add to the incoming energy because energy goes as speed squared. The hands each make about 0.707 turns. Neither comes back to its starting point.

Try sending a full turn to one randomly chosen output. The energy is right. The mean signed turns are now just 0.5 each. To raise each average to 0.707 we could sometimes send whole turns to **both** outputs. Even the least expensive way of doing it would require 41.42% more energy.

![Wave energy required to reproduce equal signed outputs, and the cost of filling a disk with a winding boundary.](turns.png)

This is why counting whole turns and splitting wave amplitudes are different operations. Ordinary quantum optics makes that distinction too. A one-photon input has zero mean field. Its alternatives have probability one half each at a balanced splitter. The 0.707 is a probability amplitude in that calculation. We have no reason to identify it with the mean motion of a physical hand in a photon experiment.

## What happens inside the sheet?

Our time geometry [fills in a boundary](clock-proof.md) by minimizing squared slopes. If the hand must live on the circle everywhere, a boundary going round once cannot fill a disk smoothly. Pierce the disk and the hand can keep turning around the hole. The smaller the hole, the larger the cost, without bound.

If the hand can shrink, it can disappear at the center. The cost then stays finite. We have added a radial coordinate. The winding describes a chosen boundary history and need not count a detector deposit. In either picture the size of the dial was set by hand.

**Decision.** Keep the ordinary minimum as a comparison of histories. Abandon the claim that identifying its values around a circle automatically supplies the action in light. A mixer can still treat the net turn separately and mix the ordinary oscillations. The next question is whether it can do that in real time without knowing how a pulse will finish.
