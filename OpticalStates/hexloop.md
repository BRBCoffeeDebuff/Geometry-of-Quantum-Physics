# Three lamps make a hexagon

[Proof](hexloop-proof.md) · [Checks](hexloop-check.md) · [Literature and protocol](hexloop-protocol.md)

Put three lamps labeled A, B and C on the receiver. Repeat preparations often enough to estimate which lamps can light at each dial setting. Compare opposite directions. For a perfect later answer, the two sets of possible lamps must never overlap.

Imagine the first direction lights A or B. Its opposite must light C every time. The only way to change the opposite lamp is for the first direction to settle on just one. Trace the switches. The two readings together travel around a **hexagon**.

![Perfect and noisy probability differences and the cost lost when the lamps overlap](hexloop.png)

Each label at a corner names the two deterministic lamps for opposite inputs. A full circuit costs at least **9/8** in mean squared state change per radian, compared with [one for four lamps](raydial.md). Going around faster on some sides only raises that cost.

The smaller orange hexagon is a counterexample to a stronger claim. Add an occasional random lamp. The probability difference still goes around once, but the possibility of a mistaken answer returns and the cost can shrink almost to zero. The integer winding has observable meaning. It does not fix the amount of action a lamp receives.
