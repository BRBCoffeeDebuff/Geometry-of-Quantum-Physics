# The detector that misses four

[Current plan](../RESEARCH_PLAN.md) · [The simpler pulse](moving.md) · [Prior work](onehit-protocol.md) · [Proof](onehit-proof.md) · [Checks and proposed test](onehit-check.md)

Imagine pushing a ring with a traveling ripple. The brighter the prepared input, the stronger the push. We want a stationary ring on empty trials and exactly one step of forward rotation on every other trial. We get to look only once.

A single push tuned for one excitation almost always misses two. In the simplest picture two turns of the state that each exchange rest and motion take us back to rest. **Try three equal pushes. Shift the middle ripple by a quarter cycle and then shift it back.** The changes of direction let different input strengths reach the same destination.

| Excitations present | Short push | Longer push | Same longer push with the phase change |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 99.99% | 50.01% | 100.00% rounded |
| 2 | 0.000059% | 99.95% | 99.95% |
| 3 | 99.89% | 49.56% | 99.32% |
| 4 | 0.0037% | 0.0085% | 0.0049% |

[Calculated chances of one positive step](onehit-compare.csv). The peak drive setting is the same in all three columns. The last two drives run 50% longer than the first. The tiny difference between 99.99785% and certainty matters.

![A longer pulse works on two by itself, but the phase shift also covers one and three. Longer sequences miss four, eight and sixteen in turn.](onehit.png)

**Two alone would have fooled us.** Simply waiting longer works just as well there. The benefit of the phase change appears on the neighboring inputs. And four is still almost invisible. At four, each short piece completes a return of the two-state system, whatever direction we choose.

We can move that first missed number as far away as we like. Fifteen weaker pushes cover one through fifteen with a calculated success rate above 99.98% on each. Sixteen then leaves the rotor at rest on 99.98% of trials. The guarantee for an ever larger range takes ever longer. It holds in a limit for each fixed light preparation. There is always an input that defeats the proposed finite design at high accuracy.

## Follow the payment

On input two, the ring gains a mean kinetic energy of 1.00079 in units of its first excitation. The light loses **zero** excitations. The traveling ripple and switches do the work. A device that senses a number without taking it away could be useful. This one cannot explain why absorbed light delivers one unit of action.

Ordinary quantum mechanics gives the short calculation. Keep the two resonant momentum states. Each push rotates the state about a chosen equatorial axis. Three such rotations leave a rest amplitude $\cos a\cos(2a)$ with $a=\pi n/4$. Its zeros explain the first three successes. The [full derivation](onehit-proof.md) bounds the price of ignoring the other momenta and follows the energy.

We used an integer input, a rotor with an assigned quantum of momentum, a coupling proportional to the input, prescribed phases and a final momentum measurement. The geometry simplifies the design. It neither fixes the value of the unit nor produces a permanent record. The next question is whether the light itself can pay for a step without adding a specially designed absorber.
