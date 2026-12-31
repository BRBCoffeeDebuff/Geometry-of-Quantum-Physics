# 40K · Can a traveling pulse keep its contrast?

[What survives four waits](wait.md) · [Prior results](persist-protocol.md) · [Proof](persist-proof.md) · [Instrument and checks](persist-check.md)

**Listen to the same source for longer.** A long ring from a struck bell can sound like a pure tone. A finite listening time cannot tell whether the ringing would ever die away. Our four-copy test faces the same problem.

Choose four waiting times independently and uniformly between zero and a maximum. On each output subtract the phase expected from a reference clock. Then compare the four outputs around the ring. Call twice the extra chance of the plus reading above half the **contrast**.

If the contrast stays positive in the limit of arbitrarily long waits, a fixed isolated system must have three sharp frequencies in equal steps. With just traveling wave packets and a continuous spectrum, the contrast eventually goes to zero. The rate matters. No single waiting time can resolve all possible sources.

![Contrast for sharp lines, a mixture and a continuous traveling wave, plus continuous examples approaching the cubic upper bound](persist.png)

## A calculation we can use now

Imagine the pulse fits inside a tenth of the longest wait. Four independently shifted pulses rarely still overlap. Given where the first one landed, the other three all have to line up with it. That suggests a factor of one tenth three times. The proof gives this **cubic upper bound** even for unknown channels, using a bound on the frequency density or a translating time gate. It also tells us how to allow some of the pulse outside the gate.

For the spectral density specified in the experiment, the chance of a plus reading is at most **50.05%**. The comparison with sharp frequencies gives **50.538%**. Double the window and the allowed excess for the bounded density falls eightfold. A family of waves in many narrow bands approaches the bound. The number of bands costs spectral range in this construction.

The left graph uses a fixed traveling band. The dashed limit applies to that band. The stored and mixed comparisons contain sharp lines and need not obey it. A very narrow continuous band can look just as persistent on this plot if the limit on density is dropped.

## The simpler experiment

If the question is just whether the pulse leaves a location, put a gate there and check again later. The four-copy circuit earns its cost only for the stronger question about two **connected** frequency differences. Neither experiment derives a universal energy for a count. A cavity can have discrete frequencies even in classical wave theory. The missing step is to explain why a particular measurement takes one specific amount of action and leaves a lasting record.
