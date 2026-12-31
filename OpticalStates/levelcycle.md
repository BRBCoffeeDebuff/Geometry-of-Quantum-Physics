# 54P · Two moves for a two-thirds receipt

[Proof](levelcycle-proof.md) · [Checks](levelcycle-check.md) · [Literature and protocol](levelcycle-protocol.md)

Use a travelling photon worth three ticks. Start every launch by adding two ticks at the source. If no photon leaves, the source reserve goes up two. If one does, the reserve goes down one. The receiver makes the opposite change to its reserve while setting aside two ticks.

![Two upward and downward moves on a seven-level source and a phase-sensitive check of the reserve and message](levelcycle.png)

The numbers on the arrows give probabilities in eighteenths. At every level exactly as much weight comes in as goes out. At level 2, for instance, one part arrives from 0 and three from 3. Two parts leave in each direction. The count balances everywhere.

But balanced energy accounts alone fail to protect an unknown message. **Changing just one relative sign spoils exact recovery, without moving any of the arrows.** A correct assignment of the amplitudes lets the two stations deliver one unknown qubit and restore their entire shared state each time.

Compared with [the first two-thirds design](thirds.md), the number of optical modes drops from 15 to 3 and the paired labels from 18 to 12. The reserve needs six ticks instead of five. Both are engineered quantum examples. Neither derives why nature should supply one particular packet size.
