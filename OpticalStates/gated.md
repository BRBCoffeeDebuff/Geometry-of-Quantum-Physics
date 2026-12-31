# 37X · Four sides of a square

[Short research guide](chain.md) · [Prior work](gated-protocol.md) · [Proof](gated-proof.md) · [Checks](gated-check.md)

**A simple signed-area meter can keep up with a wave.** Use one signal to move a pen horizontally and a second to move it vertically. Each step contributes the signed area of the thin triangle it makes with the starting point. Keep the running total. When the pen returns home, you have exactly the oriented term in the optical comparison, with the sign fixed by the order of the axes.

Why doesn't this solve the [timing problem](deadline.md)? Those triangles can be negative. Their sum can get enormous on the way to zero. The meter retains where the pen was relative to its distant starting point. The distance between complete wave histories does not control that intermediate position.

![A short-gate reading grows as the input duration increases. A rectangle shows why resetting the origin loses the area.](gated.png)

**Try measuring each side separately.** Draw a unit square by moving right, up, left and down. Stop for a long time between moves. If you reset the origin just before each move, every side is a straight line out from its new origin. It sweeps out zero area. The whole path encloses one. Remembering the earlier displacements restores exactly the missing part.

There is a more general reason. A very slow motion can shift the pen a fixed distance across a short observation window and back much later for arbitrarily little action. Any local reading stable under small changes of action has to ignore such a constant shift. With pauses longer than the window, an additive collection of these readings cannot distinguish how the two directions combine to form the square. The [argument](gated-proof.md) even allows nonlinear readings.

## What survives

* A running position and triangle sum compute the full signed area with a few real numbers. A fixed reference, long memory and potentially large intermediate values are part of the price.
* A locally averaged reference gives stable short readings. To combine them correctly one must carry information between intervals.
* Another option is the [collection of fading memories](mixer.md) with an explicit gain correction. It provides stable additive readings but includes arbitrarily long memory times.

The shortest conventional optical calculation for the full phase uses the very same area integral. These observations help us decide what a phase meter has to remember. They do not explain how nature sets the action scale or how a signed record becomes a positive, irreversible detector event.
