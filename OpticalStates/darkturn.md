# What a very small turn reveals

[49J · Research plan](../RESEARCH_PLAN.md) · [Proof](darkturn-proof.md) · [Experimental cost](darkturn-check.md)

Set three phase dials to $60^\circ,-60^\circ,0^\circ$. For the [specified three-output source](phaseprice.md) the pattern of three minus signs disappears. Move the first dial a little forward. On a fresh batch, move only the second dial the same distance backward. Then try both changes together.

For a change of 0.1 radians, each single move gives about **195 triples per million launches** with perfect registration. Moving both gives about **247**. Why is the total so much lower than 390?

In an explanation with private independent readers given shared instructions, each instruction must block that pattern somewhere at the starting point. Turning one dial can unblock it. To reduce the sum so much on the combined move, a second reader has to change its odds substantially on the same instructions. Square roots of probabilities give a way to measure how fast that must happen.

![Adding the two separate rates overestimates the joint rate. The lower bound on local response speed keeps growing for the ideal source alone.](darkturn.png)

At 0.1 radians the local explanation needs at least 1.93 times the highest angular sensitivity of a single qubit, rounded to two decimals. At 0.001 radians it needs over 20 times as much. No fixed finite speed works for all sufficiently small turns. The quantum prediction uses smooth joint amplitudes throughout.

There is a catch. Replacing two in a million preparations by uniform noise gives a tiny positive rate in the dark. The rising lower bound then levels off near 8.5. A local model actually reproduces that whole noisy scan in [49H](neardark.md). And a different local model for each turn can match these five measurements alone. The result tests how sharply conditional probabilities change. It cannot turn a rare triple into a demonstration of nonlocality.
