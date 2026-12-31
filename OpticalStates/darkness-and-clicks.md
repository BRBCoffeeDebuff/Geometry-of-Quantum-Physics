# Why a dark port can tell us more than a bright one

[The geometry of travel time](distance-and-delay.md) · [Research plan](../RESEARCH_PLAN.md) · [Data and replay](README.md#replay)

Two detectors face the same experiment. Each fires on half the launches. How often do **both** fire?

|Model|Neither|Left alone|Right alone|Both|
|---|---:|---:|---:|---:|
|Always one|0|1/2|1/2|0|
|Independent decisions|1/4|1/4|1/4|1/4|
|Always together when they fire|1/2|0|0|1/2|

All three agree with both individual readings. That is the gap between explaining an optical fraction and explaining a record.

## First recover the individual readings

A delay rotates a wave's two coefficients. Draw them as one arrow. A detector can be dark when several individually substantial arrows make a closed triangle. If we know only the shortest travel time, we can miss that triangle. The [time calculations](distance-and-delay.md) show when minimizing a delay determines an optical response and when two perfectly good clocks give different answers.

Now ask what makes a *probability* out of those arrows. We tried changing [angles](tilts.md), [lengths](twosizes.md) and [one extra beam](thirdbeam.md). The most useful result came from requiring agreement only at zero resultant, while keeping the following strong assumptions.

1. Each route and each pair contributes a term to the event probability. The terms depend on the calibrated arrows and work across the different test circuits. There is no background.
2. Rotating the whole diagram leaves probabilities unchanged.
3. A closed diagram has zero probability for that port. We can probe with arbitrarily faint waves.

[The cancellation proof](darksum-proof.md) makes the pair term additive for small arrows. A useful way to see the constraint is to add a weak probe to a closed triangle. Positivity limits how much the triangle can change the reading. Repeatedly halve the probe. The permitted change shrinks faster than an additive interaction can survive. Hence a closed triangle leaves the probe unchanged. The pair term must respect vector addition. Symmetry and cancellation then fix the ordinary squared length up to one calibration.

For example, take two parallel lengths .2 and .1. At unit calibration the result is $.04+.01+.04=.09$. Reverse the smaller arrow and get $.04+.01-.04=.01$. Conventional optics gets there immediately by squaring the sum. The proof explains why a limited set of observations could force that rule. A solitary amplitude .8 cannot be cancelled within a total path length of one. It can escape the rule. [Grouping three detectors](fourports.md) extends the result only by adding a consistency condition.

## Then ask about a simultaneous report

Apply a restriction on path order to **the coincidence probability itself**. In one [three-group design](doublezero.md) every pair leaves a detector dark. A known counting identity forces zero coincidences with all groups open. Most of the input must go elsewhere. Using [many small paths](manyshutters.md) helps but can make tiny errors overwhelming.

A better trick is to give some routes opposite signs on the left and matching signs on the right. The same waves that help us cancel the left signal help build up the right one.

![Signed contributions for the balanced apparatus and the error allowed by the joint path law](brightcover.png)

In the [14-path design](brightcover.md) all the light reaches the two ports. Half goes each way. Test 72 shutter settings that should each leave a port dark. Under the joint restriction a double-click probability below one in ten thousand on each of those settings implies at most 4.81% with everything open. With perfect darkness it implies zero. The table above then has just its first row left, **provided** the individual readings were also established and calibrated.

Ordinary theory with one incident photon gets the same answer from number conservation in a passive device. With two photons, every ideal dark test still succeeds and the all-open coincidence rate becomes 50%. Even the independent decisions in the table match the ideal individual rates for every mask if their coins use each port's optical power. They break the joint restriction. That is why we cannot infer the joint rule from optical cancellation or the separate counters alone.

## Is there a shorter test?

Measure how often neither detector fires. At constant sum of the two individual rates, an unchanged blank rate is exactly equivalent to an unchanged double rate. We have to explain that invariance before it can do any work. [The two-detector calculation](swapped.md) shows why conventional matched counters can have it, and how much physically interchanging unequal detectors can help. It also shows why two photons can have the same blank rate at every dial setting and still produce doubles.

## What does the boundary tell us?

A recording surface that retains the complex light history can preserve the signs in these diagrams. A record of local brightness alone can lose them. The [minimum extension of a time history](route.md) gives a geometric way to compare waves and, with physical normalization, to express an action. A complete optical field model at the boundary still needs a rule for mapping it to a table of detector records. Our different tables can use the very same arrows. This is a concrete test for the [holography program](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question). The map must predict the missing joint information without storing the answer in its inputs.

The best simplification here is a picture of cancellation. It still costs more assumptions and settings than the one-photon calculation. One recorded symbol carries no specified amount in joule seconds. The universal action unit, the dynamics of a lasting record and a reason for the joint path rule remain separate questions. No data here establish a physical extra time dimension, a gravitational dual or any departure from standard quantum mechanics.
