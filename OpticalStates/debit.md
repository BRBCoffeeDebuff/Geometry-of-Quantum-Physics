# The light can pay for the step

[Research plan](../RESEARCH_PLAN.md) · [Known photon subtraction](debit-protocol.md) · [Proof](debit-proof.md) · [The phase left over](debit-phase.md) · [Reproduction and tests](debit-check.md)

**Watch the light after the ring turns.** In the [previous experiment](onehit.md) the light still has every excitation. A moving field does the work. In this calculation the ring can gain exactly what the light loses. The readings on the ring alone could look almost identical.

Imagine a beam of circularly polarized light coupled to a ring. A forward step of the ring removes one excitation of the light. Stepping back puts one into the light. This exchange rule is our physical assumption. We choose the light frequency to match the energy the ring needs for its first step.

Why does the ring tend to stop there? Write down the energy cost of motion.

| Momentum steps from rest | Energy stored in the ring | Energy taken from light | Extra energy needed |
|---:|---:|---:|---:|
| −1 | 1 | −1 | 2 |
| 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 |
| 2 | 4 | 2 | 2 |
| 3 | 9 | 3 | 6 |

The ring's energy grows like the **square** of its momentum. The light pays the same amount each time. Only the first positive step balances. A weak, carefully timed coupling can favor those balanced configurations. At finite strength the switches can still inject energy and produce a backward step, even with an empty input.

## Try it with one excitation

Leave the coupling phase fixed for a chosen length of time. The ring takes the excitation with calculated probability **49.99%**. Divide the same time into nine pieces and change the coupling direction between them. The calculated probability rises to **99.77%**. On a successful trial we find momentum one and the light mode empty. At input sixteen the same design almost always fails.

![Calculated probabilities of exchange and of an interference test. A phase change improves several inputs but misses sixteen. Two outgoing interference tests approach 75 percent.](debit.png)

The [left panel](debit-data.csv) compares the two drives. The [right panel](debit-phase.csv) tests what survives in the light under longer sequences. Prepare an equal superposition of one and three excitations, with a fixed relative phase. After a forward step, recombine the two possible remnants against a phase reference. One setting of this test gives 50% if the remaining wave keeps its relative phase. The new sequence approaches 75%. Repeating with three and nine gives the same limiting reading. [The two phase shifts together](debit-phase.md) cannot be explained by moving the clock origin.

## What did we learn?

With increasing time, the model approaches a single exchange for each fixed nonempty preparation. Even the sum of the magnitudes of the mean switch payments approaches zero on finite-mean inputs. It can get the number right and still change the wave. The switching schedule is imposed externally. The calculation does not cost out making, controlling or reading the ring.

The shortest standard account is a resonant two-state atom with a rotation rate proportional to the square root of light occupation. It predicts the control effect directly. Keeping all the ring states explains which errors cost energy and why they vanish. [Existing atomic schemes](debit-protocol.md) already aim for a stronger operation that preserves coherence.

**We still put the quantum in.** The light has an assumed ladder of excitations. The periodic rotor has an assumed quantum of angular momentum. We chose which changes occur together and used ordinary quantum probabilities. The picture of a line meeting a parabola explains selective energy matching. It does not derive the common action scale, a permanent record, or the destination of a shared signal. All numbers here are predictions. No laboratory test was performed.
