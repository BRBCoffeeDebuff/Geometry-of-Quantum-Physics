# One step on each ring can still mean two steps

[Research plan](../RESEARCH_PLAN.md) · [One absorber](debit.md) · [Prior work](rings-protocol.md) · [Proof](rings-proof.md) · [Test and replay](rings-check.md)

**Giving each receiver room for one excitation does not force a signal to choose just one receiver.** A single incident excitation hides this difference. Send two through the very same mode and it becomes easy to see.

For one ring, motion costs energy like the square of its momentum. Light supplies one energy unit per step. The two curves meet at zero and one. Now place two such rings in the same optical mode. The light can pay one unit to each. The second ring has its own first step.

## Change one physical assumption

Suppose some energy depends on how the two rings move together. This could be an interaction in a model of a joint receiver. Charge a fraction of the cost according to the **square of the sum**, keeping the rest as the **sum of the squares**. Leave the cost of either ring moving alone unchanged.

| Final steps | Available from light | Independent rings | Half the cost shared | Only total momentum matters |
|---|---:|---:|---:|---:|
| Neither moves | 0 | 0 | 0 | 0 |
| One moves forward | 1 | 1 | 1 | 1 |
| Both move forward | 2 | 2 | 3 | 4 |
| One forward, one backward | 0 | 2 | 1 | 0 |

In the middle design it takes extra energy to move both forward. In the last design opposite motions are free. The latter design fails even on one incident excitation.

![Two incident excitations. The chance of two forward steps falls as shared energy increases. With a cost for total momentum alone, abnormal readings dominate.](rings.png)

These are [calculated rates](rings-data.csv) at equal coupling and fixed pulse area. Read each ring and the light left over on every trial.

| Two incident excitations | Exactly one forward step | Both take one | Neither moves | Other |
|---|---:|---:|---:|---:|
| Independent rings | 11.14% | 81.28% | 7.57% | 0.01% |
| Half shared | 63.30% | 0.015% | 36.62% | 0.064% |
| Total only | 16.22% | 0.001% | 9.24% | 74.54% |

In particular, suppressing two marks can leave **no mark at all**. The pulse was timed for one excitation. A [longer sequence](debit-proof.md) can improve this for the middle design, in a limit that takes arbitrarily long.

## Which receiver?

For a single incident excitation, links with squared strengths 70% and 30% give almost exactly those fractions in both the independent and half-shared calculations. With two excitations and independent rings, about 67% of all launches move both. Among the 22% moving only one, the first ring gets **99.53%**. The half-shared design gives 70.00% rounded among single steps. Quoting the winner alone would hide how the apparatus works.

Standard quantum optics has a short description. At resonance the light couples to one particular superposition of the two possible first steps. That direction is called the bright state. The two coefficients are the two link strengths. A second excitation can leave that superposition for the state in which both rings moved, unless an interaction inhibits the move. This is familiar collective absorption.

The [distance between incident wave histories](clock.md) has no way to tell which of these three receiver energies we installed. The extra cost changes the physics. One local device could in principle be engineered with such a coupling. We cannot silently extend it between distant laboratories. The model also assumes quantized light, two quantized momenta and the usual readout probabilities. It does not explain how the superposition becomes one lasting record.
