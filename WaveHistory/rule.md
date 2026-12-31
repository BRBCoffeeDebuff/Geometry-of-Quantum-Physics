# How far can we get from wave geometry to a reading?

[Plan](../RESEARCH_PLAN.md) · [Research record and reproduction](README.md) · [The original time and distance question](../TemporalPaths/README.md)

**We can recover the distribution of one field measurement under explicit assumptions. We cannot yet say why a particular trial gives one reading or why an exchange comes in units of action.** The clearest result is a way of seeing where the square in the probability rule enters.

## Try the picture first

Take two overlapping hills. Add their heights and they make a higher hill. Subtract their heights and part of each vanishes. Now put the same extra hill into both pictures. Their difference stays exactly the same.

![Two overlapping waves, then the same background added to both. The second preparation restricts what can be inferred about the common difference.](intersect.png)

The hills are **amplitudes of possible states**. Imagine a source with a two-way label. Reading the label one way can prepare the original pair. Reading it a second way can prepare the sum or the difference. Ignore which label was seen. The local histogram must stay the same if the distant switch cannot send a message and those conditional preparations really do behave like the directly prepared states.

We do not have to guess how often each label occurs. In this model the two ways of making the very same difference constrain its possible histogram twice. For the chosen family of hills only the normalized square of the difference satisfies both constraints. With one background alone the algebra leaves alternatives. [The two-background proof](intersect-proof.md) shows exactly why.

## A concrete prediction

Use the electric field component in phase with a reference wave. The unit is the vacuum reading's standard deviation in the conventional model. Keep the interval from −0.5 to 0.5 and count how often an individual reading falls inside. For a single excitation the usual wavefunction is $xg_0(x)$ with $g_0^2$ the standard normal density $\phi$. Ordinary quantum theory gives

$$
\Pr(|X|\le 0.5)=\int_{-0.5}^{0.5}x^2\phi(x)\,dx
=2\Phi(0.5)-1-\phi(0.5)\simeq 3.086\%.
$$

Here $\Phi$ is the cumulative standard normal. The ideal reconstruction gives the same answer. [A different geometric rule](narrow.md) gave **32.56%** despite passing every translated calibration of unit width and every wider one. It respected the angle bound. It failed a test of whether changing the distant label basis could change the unconditioned local statistics under the stipulated steering model. We set it aside. A [finite comparison with unknown weights](intersect-test.md) puts the central probability below 9% under its own error budget. That last figure is an upper bound from specified calibration inputs, not experimental data.

## The argument in four steps

| What is supplied | What follows | Where it can fail |
|---|---|---|
| One mode of complex rays with a known Gaussian overlap between real displacements | [26L](../Fields/ladder.md) gives a possible preparation route using a shared splitter, independent copies and a lower-bounded rotation generator. [27R](gain-proof.md#from-one-interval-of-readings-to-a-mode) identifies the coordinate representation. | The splitter hypotheses concern entire states and products. Intensity readings alone do not establish them. |
| A meter cannot increase the angle between states, measured on outputs by the angle between square roots of probability distributions | [27S](fringe.md) gives an equivalent pairwise test with path and recombination signs, conditional biases in a disk and reference contrast set by state overlap. | Calibrating the reference can already import a probability rule. Independent binary comparisons can all miss an inconsistency. |
| Across an open interval of displacements, the mean follows the input and the variance is at most the geometric minimum in independently fixed units | [27R](gain.md) forces the whole bell curve. Equality of angles then fixes all positive sums by interpolation along arcs. | Exact calibration is strong. Finite sets miss entire directions. Slight extra scatter can hide severe rounding. |
| Two choices of label give the same unconditional local readings with the specified conditional rays, for pairs of positive sums | [27Q](intersect.md) fixes signed differences and the unknown mixing weights. Density and the [narrow-pulse limit](narrow-proof.md#narrow-widths-suffice) extend to every complex state of the prepared mode. | No-signalling alone does not establish conditional rays, direct-preparation equivalence or access to the required coherent sums. |

This route leaves the numerical weights free until the last step. If a reference calibration already fixes them, count that input just once and use the shorter argument where available. [Two ordinary pulses](paired.md) give a separate, finite constraint when the usual quantum measurement framework is accepted.

## A shorter route if a two-state reference is available

[27T](reference.md) asks what happens if we trust the statistics of a simple reference for directly prepared states. Tie its two labels to two wave amplitudes. Choose a special way to sort the wave, forming two groups. Both groups give exactly the same two predictions for the reference. It no longer matters how large the groups are. If switching the wave instrument cannot change either reference total, we now know the reference frequencies even with the unknown instrument in place.

The other direction of the same reasoning fixes the meter's totals when we switch the reference. Assuming each group still behaves like its specified preparation, we obtain the parallelogram law for the meter. [This already forces the standard quantum measurement framework](reference-proof.md#the-shorter-consequence-of-the-stronger-premises) when available for every pair. A calibrated coordinate reading follows by the efficient-meter argument. The global angle postulate can be dropped in this version.

The price is a pure-state reference probability law on two axes, coherent control on every pair, one pair-specific sorting basis, matching conditional preparations in **both** directions and equality of the marginals. These controls are stronger than in the first argument. The [70/30 test](reference-test.md) fails to rule out the altered law if either conditional match is dropped. No new physical force, time variable or action unit appeared.

## Is the explanation getting simpler?

Count a law applying to a continuum as one assumption family, and show its scope. Both accounts use one normalized complex function up to a common phase, with infinitely many real coordinates. Both predict a single real-valued distribution for each input in this experiment. Ordinary quantum mechanics starts with this mode and applies **one** coordinate probability rule. The first reconstruction, given the same ideal state space, takes **three** families in its place, the global angle limit, efficient calibration on an interval, and equivalence of the labeled preparations for a cone of inputs. It can infer the corresponding label weights too. Standard quantum mechanics predicts those using the same squared rule on the combined system. The displacement scale, zero and gain are three calibrations if the control label is initially unscaled. Neither account gains a fitted parameter for the central band. Each real implementation also needs uncertainty, efficiency, timing and reference calibrations.

The reconstruction explains how several familiar facts constrain each other. For calculating the distribution, the conventional rule remains shorter. No discrepancy with conventional quantum predictions follows. A classical displaced signal with normal additive noise already fits the calibration pulses, and a classical sampler can replay a given joint probability table. The interesting work is to justify the physical conditions generating that table.

## What happened to minimization in time?

[The two switches](../TemporalPaths/minimum.md) rule out forwarding only the winner of an arm-local distance contest. A [minimum over entire wave histories](cuts.md) can retain both amplitudes, but for the reversible, regular models studied it takes the evolution law as input. The short arcs used above are paths between **descriptions of preparations**. Their length is dimensionless. No time of flight, speed of light or expenditure of action appears in the proof. The [turn-counting model](wheel.md) illustrates the separate cost of producing marks. An arbitrary scale for the incoming wave still leaves an arbitrary action scale.

[A stored hologram](hologram.md) can have the same retention and reset cost while the signal contributes different amounts of energy. [Moving a pulse](window.md) can preserve a message as its energy changes, and [sampling its phase](comb.md) can hide an earlier arrival. The [research plan](../RESEARCH_PLAN.md) keeps the record, its energy supply and its timing separate.
