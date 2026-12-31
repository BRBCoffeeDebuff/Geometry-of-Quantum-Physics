# 26S · A square that tests the probability rule

[Research record](README.md) · [Literature and test plan](square-protocol.md) · [Technical proof](square-proof.md) · [What a complete record means](chords.md)

Place four marks on a ball so they form a square. Choose one of its diagonals. Toss a private fair coin and use it to select one end. Feed the corresponding wave into the same detector each time. Repeat with the other diagonal. **Should the detector be able to tell the two recipes apart?**

For light in two paths, each mark specifies an intensity imbalance and a relative phase. Both diagonals have the same midpoint, so both recipes have the same average imbalance and the same average interference components. The usual quantum rule predicts identical statistics. In symbols, a detector event has probability $a+b\cdot u$ at the mark $u$. The average depends only on the midpoint. The same observation applies to a classical device with that response.

Now turn the question around. Suppose every time we rotate this one square, the two recipes still give the same statistics. Can we recover the rule? **Yes for almost every choice of square height, subject to the assumptions below.** And the most symmetrical-looking choice can fail.

![Four marks and two diagonals on the preparation sphere, sensitivity as the square moves, and a nonlinear control invisible at one height](square.png)

## Where to put the marks

Use the distance from the center of the unit ball to the plane of the square. Keep that distance fixed as the square rotates. The graph uses its **square** as the horizontal coordinate.

| Distance squared | What can slip through even with every rotation? |
|---|---|
| 0 | Any pattern that changes sign at the opposite point |
| 1/7 | A fourth-degree ripple |
| 1/3 | A fifth-degree ripple, related to a [known tetrahedron result](square-protocol.md#prior-results-and-limits-of-the-search) |
| About 0.235842 | Only the ordinary constant and linear terms |
| 1 | Both recipes use the very same point |

For a concrete failure, let $(x,y,z)$ be the two interference coordinates and the path imbalance. Add $\mathrm{Re}(x+iy)^5/4$ to the usual probability $(1+z)/2$ of A. This is a valid probability, exact for either path alone. Walk around the equator and it goes up and down five times. At squared height one third this extra pattern evades **every** rotation. Moving the square exposes it. The illustrated orientation gives about **64.24% versus 50.68%**, a gap of 13.57 percentage points. The synthetic counts and all settings appear [below](#how-to-try-to-break-it).

We chose a height by giving the hardest pattern a chance to hide. Normalize each pattern by how much it varies after removing the best ordinary fit. Then compare how much of that variation reappears in the squared difference of the two rates, averaged over random rotations. The best worst-case fraction is **0.30923888**, at distance **0.48563532**. That figure is a ratio of mean squares. It is neither a click probability nor a guarantee for one orientation. A different goal, such as maximizing just the fifth-degree example, can favor a different height.

## What has been explained?

On a sphere of pure preparations assume a fixed receiver, a measurable response, independent coin choices with no side channel and indistinguishability for both diagonals **in every orientation** at a good height. Every event probability must then be constant plus linear on the sphere. To see what that means for path A, pin it to one at the north pole and zero at the south. Any sideways slope would push the chance above one near the north pole. The only possibility is $(1+z)/2$. For a [complete record ending in the correct path](chords-proof.md#what-the-exact-result-buys), the same weights mix the two calibrated record distributions. An arbitrary receiver can still read phase if its terminal path is allowed to be inaccurate.

This replaces a range of separations and angles by one rigid shape. The number of adjustable shape parameters falls from two to zero once the square is specified. The continuum of rotations remains. The two real coordinates of a pure input, two calibrated pole laws, private randomness and existence of individual records remain. Ordinary quantum mechanics gives the forward prediction in one line. The longer converse shows which preparation comparisons carry its content. It has no new prediction for light moving in spacetime and does not derive an action unit.

## How to try to break it

Rotate a calibrated two-mode preparation with phase shifters and a tunable mixer. Keep the output test fixed. Set the square normal along the first interference axis. Use the endpoints $(h,\pm\sqrt{1-h^2},0)$ for one recipe and $(h,0,\pm\sqrt{1-h^2})$ for the other. Randomize the recipe and endpoint privately. Use an event fixed in advance, for instance a binary meter saying A. Log all outcomes, including failures, rather than dividing by successes. Verify the prepared coordinates independently by power and phase scans. Check the coin, total energy, polarization, timing and any recipe-dependent drift. This is a test of preparation and receiver consistency. It does not identify the physical cause of a failure.

The [toy simulation](square-counts.csv) uses 10,000 independent launches per recipe at each height. The primary difference was **14.31 ± 4.06 percentage points**. At squared height one third it was **−1.33 ± 4.06 points**. These intervals jointly cover both contrasts with at least 99% confidence under the stipulated error budget. The primary comparison fails ordinary equality for the toy rule. The control shows why seeing equality in even a beautiful arrangement can be uninformative. A finite set of successful rotations cannot certify a law at an untested point. [Calculation, tolerances and rejection rule](square-proof.md#reproduction-and-error-budget).

**Decision.** Use the square to ask a smaller physical question. Could one controllable entangled source actually generate these two private recipes without already assuming their probabilities? Keep the geometric result conditional until the source and its readout have been audited.
