# What the first half of a wave can tell us

[One pulse](../ONE_PULSE.md) · [Previous guide](when-the-phase-gives-it-away.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A shortest distance can tell us how trustworthy an early detector reading is.** We can draw that distance using the ending of a wave that has yet to arrive. Does the detector need information from the future? A calculation using only the beginning gives exactly the same answer.

## Try the first two slots

A source spreads one photon over four equally bright time slots. It chooses A, B or C at random with equal probabilities. The signs give the phase, with a minus sign reversing it. The fourth pattern is left unused.

| Pattern | Already here | Still to come |
|---|---|---|
| A | + + | − − |
| B | + − | + − |
| C | + − | − + |
| Unused | + + | + + |

Mix the first two pieces so that matching signs add and opposite signs cancel. If the sum port fires, the answer is A. B and C look identical up to this point. In the ideal apparatus we get that early A answer on half the A launches, or one sixth of all launches.

Now look only at the last two signs. We can cancel the ending of A by adding the unused pattern. This changes none of the overlaps with the three possible signals. It gives a detection mode with an empty ending, which explains why the sum port works so soon. There is no way to cancel the endings of B or C in this fashion.

## What if the cancellation is imperfect?

Turn the second and fourth slots of A and C by the same additional angle. The complete patterns remain mutually distinguishable. Try to match A's ending with a constant wave as well as possible. The residual squared length, measured relative to the whole signal, is the **smallest fraction of mistakes among early reports of A** in this example. This optimizes a particular report. It gives no promise about how often the reader will make it.

At a 60-degree turn the residual is one eighth. Even the most selective receiver can be right at most seven times in eight when it announces A after two slots. The simple sum port is right three times in four. [The proof](futurepart.md) works for more than one unused waveform too.

![Changing the early phase alters confidence. Operations on the late slots alone preserve every early count.](futurepart.png)

There is a shorter way to calculate the same number in the laboratory. Draw the two phase arrows of A that have already arrived, each of length one. Measure the distance between their heads. Square it and divide by eight. That gives the same one eighth at 60 degrees. Orthogonality of the complete patterns made the two calculations equivalent.

Change **only** the final slots after the early records are sealed. A common rotation there leaves both distances fixed. Changing the ending for just one signal can ruin the required orthogonality, at which point the late calculation can give a wrong answer. The early records stay fixed in either case. This test distinguishes a mathematical description using the future from a physical need for the future.

## Taking every safe answer can slow us down

For [two possible signals](earliestcolor.md) one ideal device can be as early as possible at every stage. The attractive idea of doing this for any number of signals fails already for the three in the table.

* Take every safe A answer after two slots. The reader then has no further answers by slot three.
* Keep some of that amplitude for another interference test. The reader can now identify some B and C signals earlier.

The [shortest average wait](twochances.md) comes from answering 13.21% of all launches by the second slot and 22.98% by the third. Every launch is identified by the fourth. Taking all 16.67% available at the second slot instead raises the mean wait from 3.6381 to 3.6667 slots. The geometry of possible answers has to respect the permanence of each mark.

With [one unused waveform](unusedwave.md), there is a simpler way to plan these decisions. Count the final slots that can be canceled for each signal. That gives the earliest slot where the reader can safely name it. Assign the probabilities of early decisions subject to one shared inequality. In the eight-slot example, [reordering the very same Fourier patterns](fastestorder.md) lowered the mean wait from 7.875 to 7.6898 slots. No other phase choice can do better with seven orthogonal signals, equal brightness, equal priors and ideal, free switching.

## Which comparison is worth measuring?

[Four signals with a speed limit](phaseecho.md) must give at least 250 extra returns per million at a particular test port in 1.65 cycles. This closes a mathematical gap in the earlier argument. The counting test is demanding. [Converting that bound to actual errors](silenceprice.md) gives only .0833 forced mistakes per million if every launch gets a label and only that return floor is known. Some signals may be much harder to read.

The four-slot comparison at the top is more informative about the time hypothesis. Keep every early single, double and missing event. Change the last-slot phase at random once the early records are sealed. For C at 60 degrees, the sum port should fire on 12.5% of launches at ideal efficiency under either later choice. A change that also reaches the second slot can instead drive that rate to zero. [The protocol](futurepart-protocol.md) separates these controls and sets a bound on instrument bias.

## End-to-end assessment

| Question | Finding |
|---|---|
| What does the geometry simplify? | One distance replaces an optimization over early announcements. One unused mode reduces an entire sequence of matrix tests to lengths and one probability budget. |
| What does ordinary quantum mechanics use? | The same input amplitudes, a choice of accessible modes, an independent receiver and the squared-amplitude measurement rule. Project a label direction onto the span of the arrived amplitudes. Its squared projection gives the same confidence. No fitted geometric constant enters either calculation. |
| Where are time and holography? | Time orders the slots and defines what the instrument can access. A boundary description retaining the relevant complex amplitudes can reproduce the calculation. An intensity-only record of these slots loses all label information. Nothing here establishes a holographic law, another time direction or a shorter path for light in spacetime. |
| What remains unexplained? | The proof assumes one excitation, the measurement rule and the possibility of a lasting mark. It does not select an individual outcome or set its action. Coherent waves reproduce the routed intensity fractions. No experimental departure from standard physics has been observed in this project. |

**Next question.** An amount need not identify a label. Could a detector commit part of a continuous payment before it knows the signal? Compare the smallest error in that amount with the cost of correcting it later. A detector that can take back a payment is physically different from an irreversible record.
