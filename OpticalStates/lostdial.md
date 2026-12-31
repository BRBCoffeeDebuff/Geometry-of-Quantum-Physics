# 47U · Can we beat loss with a more energetic needle?

[Proof](lostdial-proof.md) · [Checks](lostdial-check.md) · [Sources](lostdial-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

A receiver has a carefully prepared wave. The signal shifts it. Before the receiver can read it, a beam splitter sends half the power out of reach. Can an enormous initial wave, even one entangled with a second wave kept safe, restore a perfect reading?

**No.** For neighbors two position divisions apart, the best error approaches **3.51%** when there are only two equally likely labels. If the instrument has to work on every integer step, its worst error approaches **7.50%**. No finite preparation reaches even these limits. These are single-use predictions for a specified optical loss, with no restriction on the final quantum measurement.

![A protected partner improves the reading toward a nonzero error floor. Finite groups of neighboring labels have easier ends.](lostdial.png)

## Move the signal to the other input

Here is the short reason. Imagine two experiments.

1. Move the needle, then mix its wave with vacuum at the beam splitter.
2. Leave the needle alone. Shine a small light pulse into the other input instead. Choose its strength to give the same change at the output we can see.

Even a receiver comparing the result with a protected partner gets exactly the same joint state. So the receiver cannot do better than a person handed the small light pulse itself. The two possibilities for that pulse overlap. More energy in the needle cannot remove that overlap.

There is also a way to approach the limit. Prepare correlated waves, mix the surviving wave with its partner at a calibrated setting and read out the small pulse that emerges. Making the match closer costs more energy. With 16 excitations in each wave on average, the example gives about 3.94% binary error. The protected partner and its final coherent measurement are real additional resources.

## The role of the boundary

If the other output is available, we can reverse the mixer. Then [the finite-energy ruler](foldedruler.md) works again. The information accessible at a given surface depends on which modes actually cross it. The same underlying wave evolution allows completely different conclusions about what the receiver can know.

In conventional quantum optics the short binary calculation is just the coherent pulse overlap and the optimal two-state error formula. The [circle calculation](lostdial-proof.md) supplies the corresponding answer for every step of a ruler. The next question is how this relates to the geometry of a full light history when different frequencies suffer different losses.
