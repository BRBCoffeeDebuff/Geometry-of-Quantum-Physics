# Could one saved reading answer either detector setting?

[Proof](sixclock-proof.md) · [Checks](sixclock-check.md) · [Literature and protocol](sixclock-protocol.md)

Mark six positions on a dial, like the even hours of a clock. Make a wave with three components in the proportions $3,\sqrt6,1$. Choose a position at random. An independent switch sets the detector to the blue or orange triangle. It has to report one of the three corners before anyone reveals which diameter contained the input. The closer end of the diameter is its guess.

![A blue and an orange triangle on the same six-point dial, with a comparison of expected errors at varying efficiencies](sixclock.png)

Two receivers have different options. One can let the three waves interfere according to the switch setting. The other can make any one fixed measurement, save its entire classical output, then calculate what to report when it learns the setting.

| Receiver | Smallest ideal error |
|---|---:|
| Separate measurements selected by the switch | 9.18% |
| Any common earlier reading of this signal | 14.64% |

The difference is the length of a chord. With one earlier record, the two reports must share the same evidence. Each one points to a corner of its triangle. The two scoring arrows can combine to at most $\sqrt3$ where choosing the measurement separately gives two units. Even an unlimited classical file cannot make that chord longer.

The word “measurement” matters here. The bound assumes the standard measurement rule on a trusted three-mode input. A classical source sending its exact dial position as extra information could beat both scores. Nothing in this calculation requires a message from the future. It shows why keeping a wave available for later interference can be more useful than putting one measurement result into a file.
