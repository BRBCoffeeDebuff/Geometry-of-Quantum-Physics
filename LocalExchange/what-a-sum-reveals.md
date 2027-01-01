# What a sum reveals

[One pulse](../ONE_PULSE.md) · [Previous guide](two-paths-one-step.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Can we get counting from a wave without assuming that every pulse has a precise energy?** There is a conditional way. It uses only a dim and a bright preparation. Its price is an exact rule about the information in the readings.

### Give a reader two numbers

Each number is an independent energy measurement from the same setting. Can the reader tell which brightness was used? Now hide the individual numbers and show only their sum. Does the reader lose anything?

Assume one bright reading has the same law as the sum of two independent dim readings. Assume that whatever can happen on bright trials is also possible on dim trials, in the sense of probability zero. Then the answers draw a useful dividing line.

| Additional observation | What follows |
|---|---|
| The sum gives all the evidence and larger totals never weaken the case for the brighter setting | [82G](brightpair.md) forces Poisson counts of one equal amount, apart from an empty device. |
| The sum gives all the evidence but the ordering may fail | [82H](hiddencount.md) still gives Poisson counts, but a counted event can have a variable size. The exact total must identify how many occurred. |
| Only the noise in long sequences agrees | [82F](traincontrast.md) tells us about a variance. Different single-pulse laws can be almost impossible to distinguish in a long sum. |

![How two sizes reverse the order, and how two continuous readings can reveal brightness after their total is fixed](brightpair.png)

### A revealing failure

Allow sizes one and the square root of two. Exact arithmetic can separate their counts from the total. But 239 of the small pieces and 169 of the larger pieces give the same reading to two decimal places. A mathematical inference may rely on precision and rare events the apparatus cannot deliver. The [measurement check](hiddencount.md#precision-is-doing-real-work) shows the problem in simulated records.

### The physical gap

In a wave model, mixing identical signals in phase can double one output intensity while canceling the other. Preserving the entire *distribution* of energy readings across such a transformation is an added requirement. Geometry of the amplitudes alone says even less about the information hidden by summing two readings.

Ordinary coherent-state quantum optics starts with a known action spacing. The Poisson law follows from its number-state coefficients, and conditioning two independent equal-rate counts on their sum gives a binomial split. The inverse argument replaces the assumed sharp inputs of the [two-path proof](oneturntwice.md) with independence, a doubling rule, overlap and a likelihood rule. It has not explained why that rule holds, fixed the unit across sources, or predicted a departure from ordinary optics. A programmed classical counter can pass.

The next comparison returns to distance. Take the same small step in wave amplitude twice, once from zero and once on top of bright light. Test how much the two distributions of an actual meter change in each case. This may separate equal payments from unequal ones on ordinary bright trials.
