# 59V · The cost of keeping the original date

[Proof](lastingdate-proof.md) · [Checks](lastingdate-check.md) · [Literature and protocol](lastingdate-protocol.md)

Write “tick 7” on a meter when the event happens. If somebody checks at tick 11 or tick 100, the same display must still say “tick 7.” Give the meter all the hidden memory it wants and let one fixed motion run the whole experiment. What does such a clock need?

**For a smooth waiting law the least mean energy above the floor grows in direct proportion to the number of checks per second.** The proportionality includes the probability of any report. A meter that stays silent most of the time can be cheaper on average.

![Costs for lasting dates versus an age reading, with an example where the lower estimate alone says nothing.](lastingdate.png)

The distinction from the [age counter](tickprice.md) is physical. If I know the current tick, a moving mark tells me when the event happened. If the meter has to display the date immediately and keep it, separate newly written dates must be distinguishable forever within the run. This forces part of the motion to keep pace with the ticks even when its states overlap.

For a report probability of about 63% and 16,384 ticks in one time unit, the minimum mean generator lies between 30,780 and 32,535 in inverse time units. The scalar age construction for the same waiting probabilities costs about 253. Both are ideal mathematical clocks. The efficient permanent-date example has already encoded the distribution of answers at launch.

The product of minimum mean energy with one tick duration approaches $\pi\hbar$ times the report probability under the usual conversion. This is a price for running a clock. The equation contains no energy transfer to a detector on any one trial.
