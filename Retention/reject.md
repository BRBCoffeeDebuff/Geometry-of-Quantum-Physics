# 31T · A two-tick test of how early light can arrive

[Research record](README.md) · [Proof and measurement design](reject-proof.md) · [Prior work](reject-protocol.md)

Imagine a box with a green exit and a blue exit. Watch only the blue exit. Can you learn how quickly a single short flash could emerge from the green one?

Try a pair of pulses with **four fifths of the energy in the first pulse** and one fifth in the second. Keep their wave crests aligned. In this example 40% of the total comes out blue in the first tick, and another 40% in the second.

There is room for just 20% of the total to have come out green immediately. The second pulse arrives too late to influence that first reading. So the first pulse could have sent at most **20 ÷ 80 = 25%** of its own energy straight through. In a linear device the same limit holds for a single flash.

![Three different networks agree on all early blue measurements. Their first green readings are 25%, 9% and zero.](reject.png)

## Can the limit actually happen?

Yes. Build two equal mixers with a one-tick delay on the returning wave between them. Each mixer immediately passes half the arriving energy. Half of a half comes straight through. With the right sign and size of the second pulse, it cancels the echo on the green side and clears the box.

Now put a third mixer inside. It passes just 36% on first encounter. The first green reading drops to **9%**. Its backward wave still has two ticks to travel before it can reach the observer, so **every blue experiment through tick two gives the same readings**. You could also add a delay to the green exit. That preserves even the entire blue record and moves the first green reading to zero.

## How geometry enters

Think of the energy that hasn't come out blue as the squared length of an arrow. Keeping the first pulse fixed, change every later pulse. Find the combination that makes the arrow shortest. The first green reading must fit in that much space. A theorem from signal processing tells us how to find that distance. We give a [direct construction](reject-proof.md) for a passive device that attains it with the same measured blue records.

The minimization is something the experimenter does. The third mixer shows precisely why making it a law of motion would lead us astray.

## The measurement

Use two preparations in random order. Count blue exits through tick two for the pair. Count first-tick green exits for single flashes. Include all launches. A classical energy meter measures the same two fractions as an ideal single-photon experiment predicts across many trials. This test uses one disjoint pair of exits, a clock and a known input ratio. It needs neither a scan over colors nor a model of what happens after the gate closes. The [earlier 80/20 study](pairs.md) used equal pulses, two phases and total transmission. Its numerical limit belongs to a different preparation.

No experiment has been performed here. The calculation gives a consistency check and an attainable upper limit. It does not explain why one photon produces one record.
