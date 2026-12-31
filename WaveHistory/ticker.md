# 27Y · When does a boundary keep time?

[Record](README.md) · [Comparison fixed in advance](ticker-protocol.md) · [Proof](ticker-proof.md) · [Predictions and checks](ticker-test.md)

A clock hand goes from twelve to six. Your camera takes a picture at each end. Can you tell whether the hand kept time along the way?

Here the hand is a relative phase. Put four possible signals into the [three-output device](edges.md). Even labels rotate one way and odd labels the other. Superpose an even and an odd signal so that a half turn of their **relative** phase takes a bright interference output to a dark one. Call that one tick.

There are two ways to make the tick. Give each of the three outputs its own phase shifter. Or let one device read two outputs together, coherently, and set the phase from their combination. In the perfectly recoverable version, both get every scheduled tick right. Halfway between checks the probability of matching the intended state is **25% with the three independent shifters and 100% with the joint control**. The missing 75% is still in the apparatus, in states outside the encoding.

![Joint control tracks the intended phase. Three independent fields recover at one tick. The smallest initial error obeys a sharp bound as recovery improves.](ticker.png)

## Why does it slip?

Imagine looking inside one encoded signal. There are four components. In this setting three follow the intended rotation. The fourth goes backwards at triple speed. At the end of a tick it is one full turn off, which looks perfect. Halfway it points in the opposite direction. The combined overlap is $(3-1)/4=1/2$. Square it to obtain the 25% match.

Could we just turn off the troublesome component? Yes. The other three now keep perfect phase. The cost shows up when we lose an output. Each surviving pair still reads any single label. The best **entanglement fidelity** after that loss falls to at most **75%** in this family. This score tests a coherent message tied to an untouched reference. It is distinct from a fraction of correct time labels. The two appearances of 75% in this story refer to separate experiments.

[The complete optimization](ticker-proof.md) considers every independent Hamiltonian, including those that mix levels. It gives a sharp curve for small times between these extremes. In one example a perfectly calibrated mean clock rate still permits a large error. The components rotate at different speeds even when the average is right.

## What is physical here?

The clock has to be supplied. In this thought experiment the phase speed is set by calibrated energy differences or by programmed rotations. Lab time enters from outside. If the original four labels are literal pulse slots and the aim is to **move** a pulse to the next slot, that requires mixing the labels. Independent generators fail even more directly in this encoding. A relative phase trace and a measured time of flight are different observations.

The [Eastin–Knill argument and later work](ticker-protocol.md) already explain why a finite, perfectly protected continuous clock cannot be implemented this way. The useful geometric step here is that a projection onto three simple directions gives the exact best initial error and the price of recovering a coherent message for this particular array. Joint control removes the conflict by using information held in a pair.

The ordinary calculation is to rotate each component, add the amplitudes and square the result. Quantum mechanics and coherent wave propagation predict the same overlap in the proposed test. This gives a way to expose a hidden clock error. It supplies neither a physical law choosing the earliest route nor a value for the action exchanged on an individual detection.
