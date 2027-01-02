# What does it cost to keep every pair simple?

[Plan](../RESEARCH_PLAN.md) · [Why the third reader matters](thirdreader.md) · [Search](phaseprice-protocol.md) · [Derivation](phaseprice-proof.md) · [Checks and test](phaseprice-check.md)

Start with a single quantum of light occupying a superposition of two modes. The relative phase is unknown to the device. Give the device two more carriers and let it send one output to each of three receivers. How clearly can each receiver see that phase?

A perfect copy would give 100% contrast. A receiver facing the right way would always see the plus sign. A contrast of 50% means that receiver sees plus three times out of four. Use the mean contrast over receivers and six equally spaced input phases, with each dial aligned to the phase the experimenter sent.

| What the device can do | Best contrast | Chance of the matched plus sign |
|---|---:|---:|
| Measure the input and prepare outputs from the resulting classical record | 50% | 75% |
| Use any quantum process, provided each pair of outputs can be explained by independent choices given their arrows | **62.5%** | **81.25%** |
| Use any quantum process on this input | 66.67% | 83.33% |

![The upper bounds meet the pair correlation constraint at 62.5 percent. A source revealing its control label permits perfect copies.](phaseprice.png)

## Where does the price come from?

Ask two receivers whether they agree when they both look along a chosen axis. Repeat with the axis rotated a quarter turn. For two arrows, the sum of the two mean sign products is just their dot product. It cannot exceed one. The quantum calculation links this constraint to how much of the original phase each receiver can keep. In this device it costs at least one twenty-fourth of the original contrast to make all the pairs compatible with arrows.

The [best constrained device](phaseprice-proof.md) can reach that limit. It does something more. The **entire state of each pair** has a description using shared randomness and separate local states. Yet those pair descriptions fail to reproduce the three-way interference. Reading only two receivers can conceal the need for a different description of the whole.

## What is the catch?

Give the device the setting used by the source and it can make perfect copies. A classical signal split into three weaker beams can also preserve its normalized phase. Neither example has the specified resources of one unknown qubit. This result starts inside quantum theory, with calibrated measurements and a supply of physical carriers. It provides a test of a restricted geometric description and no independent derivation of the quantum of action.

The next question is whether requiring one explanation for all three receivers forces the device all the way back to measuring and preparing.
