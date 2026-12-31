# 45Y · Why the middle term fades at a different rate

[Plan](../RESEARCH_PLAN.md) · [Prior results and question](twodimmers-protocol.md) · [Proof](twodimmers-proof.md) · [Controls](twodimmers-check.md)

Put a dimmer in one of two paths. It lets a third of the power through. Repeat on the same path. Now only a ninth passes there. How much of the interference survives when the paths meet? Ordinary optics gives **one third**. Each dimmer multiplies amplitude by $1/\sqrt3$, and interference contains one amplitude from each path.

Here is a second way to see the square root. Imagine we know how to check whether a preparation has returned. Suppose return probabilities are dot products of real vectors, with a unit vector for each pure preparation. Suppose too that the dimmer is reciprocal for those checks and can be undone, apart from uniform loss, by dimming the opposite path. Those are strong assumptions, but we need just one dimmer strength.

With a balanced input the chance of getting through one filter is $1/2+1/6=2/3$. Reciprocity lets us bend a two-pass return calculation in half. Both copies of the input now go once through the same dimmer. The two surviving preparations match perfectly, so the joint return is $(2/3)^2=4/9$. Repeat the reasoning for more passes. The square contains a constant part, a rapidly fading part and a cross term that fades at the intermediate rate. The [proof](twodimmers-proof.md) shows that the **state itself** must separate into these three parts. Repeated dimming even gives the two ideal shutters as limits.

![A return is the sum of three geometric sequences. Adding a phase changes the return through the same path while leaving total power and the opposite-path return fixed.](twodimmers.png)

The surprise is how easy it is to fool half of this test. Let each dimmer add a phase of $\pi/4$. Put one on each path and the phases agree. The original wave comes back with a third of its power, exactly as before. Put both on the same path and the return drops from $4/9$ to $5/18$ with **no change of transmitted power**. The device has lost reciprocity for our particular preparation and verification tests. This is a familiar possibility in quantum measurement theory.

There is real progress in connecting assumptions. [The earlier record argument](branchreturn.md) assumed perfect shutters that kept each branch pure. Now that follows from a partially transmitting operation. The amplitude calculation in ordinary optics is still shorter. We have yet to derive the return geometry from the time history of light or explain how a final click is selected.
