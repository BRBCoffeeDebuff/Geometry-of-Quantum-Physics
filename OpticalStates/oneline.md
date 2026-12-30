# 47R · One dividing line is enough when we can choose the wave

[Proof](oneline-proof.md) · [Checks](oneline-check.md) · [Prior work](oneline-protocol.md)

Which sign moved the needle? Color the dial red where you would say left, blue where you would say right. You are free to put as many stripes on it as you want. You can also choose the starting wave, subject to the energy limit. Can stripes ever beat a dial split down the middle?

**No, under the stated conditions.** There is a best wave and one dividing line suffices. For equally likely opposite shifts, a single position reading and independent normal blur, this holds at every mean preparation budget. The same conclusion holds with a perfect reader. The [wave shaped by the local chance of error](softmeter.md) already solves this more general problem. At the worked budget that leaves about 31 errors in ten thousand starts.

![Comparing alternative decision rules on the left, and four alternating densities from a compulsory two-peak preparation on the right](oneline.png)

## Why the tempting shortcut fails

If we must start with two particular peaks, extra dividing lines can be invaluable. Place the peaks two divisions left and right. Shift both by one. The four likely readings are now at $-3,-1,1,3$. In order they mean left, right, left, right. At the specified blur three divisions between them give just **.134%** wrong. Every single cut gives at least **25%** wrong. This example uses a different budget and a compulsory wave.

So it would be a mistake to prove the result by saying a single threshold works best for each possible wave.

## Where geometry helps

Slide a window over the colored dial and keep track of the fraction colored blue, including the blur. Its rate of increase tells us exactly how much better the decision is than a random guess at that starting point. On a plain two-color dial we can make a scale that reads out the same fraction. As we slide the striped dial, the corresponding point on the plain scale can reverse direction, but it can **never move faster** than the window.

That speed limit alone is insufficient. A return trip could visit a useful region twice. The [proof](oneline-proof.md) uses the energy paid for shaping the wave to bound the total benefit of all such trips, including an unlimited number of stripes. We compare the cheapest waves on each side and show that joining them cannot save energy. The argument is longer than the standard formula for deciding between two given intensity curves. Its payoff is that it eliminates the search through all possible dials.

This geometry is a coordinate on **decision probabilities**. It assumes a position record already exists. It gives no speed of travel through spacetime and no new law of detector clicks.
