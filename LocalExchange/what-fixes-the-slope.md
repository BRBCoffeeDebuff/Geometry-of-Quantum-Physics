# What fixes the slope?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-paid-for-the-shift.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A clock measures how quickly a wave turns. A calorimeter measures how much energy arrives. Why should doubling the first reading double the second?

Even that question needs a preparation rule. A classical oscillator can vibrate at the same frequency at many amplitudes. Take one reproducible preparation per tone. Give two different devices a row of evenly spaced tones. Measure each energy independently of the clock.

## Try moving one step

Compare tones 2 and 6 with tones 3 and 5, in order on the first and second device. If the total energy stays fixed, the price of a step from 2 to 3 on the first device equals the price from 5 to 6 on the second. **Repeat for every pair of steps.** Every step then costs the same on both devices. The graphs are straight, with a common slope.

That is the whole exact finite argument. Neither the energy of the first tone nor the price of a step has been calculated. A negative or zero price also satisfies this test until an additional measurement rules it out.

![A shared bend and unequal slopes are visible when the same frequency sum is split differently](resplit.png)

## Why split at random?

With imperfect instruments, piling small errors on top of one another can ruin a long chain of comparisons. Instead choose the initial tones independently and uniformly, then draw another allowed pair at random with the same sum. Repeat and measure the typical change in total energy, using the square root of the average squared change.

Suppose this typical change is at most **10 millijoules** after correcting for measurement uncertainty. Then the typical error from two straight lines with a common slope, averaged equally over both devices, is at most **6.13 millijoules**. This illustrative number works for three tones or three thousand and survives on continuous equal bands. [The proof and error budget](resplit.md) explain the square root of three eighths in this conversion.

A simple trap is to swap the two settings every time. Two identical devices pass the swap test however irregular their responses are. Full redistribution detects even an identical bend. An equally spaced grid still says nothing about a hidden wiggle between its tones.

## What if we can only make two changes?

Restrict the apparatus to two repeatable shifts whose sizes add up to the width of a band. If the shifts are a quarter and three quarters of the band, a staircase can pass every comparison perfectly. Another choice visits more of the band. When energy never falls as frequency rises, the measured tones can bracket every other tone. [Two shifts and a ruler](twoshifts.md) gives a sharp worst-case bound. Its price is the order assumption.

| Test | Inputs beyond measured frequencies and stable energies | What survives |
|---|---|---|
| Two changes | Order, two independently calibrated prices and linked settings | A largest possible error for any tone relative to the endpoints |
| Random redistribution | Two equal bands, independent initial draws, access to fresh equal-sum splits | A typical error for the best common slope and two offsets |
| Standard one-quantum calculation | One excitation per device, with energy increment $\hbar\omega$ | Both balances immediately, with the measured universal slope |
| Standard classical oscillator | A fixed common action $J$ | Both balances immediately, with any chosen slope $J$ |

The random test replaces two unknown response functions, or $2d$ measured energies on two rows of length $d$, by three free numbers in the perfect case. Standard physics already gives shorter predictions for a calibrated preparation. The gain here is to separate what follows from comparisons from what we supplied.

## From time geometry to a detector

A minimum over time histories can compare phases. It still needs a physical rule relating a change in angular frequency to a change in energy. The two tests identify conditions under which different signals would share that rule. They do not fix its numerical value or explain why a detector accepts one indivisible amount. Encoding the histories on a boundary in a holographic description would have to predict which exchanges are physically accessible, or constrain the preparation or readout, to improve this argument.

The next step is to remove the experimenter's choice of the second pair. Can a simple interaction that transfers one frequency step at a time generate enough mixing by itself? Its time, driving work, unwanted outputs and failures all count. This is the difference between comparing four preparations and explaining a conversion.
