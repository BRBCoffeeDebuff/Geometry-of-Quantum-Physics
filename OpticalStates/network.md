# A common conductor explains the shared energy

[Research plan](../RESEARCH_PLAN.md) · [The fourth answer](simplex.md) · [Prior work](network-protocol.md) · [Proof](network-proof.md) · [Proposed measurement](network-check.md)

**We can replace one chosen formula with a circuit.** Connect each receiver through an equal capacitor to one electrically isolated conductor. Connect that conductor to ground through one more capacitor of the same size. The conductor can rearrange its surface charge, but its net charge stays zero.

![Three receivers connected through equal capacitors to a common node and then ground. A graph shows the minimum third coupling for a passive network.](network.png)

A capacitor's stored energy grows as the square of the charge on it. Each branch capacitor carries the charge put on its own receiver. The capacitor to ground carries the sum. Add their energies. In units of the energy of a single step, the result is exactly the [half-shared cost](rings.md).

| Two receiver changes | Branch capacitors | Common capacitor | Total energy |
|---|---:|---:|---:|
| One forward, one still | ½ | ½ | 1 |
| Both forward | 1 | 2 | 3 |
| One forward, one backward | 1 | 0 | 1 |

This explains how two receivers can each accept one excitation on their own while a simultaneous step needs more than the two excitations can pay. It also makes opposite changes cost something. This design gives the [largest possible gap](simplex-proof.md) within the matched quadratic model.

## Can the fourth answer actually occur?

In our three-ring example, each pair passed an individual energy test. Yet the three together could move twice forward and once back for the price of one. We had allowed any stable quadratic energy. Ordinary positive capacitors impose an additional restriction.

Hold two cross coefficients at $2/3$. The [fourth answer](simplex.md) requires a third coefficient of $1/3$. A passive capacitor network requires **at least $4/9$**. Achieving the earlier value in the reduced circuit would require a negative capacitance. The gap to the extra state is at least $2/9$ of an energy unit in this comparison. Adding uncharged internal conductors cannot bypass the bound.

The general result goes further. In the specified passive model with matched single steps, check whether all receivers are connected to one another without using ground as a bridge. If so, **only rest and one forward step on one receiver match the energy supplied by the light**. If the receivers fall into two separate groups, one can step forward in each group with no extra energy cost. Contact through ground alone does not enforce a single mark.

## What did we really simplify?

We have an ordinary physical reason for a common cost. A local shared conductor could supply it. The characteristic light frequency, the magnitude and sign of the elementary charge, the coupling that moves a charge, and the rule for reading one outcome all remain separate inputs. Capacitors alone can store continuously varying classical charge. Connecting distant detectors to a single hidden conductor would be a new physical assumption requiring its own propagation model.

This is a circuit calculation and a proposed measurement. No such detector has been built or tested here.
