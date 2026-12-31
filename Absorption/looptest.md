# 30U · A memory can tell which way time goes

[Research record](README.md) · [Prior mathematics and design](looptest-protocol.md) · [Proof](looptest-proof.md)

Imagine two marks, one made now and one made later. Turn the first dial to set the chance of the first mark. Three times out of four the second reader copies it. Otherwise the second reader uses its own dial. The early dial affects the late mark. The late dial has no effect on the early mark. An ordinary memory can do this.

Now try to obtain those same readings by **one minimum over the entire history**. Allow arbitrary costs for the possible pairs of marks. They can depend on hidden variables, stored waves and complicated geometry. Give the first mark a discount set by the first dial and the later mark a discount set by the second dial. Let those two discounts be the only way the dials enter.

**No choice of the hidden costs can reproduce this memory across all settings.** This time the calculation allows a separate random cost for every possible pair. It even allows ties. The restriction comes from making both reports the quantities that earn the discounts in one optimization.

## A square you can check

![A square of control values and a comparison of the mean score at different resolutions. A memory device clears the zero ceiling when the steps are small enough.](looptest.png)

Imagine walking counterclockwise around a square. Each side takes five steps. At the start of an arrow, read the mark controlled by the dial about to change. Score a point for a mark when that dial increases, subtract a point for a mark when it decreases, and score zero for a blank. In a real test choose just one arrow at random per fresh trial.

Why can a single minimum never earn a positive average? Keep whatever history won at the start of an arrow. Its savings on that step cannot exceed the improvement available if we are allowed to choose again at the end. All those improvements, including negative ones, add to zero around a closed loop. We end with the same set of costs we started with.

For the memory above, the expected scores on the bottom, right, top and left sides average **+.40, +.85, −.60 and −.15** respectively. That gives **+.125** per trial. Every test comparing just two settings by going out and back would miss this failure. Even using only the four corners misses it.

## The physical distinction

A single image on a surface can summarize an entire sequence. A reader using that image to calculate both marks faces the bound **if** each dial merely rewards its own displayed mark in one global choice. A physical memory instead changes what is available later. Writing first and reading later is enough to obtain the predicted positive score. The classical and quantum calculations agree in this example.

[The argument](looptest-proof.md) is an application of an established principle called cyclic monotonicity. It gives a useful restriction on a class of geometric explanations. It does not exclude all actions, all holographic descriptions or all future boundary conditions. A phase plate that changes the entire optical field need not be a discount on a recorded bit. And if the displayed mark gets changed after the optimization, it may no longer be the quantity optimized. These are real changes in the physical model.

**Decision.** Keep the square as a quick consistency check on any proposed history cost. Prefer an explicit account of what gets written into a surface and what changes on the next interaction. We have supplied the controls, the probability rule in the comparison and the meaning of a mark. This calculation does not derive an elementary action payment.
