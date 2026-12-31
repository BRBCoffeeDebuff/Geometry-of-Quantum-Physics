# How far can one classical globe explain a qubit?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-darkness-costs.md) · [Reproduce this chapter](#replay)

**Imagine a screen that catches light and keeps one random point.** Once it has done that, we remove the light. A scientist can now choose how to read the screen. Can the point answer every question that the original light could have answered?

For one familiar way of scattering the points, any test with two answers works perfectly. Three answers expose a loss. There is a precise sense in which this is the hardest case, even if we allow a thousand answers.

## What kind of surface?

The [time geometry](../ActionScale/boundary.md) starts with a whole wave history along an edge. Fill in a surface while keeping that history fixed. The smoothest filling, measured by integrated squared slope, gives a measure of action for the specified traveling wave. Mathematically, going deeper smooths the history. This gives a useful distance between signals. It neither requires a shorter physical route for light nor identifies that surface with a physical memory.

An optical hologram can retain relative phase. The screen we test here makes a different, much stronger assumption about what survives. It stores just one random direction before the analyzer is chosen. The globe represents possible states of two paths. Its poles can mean all the light on one path or the other. Moving around its equator changes relative phase at equal intensity. These are coordinates of a preparation.

## Try two lamps

Draw an arrow $x$ on the globe for the pure preparation. Shine a broad, parallel beam at the globe from that direction. Pick one impact point $u$ by sampling uniformly over the circular face seen from the beam. That makes the density highest at the facing pole and zero on the far side. A later reader facing direction $y$ reports yes if it sees the point.

By [the familiar Kochen–Specker construction](spherepair.md) the probability is $(1+x\cdot y)/2$. Parallel arrows give certainty. Perpendicular arrows give equal chances. In the conventional calculation that same number is the squared overlap of the two state vectors. The classical construction even matches the best quantum guess between any two pure inputs for every choice of prior odds.

## Try three lamps

Put three marks around the equator, equally spaced. For each launch, pick two distinct marks in order. Draw the arrow from the second tip to the first, move its tail to the center and normalize. There are six possible preparations. Give a flash at the unused mark one point, a flash at the second mark minus one and a flash at the first zero. The reader receives no preparation tag.

| Prediction with all six inputs equally likely | Mean score |
|---|---:|
| Best possible reader of this stored point | 0.25000 |
| Conventional ideal three-way analyzer | 0.28868 |
| 99% contrast and 99% independently valid launches | 0.27293 |
| 99% contrast and 95% independently valid launches | 0.22150 |

An invalid launch costs one point. No losses are discarded. In the quantum calculation the probability at mark $i$ is $(1+v x\cdot n_i)/3$ for unit direction $n_i$ and contrast $v$. The dot products for the chosen arrow are $\sqrt3/2,-\sqrt3/2,0$. Subtracting two rates gives $v\sqrt3/6$. The [six-input proof](sixtrine-proof.md) maximizes the rival score separately at each possible stored point, allowing any reader whatever. Dividing the two limits gives $\sqrt3/2$, or **86.60% contrast**.

![The six-input test and where the predicted score crosses the limit](sixtrine.png)

A [prospective test](sixtrine-check.md) uses 100,000 independent launches, with a rejection line near 0.26551 under its stated calibration allowance. That is a proposed test of the particular classical replacement, conditional on the preparation and information assumptions. No physical trial has been performed here. The higher score is already predicted by quantum mechanics.

## What if the analyzer has more lamps?

There is a simple rule for the triangle. Choose two marks uniformly and return the one closer to the stored point. This achieves the limiting contrast for every input. Choosing the nearest of all three misses individual rates even though the score can look right.

We tried to generalize by picking just two marks each time. [Three disks](threecircles.md) settle all three-output cases. The rule fails for [four equally spaced marks in space](fourcorners.md). There, choosing two labels first reaches only 81.65%. Looking at all four marks and choosing fairly between the best two reaches **95.98%**.

Here is the [general result](fourforces-proof.md). Every finite qubit analyzer can be read from the original point at **at least 86.60%** of its ideal directional contrast. Each lamp retains its original rate averaged over a uniform input. The triangle rules out a higher common guarantee. Some analyzers do better. [Two kinds of decisions](tworules.md) plus fixed answers suffice, with at most $4m-3$ recipes in a random mixture for $m$ lamps.

The key geometric step is useful on its own. Put weighted towns in space and find the meeting point minimizing total travel distance. Now project onto a random line and independently pick the best meeting point on that line. Double the average cost on the line to compensate for foreshortening. It is always at least $\sqrt3/2$ of the original minimum. An equilateral triangle with equal weights attains equality. The [translation from lamp scores](shadowmedian.md) and [four-direction argument](fourforces.md) explain why this is the same problem. These are project proofs open to independent scrutiny. We make no priority claim.

## Can a different surface get around this?

Yes, if it keeps enough information. For example, retaining the whole preparation arrow lets a reader calculate the conventional probabilities directly. For a continuous uniform input, storing that arrow exactly requires infinite mutual information.

If we insist on the smallest mutual information needed to answer every binary question, the answer changes. At perfect contrast even [one extra triangle](extrarecord.md) needs at least 0.00000174 extra bits on average above the binary minimum of about 1.27865 bits. At [imperfect contrast](blurredglobe.md), 90% binary contrast permits only 77.94% for the triangle at the information minimum. Matching both at 90% requires a strictly positive excess. Its size remains open. Mutual information measures statistical dependence and carries no automatic price in energy or action.

## What remains of the end-to-end idea?

| Step | What the geometry does | What still enters from outside |
|---|---|---|
| Signal | Compares two time histories by a minimum over fillings | Wave dynamics, boundary data and normalization |
| Two paths | Uses two real coordinates for a normalized pure state up to phase | Preparation of one excitation and the phase reference |
| Readout | One more random direction with two coordinates, then elementary comparisons | Illumination law, independent choice, target analyzer and a random recipe |
| Individual deposit | Neither the contrast nor the score fixes its size | A physical scale, a coupling and a persistent detector record |

The globe is a good drawing for binary statistics. For a general analyzer the conventional rate $a_i+v x\cdot b_i$ needs one dot product per label using the calibrated weights and directions. The globe needs those target parameters too, along with an extra distribution and decisions. It loses exactness for the triangle. We therefore keep it as a testable restriction on classical storage. It has not simplified the complete theory.

A decisive check on a proposed unification remains possible without a detector. Double the amplitude of the original wave while preserving its normalized direction. The quadratic surface cost quadruples, yet every directional answer above stays the same. A mechanism tying one answer to one fixed amount must break that scaling or explain the restriction on preparations. A holographic description that keeps the full wave still faces this question.

## Replay

Start from the repository root with the [pinned versions](README.md#replay). The [chapter verifier](verify_universalsphere.py) copies code to a disposable directory, runs Notes 57H–57P and compares ten tables and nine plots byte for byte. Each note links its literature screen, assumptions, proof and checks. The chapter starts at source cb8155f and the last calculation is in f16b21c on research/temporal-geometry.

~~~sh
python3 -B OpticalStates/verify_universalsphere.py
~~~

**Next question.** Can a handful of measurable averages replace the exact continuum of noisy settings in the information bound? Compare the necessary precision with the six-input test, then return to the missing physical action scale.
