# 36F · Which light gives the best single warning?

[Proof](match-proof.md) · [Finite implementation](match-check.md) · [Prior optical results](match-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

Imagine an optical component that ought to leave a wave unchanged. It might shift the phase at one frequency or at many. You get to choose one preparation before learning where the problem is. Your instrument gives a single answer per launch. Did the outgoing light pass the test for the light you sent in?

We want a small failure rate to guarantee a small effect on **every** signal of bounded mean energy. [36E](phase.md) optimized a geometric distance. A failure probability is related to that distance but levels off at 100%. Changing what we optimize changes the best source.

## Three designs

Use half a fundamental energy unit on average in the arm through the component. Adopt the [.4 exponent](match-proof.md) in distance, or .2 in failure probability. Apply a half-turn at the fundamental frequency after the design has been chosen.

| Preparation | Predicted failure rate |
|---|---:|
| Coherent wave optimized for the sheet distance | 53.49% |
| Coherent wave optimized for a binary warning | 62.37% |
| Superposition of empty and singly occupied at each harmonic | 68.73% |

The last preparation achieves the smallest common bound among all probes in this model. It does not require entanglement **between frequencies**. A different task, such as detecting a fault already known to be at the fundamental, would call for a different allocation.

![The three predicted detection rates versus energy through the component, and the energy cost of supplying one separate bypass excitation at every retained frequency.](match.png)

## Why the last source helps

A half-turn changes the sign of odd occupations. Two excitations in a mode pick up two half-turns and their sign returns to the start. If we are looking for this fault, we can do better by putting the available energy into the first excitation and keeping a coherent empty alternative. This is a [known advantage in binary phase sensing](match-protocol.md). Our question was whether protecting against a reversal at each frequency also protects against many smaller phase shifts acting together. The answer is yes for the product preparation with the derived weights.

## Count the light that goes around the device

One implementation splits a single excitation between the device and a bypass, then undoes the split. The bypass supplies the reference. If we supply one such excitation at **every** harmonic through 12 on every launch, the two paths together cost 78 fundamental units. The device sees only about .403 of those units in the truncated version of the third design. The rest goes around it. Sending all harmonics this way would require unbounded energy.

The comparison above charges the light entering the device. It can matter when that arm contains a delicate sample. It does not settle the cheapest whole experiment. No universal lower bound on the cost of a phase reference follows from this particular implementation. The study assumes standard optical states and tests and reports no laboratory measurements.
