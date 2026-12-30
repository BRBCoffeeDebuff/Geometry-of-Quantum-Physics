# How far can a surface take us from a wave to one mark?

[Research plan](../RESEARCH_PLAN.md) · [One pulse from source to detector](../ONE_PULSE.md) · [Previous guide](what-one-lamp-means.md) · [Evidence and replay](#evidence-and-replay)

**A minimum can explain why an ideal machine adds waves linearly. We can then calculate where the power goes. The step from power to one permanent detector event remains open.**

## Try the explanation on two real arrows

Take two perpendicular arrows of length one. Let the first be the starting point, the second the point a quarter of a turn later. Move in a circle between them and watch the arrow coming out of the machine.

Imagine tracing the output arrow around the rim of a drum. Fill in each of its coordinates the way a stretched membrane settles with its edge held in place. Add up the squared slopes of the membranes. More rapid turns generally cost more. This is the same mathematical operation that [measures action from the time history of light](../ActionScale/boundary.md). Here the rim records the settings of a machine. The cost is dimensionless.

Will the cheapest machine simply produce a constant? Yes. To rule that out, require the output vectors to balance to zero over all input directions. Also require each output to have length one.

Now try **every** oriented input circle through the origin with uniform weight. The least possible average cost is one, provided there is room for a length-preserving map. A machine attaining that price has to add real waves linearly and preserve their lengths. The argument uses [the distribution of frequencies seen around a circle](realcircles-proof.md). Each nonlinear pattern has an average price higher than one. This derivation does not start with complex amplitudes.

## Where the 70 and 30 come from

Use a real input $x=a+b$ with perpendicular pieces of lengths $\sqrt{0.7}$ and $\sqrt{0.3}$. Reverse either piece with a controlled switch. Combine the four settings with equal weights, once sorting for a change of sign at the first switch, once for a change at the second.

For a linear machine $F$, the two sorted waves are just $F(a)$ and $F(b)$. Sorting for neither or both gives zero. Their powers are 70% and 30% because the lengths were preserved. A conventional linear network gives this immediately. The surface tells us when we can infer linearity without specifying the internal program.

To predict the probabilities of **one observed event**, we still use the conventional quantum rule for measuring the switch probes. To predict joule seconds deposited, we need a physical coupling and a source. A sign read by a reversible switch can be erased. A permanent detector record involves a further process.

## The experiment that caught the main failure

What if the cost is only a little above the minimum? A machine can form all pairwise products of input coordinates, remove the mean and normalize the result. Reversing every input leaves its output alone. It produces only even numbers of marks, so the one-mark prediction fails every time. At 256 real input coordinates its cost exceeds one by just **0.39%**.

![One quadratic response approaches the minimum yet always gives a wrong count](realcircles.png)

A shorter check is to compare three output arrows. On a random input circle move forward and backward the same random angle from the starting point. Add the two outputs and subtract twice the cosine of the angle times the starting output. Direct one quarter of this amplitude to an inspection port. If the response is linear the port stays dark. The quadratic example gives about 31% there in 256 dimensions. The wrong-count rate for new uniformly random inputs is bounded by 16 times the port rate, with a [better constant in any fixed dimension](realcircles-proof.md). The same sign settings must always prepare the same waves. A particular input can behave much worse than the average.

For a small demonstration use three real inputs. A quadratic response then puts 28.125% at the inspection port and the linear prediction is zero. [Twenty ideal single-excitation trials](realcircles-check.md) would already offer a useful comparison. An ordinary calibrated wave and intensity meter also distinguish the two responses. This comparison tests machines. We have no laboratory result or prediction that conflicts with quantum mechanics.

## Where the other nine studies fit

| Question | What survives a direct challenge? |
|---|---|
| Could just one definite route carry a later choice of phase pattern? | [55K](lateword.md) gives at most one success in three if only that route carries information. A wave on all arms can succeed every time. A separate sensitive signal on a weak arm changes the comparison. |
| Can a task select a unit of phase response? | [55L](threephases.md), [55M](oneorder.md) and [55N](allstates.md) connect three distinguishable patterns with a mark test. Controlling hidden motion is essential. A device passes the patterns and fails the count on 37.3% of trials when only its average rate over the nine settings is limited. |
| Can we check the controls directly? | [55O](smallturns.md) and [55P](steporder.md) use short reversible steps. A device that interacts only on certain input states passes every forward pair test and gives 35% error on the final count. Reversing one step exposes it. |
| Do we know the intervening history? | [55Q](randomdial.md) uses random durations and the rule that equal time increments act alike. A clock with six positions overlooks six extra turns. [55R](twogroups.md) checks the response on the dial without a time law by comparing two randomly selected groups. |
| Where does the quarter-turn come from? | [55S](signeddisk.md) starts with real outputs and given phase dials. Minimizing a disk cost while sometimes idling the dials selects perpendicular circles. Their common quarter-turn acts like multiplication by $i$ on that family. Moving every dial every time allows a two-mark wave at the same price. |

## What remains to discover

The [all-circle result](realcircles.md) fixes real linearity under its assumptions and leaves **which circles represent phase** open. In four real dimensions we can change the direction of rotation in one of two planes. Each rule squares to a sign reversal. They assign different physical rays to the same real vectors. One proposed comparison gives certainty for the first choice and zero for the second.

The next step is to ask which operational comparisons between preparations and mixers force agreement about that plane, and to check the prediction on an unused path. Simply naming a complex coordinate pair would insert the missing relation.

For the wider project, three questions remain separate.

1. **What does the boundary describe?** A signed history determines a harmonic interior. Its depth is a smoothing coordinate. A physical storage surface, an extra direction of time or a shortest route chosen by light would each require further evidence. [Keeping only one winning route](../TemporalPaths/minimum.md) already fails an interference test.
2. **Which explanation is shorter?** For a known linear device the standard amplitude calculation wins. The surface approach can derive the linear rule from three strong conditions on a real response, unit norm, centering and a global minimum. It also requires access to all input circles and coherent control for the mark test. No experiment here establishes the minimum as a law of nature.
3. **What is still missing end to end?** Neither an ideal one-mark condition nor a harmonic cost fixes a universal action scale, an individual record, the physics of reset or the composition of separated systems. The extension to matter and interacting fields remains a [separate test of the same principles](../RESEARCH_PLAN.md#extend-the-same-rules-beyond-light).

## Evidence and replay

The [cumulative record](README.md) links the search, protocol, proof, checks, data and illustration for each question. Notes 55K–55T start from 9178eaa253fa9ddf0e443e0cc131480bf22326af. Their contributions are conditional results, negative controls and experimental proposals. No claim of priority follows from the literature searches.

Run the [isolated verifier](verify_greatcircles.py) from the repository root in the [pinned environment](README.md#replay).

~~~sh
python3 -B OpticalStates/verify_greatcircles.py
~~~

Ten tables and ten figures reproduced byte for byte. Deterministic checks and simulated devices have no independent experimental weight.
