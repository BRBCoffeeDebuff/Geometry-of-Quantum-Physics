# 55P · Why turn one arm backwards?

[Proof](steporder-proof.md) · [Checks](steporder-check.md) · [Literature and protocol](steporder-protocol.md)

If three controls can interact, marking the first arm might change how the next arm behaves. We want to learn about three long marks from much shorter tests. Can we run the tests in whatever order is convenient?

**Order matters. So does the direction of a turn.** One simulated instrument looks perfect when tested from left to right. Change the order of the final marks and its error can reach 42%. A second instrument passes every forward pair test in either order. On 35% of full trials it gives the wrong number of marks. Run the first control backwards and it gives itself away.

![Errors hidden when some short trials are omitted](steporder.png)

## An experiment with two short checks

1. Split a control wave among six possible steps and a reference. There are three arms, each with two directions. Recombine and check one port that should go dark.
2. On fresh launches mark two different arms with two small separate probes. Choose their order and the direction of the first step at random. Look for two minus signs.
3. On held-out launches mark all three arms in a specified order. Each is now turned three times. Count the minus signs.

If the two error rates in the first two checks vanish, exactly one minus appears in the last test. The short steps must work like separate rotations on the part of the wave reached from this input. This explains why the controls can be treated independently here even though they might interact on other inputs.

The difficulty is precision. Even a run of ten million perfect checks of each kind still leaves a conservative bound of about 7% for the final error. The reference and all probe operations must be reliable. Ordinary controlled quantum dynamics gives this result directly. A mark is a probe reading. Its presence says nothing yet about how much energy changed hands.
