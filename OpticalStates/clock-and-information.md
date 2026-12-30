# What would a geometric detector have to remember?

[Plan and status](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous question about amounts](angles-and-amounts.md) · [Reproduce Notes 44J–44R](README.md#replay)

**We can calculate how much a classical stand-in for a qubit would have to remember. We cannot yet derive the qubit law by asking it to remember as little as possible.** The difference is easiest to see by turning a dial.

## Three experiments with one wave

Take a pulse with an early and a late component. Compare its two time histories on a common clock. Under the [frequency and normalization conditions](../ActionScale/boundary-proof.md), the accumulated difference of the waveforms supplies boundary values for a surface. The surface of least integrated squared slope gives a distance squared in action units. This is a useful boundary reconstruction. It does not identify the travel time of a particle. Its interior coordinate controls smoothing, and the experiment has yet to identify any matter or physical storage there.

Send 70% of the pulse down one arm and the rest down another. A clock that feels a fixed amount each time can give the same reading on every launch. Reverse the sign in the first arm and undo the splitter. The two contributions to the returning wave now add to $.30-.70=-.40$. The returning fraction is .16. No classical launch has returned entirely. Here the three readings are 1, .16 and 0. A proposed identification between clock coherence and an empty output fails even with a [bounded reversible clock](armclock.md). The earlier deduction of equal detector steps still requires the [extra physical premise](sameblank-proof.md).

## A question about a direction

Give a classical device the direction of a preparation. Later it will face an independently chosen yes-or-no analyzer. How much of that direction must its record remember to give the same probabilities as a qubit? The answer is an average reduction of uncertainty. A record can be continuous even when that reduction is only a few bits.

Imagine drawing one arrow at random in the forward hemisphere, favoring the center in proportion to the cosine of its distance from the pole. Answer yes if the arrow lies on the side facing the analyzer. This [known model](bias-protocol.md) gives the exact ordinary probabilities. The repository's proposed lower bound says it uses the least possible information even among very different classical schemes. A single geometrical inequality does much of the work. Rearranging the most probable preparations into nested caps around a common pole makes them as useful as possible to a yes region of given area. A second inequality charges for concentrating probability there.

| Question | Result under the stated assumptions |
|---|---|
| [Could a uniformly sampled dial suffice?](region.md) | A 60° turn loses one third instead of one quarter. Weighting the starts by a cosine repairs the whole curve. |
| [How much classical information is required?](bias-proof.md) | 1.208801 bits on a circle and 1.278652 bits on a sphere. Both values have antecedents. The lower-bound proof needs independent scrutiny. |
| [Does the optimal geometry follow?](lean-proof.md) | For the ideal response table, equality forces the hemisphere decision and cosine posterior up to null sets and irrelevant additional data. |
| [Does noise change it?](contrastcost-proof.md) | At 95% isotropic visibility the sphere requires 1.072465 bits. The best preparation spreads smoothly across both sides. |
| [Do finite settings suffice?](fewaxes.md) | 128 directions on each side already exclude one bit in this model. A 2,048-direction grid gives more than 1.261 bits. |
| [Can it be sent?](sendbits.md) | For independent qubits, separate questions and unlimited shared randomness, the same number is a limiting average bit rate. A simple exact search takes $4^n$ proposals on average for $n$ ideal qubits. |
| [Does minimization derive the probabilities?](endbands.md) | No. Even a locally exact, cheaper rule gives 70.41% at a held-out 60° angle where a qubit gives 75%. |
| [What about two laboratories?](oneside.md) | A classical factored model reproducing a singlet with dependence on one uniformly chosen setting needs .278652 bits of that dependence. This relaxes measurement independence. |

## Why the cheapest explanation goes wrong

A small turn tests only the rim of the hemisphere. Match all responses within 15° of either end, then spread the remaining arrows evenly in the interior. Every calibrated test still passes, at lower information cost. The [one-angle test](endbands-check.md) separates the two specific predictions with 10,000 independent trials under an explicit error budget. A calibrated polarization experiment already has the familiar squared-overlap prediction. The calculation identifies a bad principle for deriving it.

The [triangle proof](localangle.md) offers a clue. If the distances inferred from three probabilities fit together, and small steps cannot stretch, a trip to the opposite setting has to use its full length. This forces each intermediate probability. The cheaper arrow distribution breaks that consistency condition. Why should a real apparatus enforce it?

## What the comparison establishes

A conventional prediction takes a two-coordinate direction for a pure state, another for a chosen analyzer, and one squared overlap. The classical simulation adds a hidden direction, a preparation distribution and an answer rule. The optimality argument derives the latter geometry **given** the full table. No new material parameters are fitted in the ideal comparison. Imperfect visibility introduces one independently calibrated contrast. A shared simulation list, unlimited search time and the statistical dependence in the two-laboratory example are additional resources in their respective models.

The temporal distance compares fields. The information cost compares probability distributions. The first can be measured in units of action and the second in bits. No conversion between them has been derived. A bound on a classical simulation supplies no gravitational entropy law, Planck scale or evidence for an extra time direction. All reported checks are mathematical or simulated.

**Next step.** Test whether minimizing the energy of a surface with the measured contrast on its rim supplies the missing angular consistency. Compare the result with a signed phase description and identify what additional data it imports. [The current assignment](../RESEARCH_PLAN.md) starts with the literature screen.
