# One qubit changes the answer

[48F · Plan](../RESEARCH_PLAN.md) · [Screen](turnmemory-protocol.md) · [Proof](turnmemory-proof.md) · [Test](turnmemory-check.md)

The [three paths](turnerase.md) left three different marks on an oscillator we cannot reach. With a classical answer from its partner, even a perfect phase correction could return at most two thirds of the inputs when the two shifts enclosed half a phase turn.

Keep one extra qubit coherent until the correction. **The same source can now return almost every time.** The finite example gives 96.08%. Read out the extra bit prematurely and forget its result, and the same design drops to 54.72%.

![Half-turn recovery with a quantum memory and the effect of making a wave longer under phase drift.](turnmemory.png)

## What the qubit remembers

Picture a wave with narrow peaks at regularly spaced positions. Attach one state of the qubit to even peaks and the other to odd peaks. A move by one place trades even for odd. Flip the qubit at the same time to restore the matching. The momentum kick gives neighboring peaks opposite signs. Flipping the sign on the odd qubit component cancels this second effect too. Reading which peaks were odd destroys the combination that made both corrections possible.

This wave is prepared locally with the qubit. The retained partner and a joint measurement let us use its correlations in the correction. No signal is sent to the escaped light. The [details](turnmemory-proof.md) also show why saying “one qubit” leaves out a substantial resource. Our example uses a 17-peak test oscillator with about 262 excitations, two entangled modes with 20 each, calibrated controls and classical messages.

## One rule with a sharp limit

When the area in turns is a fraction in lowest terms, the **denominator** is the minimum number of coherent memory states needed to approach perfect recovery. One half takes two, two fifths takes five. An irrational number of turns defeats every fixed finite size in this ideal limit. A finite experiment cannot reliably tell a simple fraction from a nearby irrational number. In the picture a tiny error in area makes an increasingly long row of peaks respond worse.

This is geometry in the space of two oscillator components. It explains how much information the receiver must preserve. The phase law, quantum oscillator and externally supplied kicks all remain assumptions. We have derived a condition on the memory, with no derivation of the action a detector receives. The next question is what remains when the push itself must come from a finite physical store.
