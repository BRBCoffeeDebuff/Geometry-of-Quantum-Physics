# A surface can miss a second photon

[48K · Plan](../RESEARCH_PLAN.md) · [Literature](collectone-protocol.md) · [Proof](collectone-proof.md) · [Checks](collectone-check.md)

Give a light pulse eight possible times. Split it, delay one copy by one tick, and recombine. Collect one of the two outputs. Which pulse gives the greatest chance of counting exactly one excitation there?

**One photon in a smooth half sine reaches 96.98%.** The shape follows from a minimum over time. The missing output measures differences of neighboring wave amplitudes. With zero amplitude beyond the ends, the half sine has the least total squared difference.

![The smoothest wave is best transmitted. Alternating the signs hides an additional photon. The error falls with the length of the pulse.](collectone.png)

Now add a second photon with the same envelope but alternating signs. It largely cancels at the observed output. The chance of exactly one count is still **94.15%**. By extending the pulse we can bring both answers arbitrarily close to one. A good record at one surface can miss an entire excitation.

## What can a single count tell us?

For any passive collector with vacuum in the unused inputs, sort the input wave shapes by how much power they transmit. Call the shapes transmitting more than half the strong group. The total number of excitations in the group can be measured in a separate preparation.

If the collector counts exactly one on 99% of all starts, **at least 98%** of the input weight must have exactly one excitation in that whole group. Other excitations can hide in poorly transmitted waves. A perfectly transmitted excitation with any number of invisible companions gives perfect results.

This calculation allows interference, entanglement and arbitrary input counts. A detector that reports only whether anything arrived can be fooled by a bright beam. A passive collector and ideal counting cannot turn a mixture of ordinary coherent pulses into a reliable single-photon signal.

The geometric minimum selects the best shape under stated time constraints. The one-excitation condition still comes from the input, and our count rule assumes quantum optics. The next test is to change the interference phase between launches so a second photon cannot stay hidden in the same place.
