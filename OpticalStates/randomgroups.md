# How to separate two neighboring receivers

[Plan](../RESEARCH_PLAN.md) · [Prior work](randomgroups-protocol.md) · [Proof](randomgroups-proof.md) · [Checks](randomgroups-check.md)

Our last instrument gave each receiver a distinct angle on a quarter circle. With many receivers the angles get crowded. Putting equal parts of the energy on two neighbors gives almost the same phase as putting it all on the intended receiver. In [one example with 49 receivers](phasewitness.md) a fifth of the energy went astray and we would see only about four failures per billion.

**Draw a different dividing line each time.** Give every receiver an on or off switch. Choose two input paths, put their receivers on opposite sides and divide the others randomly. Check that light comes back correctly, with one side delayed, the other side delayed, or neither. Sometimes send one input, sometimes a coherent combination of both. Read one pass or failure. No extra clock arm or entangled partner is needed.

![The neighbor split becomes easy to detect. The worst-case promises are far weaker.](randomgroups.png)

The same example now gives **about 107 failures per 10,000 launches** with balanced groups. Even singling out one receiver at random and putting all the others on the opposite side works. The amount of energy on the wrong side averages just over half the misplaced amount in either design. This remains true as the number of receivers grows. The probability of detecting it can differ because a probability depends nonlinearly on a phase.

## Does this settle where the energy went?

Only under the model assumptions. We need a known average energy limit, a control that preserves the total during storage, and a decoder that cannot learn which switch we chose by some other route. A decoder given that information can fabricate the correct phases without storing anything on the named receivers.

The [925-launch proposal](randomgroups-check.md) tests this particular split. The bound against all such errors is too small at our assumed calibration precision. If we can build the [separate clock](phasewitness.md) and turn it on at just the intended receiver, the general guarantee improves. That is a simpler experiment to analyze and a more demanding physical interaction to supply.

This study closes a question about **checking** a prepared deposit. The harder question remains. What dynamics would make the deposit happen in the first place?
