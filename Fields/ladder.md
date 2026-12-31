# 26L · Can light splitting explain the ladder?

28 December 2026 UTC · [Research index](README.md) · [Literature and frozen tests](ladder-protocol.md) · [Proof and reproduction checks](ladder-proof.md)

**Under explicit assumptions, one calibrated splitter and a phase clock force the familiar sequence of levels 0, 1, 2, 3, … in the space of prepared waves.** We did not have to put a photon number operator or canonical position–momentum commutator into the calculation. The same argument fixes the Poisson weights of those levels.

This fills a gap in [Note 21](../TemporalPaths/action.md). A clock that returns after a full turn can skip levels. The splitter adds information about which states can coexist and how their amplitudes combine. We still assume the quantum geometry of pure states, its rule for probabilities, independent preparations and a lower bound on the clock generator. We have yet to explain the physical size of each action step or a single irreversible event.

![Two input arrows, imperfect winding tests and the resulting shift of weight from the fundamental to higher harmonics](ladder.png)

## Three families of preparations

Label a reproducible wave by one arrow $z$. Its length is a calibrated amplitude, its direction the phase. Zero is the vacuum reference. A common clock turns the arrow. A balanced splitter should give the sum and the difference of two input arrows, each divided by $\sqrt2$.

1. Put the wave in the first port and leave the other empty.
2. Exchange the ports.
3. Illuminate both ports equally, with the second wave ahead by $53.130102\ldots$ degrees. The exact rotation is $(3+4i)/5$.

Require the outputs to be independently prepared pure states with the prescribed labels, up to a common overall phase. This statement is about entire states. Power readings alone cannot verify it. Each rule applies to an entire family of amplitudes and phases. Three laboratory readings would be insufficient.

**Why that unusual angle?** The sum and difference point halfway between appropriate input directions. After accounting for the known split, the lengths furnish two scale factors, $4/\sqrt5$ and $2/\sqrt5$. Multiplying by these factors and their inverses reaches arbitrarily close to any positive scale. A continuous hidden rule for changing the phase as the wave gets dimmer must pass both comparisons. Only the ordinary linear dependence survives with a lower-bounded clock. The [proof](ladder-proof.md#3-the-additional-phase-ratio) makes this argument precise.

There is a shorter version if we know more about the weakest waves. Suppose the actual state vector has a real linear first-order response to the two components of the arrow near zero. One fixed splitter with only one illuminated port then suffices, even if unbalanced. Keep splitting until every output is faint enough to use the measured linear response. Their squared amplitude fractions add to one. Putting the overlaps back together gives the full rule. This version moves a substantial assumption into the weak-field limit.

## A worked example and a failure

Set the strength scale so the probability of returning to vacuum at unit intensity is $e^{-1}$, about 36.79%. The ordinary weights at levels 0, 1, 2 are then about 36.79%, 36.79% and 18.39%. The result is a sequence of weights for the phase clock. A physical energy measurement needs a separate calibration.

Now divert a quarter of the intensity into a hidden component that winds five times for every turn of the input. Both empty-input tests and every vacuum probability still pass. The first clock weight falls to **27.59%**. A four-point clock grid misses the change because a fivefold rotation looks like a single rotation at all four sample angles.

The splitter can do better. Compare its actual output with a separate copy of the expected pair using a joint measurement that can sometimes certify that the states differ. Identical pure outputs never give that signal. Here are [computed probabilities](ladder-split.csv) at unit intensity.

| Fraction in the extra winding | Relative phase $90^\circ$ | Relative phase $53.13\ldots^\circ$ |
|---|---:|---:|
| None | 0 | 0 |
| 25% in winding 5 | 43.23% | 36.10% |
| 25% in winding 9 | 0 | 42.08% |

I initially expected winding five to pass the quarter-turn splitter check too. That missed the half-angle in the **output**. Winding nine is the corrected counterexample. An independent propagation calculation in each excitation sector verifies both cases.

A very high winding can come arbitrarily close to passing any fixed finite list of phase tests. The [extreme example](ladder-alias.csv) has zero weight in the fundamental while the unequal-state signal is below five parts per billion at the primary angle. Such a high frequency requires substantial clock resources. The example defeats an inference made without bounding them.

## A better diagnostic than four clock readings

Under just the two empty-port rules and the clock premises, the observed phase levels can contain independent clusters of odd sizes. The [first weight test](ladder-proof.md#7-a-test-against-whole-families-of-wrong-clocks) measures how much that can affect the distribution. Let $p_0$ be the vacuum probability and $p_1$ the first clock weight. The ordinary law requires
$$
p_1=-p_0\log p_0 .
$$
A shortfall limits how closely the ordinary distribution can fit. The proof gives upper and lower bounds on the full distribution error. No such comparison identifies a particular hidden winding on its own.

**Prospective experiment.** Prepare the same input at the independently calibrated unit strength. Measure vacuum return on one group. On another, randomly choose a rotation angle over a full turn, use a reference branch to control the rotation and compensate one turn of the phase reference for each turn of the input. Read the signed output of an interference measurement. Its mean estimates the first clock weight. The coherent control and measured phase precision are additional apparatus requirements. Standard quantum theory predicts the same values for a standard coherent source.

For independent launches, 9,738 vacuum trials and 38,952 signed trials give simultaneous 95% Hoeffding half-widths of 0.015. Add at most 0.005 per rate for systematic error, independently checked on reference runs. Reject the ordinary relation if no pair in the two intervals satisfies it. The unit-intensity alternative above separates the predicted means by about 0.092 in the signed reading. The uncertainty in $p_0$ is propagated through the curve. Retain missed launches by testing their extreme assignments. Unknown clock bandwidth, loss, angle bias or an uncalibrated reference prevents a decisive conclusion. This is a proposed check of a state family and clock, with no hardware data.

## What changed for the larger investigation?

Ordinary theory starts with a bosonic oscillator and evaluates its coherent-state overlap by an exponential series. The reverse calculation uses the same two real preparation coordinates, one intensity calibration and measured phase rotation. It trades the assumed oscillator algebra for the pure product laws of a physical device. It reconstructs the algebra on the prepared space with no new observational advantage. The input assumptions are substantial, especially if an experiment only measures intensities. We have no basis for claiming that the entire theory has become simpler.

The wave can be divided into arbitrarily many weak copies. Its clock nevertheless has discrete weights because all those copies must fit one another consistently under interference. The construction concerns geometry in state space. It supplies no evidence that light followed a shortest route through an additional time dimension.
