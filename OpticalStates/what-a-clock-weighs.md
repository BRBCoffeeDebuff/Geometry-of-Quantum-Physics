# Can a clock check that light deposited a whole unit?

[Research plan](../RESEARCH_PLAN.md) · [Follow one pulse](one-signal.md) · [Notes 46R–46Z and replay](README.md#replay) · [Earlier work on the inside of a detector](inside-the-meter.md)

Imagine a meter with two questions to answer. Did a pulse leave the right amount of energy? Did it leave it in the right place? An ordinary power balance gives us an average. Half a unit on one launch and one and a half on the next have the same average as one unit every time.

**A clock can expose this difference.** Make the energy turn a phase by an angle proportional to the amount. Compare it with the expected turn on a reference arm. When the two agree one output stays dark. Even an amount too low by a little gives some chance of a response. A very high energy can make an extra revolution and hide. But if we know the average cannot exceed one, a surplus needs a shortfall somewhere else.

This is the simplest version of the [stationary test](averageclock.md). It needs no assumption that the energies come in steps. It does need an independent energy budget, a real coupling to the stored energy, and a clock already calibrated to the proposed unit.

## Two ways to look inside

**Use only the returning light after applying delays.** For [two receivers at rest](selfreference.md) we can dispense with the extra clock arm. Compare both paths coherently with an optical reference. Test no delay, then a quarter turn on one receiver, then the other. Perfect comparison probabilities and a mean cap of one force the intended whole deposit on a definite input. The result survives [motion during storage](movingmean.md) if the control preserves each total. It can fail spectacularly if a drive borrows energy during the test. A device holding just 1% of the target on average when left alone can pass every test and repay the loan by the end.

For many receivers, draw a dot for each one on a quarter circle. The horizontal and vertical coordinates prescribe two patterns of delays. This simple choice exposes a problem with extending the two-receiver result. The unobserved part of the memory can absorb a common phase. A [32-path example](anchorpaths.md) passes both patterns perfectly at a quarter turn. Even a [shorter turn](shortmask.md) has a counterfeit for every chosen strength on 49 paths.

**Keep a separate clock arm.** This is a different instrument. Compare the control with doing nothing in a coherent superposition during storage. One reference, two fixed patterns and a quarter turn give [a short inequality](phasewitness-proof.md) using the same average budget. We can discard the optical readout. Imagine starting each phase perturbation at progressively different times. The two resulting curves share a speed limit. Measuring their endpoints tells us how much of that speed had to be available in the intended direction.

![The benefit of the reference and the cost of squeezing many labels together](phasewitness.png)

For the same 49-path device that fooled the quarter-turn comparison, the new dark rate is .411%. Four or more misses in 2,939 independent starts would reject ideal operation with the [specified precision and assumptions](phasewitness-check.md). A different example sends 20% to neighboring receivers and produces only about four misses per billion. The neighbors on either side have almost the same average coordinates as the intended location. The distinction matters when designing a test against *any* wrong assignment.

## What the boundary picture contributes

We also kept the original optical readout and varied the strength of the phase perturbation. This is useful for understanding how geometry can expose something hidden.

* [A random strength](randomstrength.md) turns a response on a line into information at a point above it. The line contains the ordinary interventions. Positive energies constrain which waves extend above the line. A weighted squared distance to the unperturbed wave along that boundary measures average exposure to the energy.
* [A finite window](windowclock.md) still works. The angle it occupies as viewed from that point controls the guaranteed precision. A narrow view can make the inference very unreliable.
* [A finite list](finiteclock.md) can even suffice at perfect probabilities. In the proof, the very energy error we seek to exclude limits how much can hide between samples. Our conservative 49-path example costs a trillion possible settings per pattern. It proves existence and makes a poor design recommendation.

This is a concrete form of boundary reconstruction. In the earlier [geometry of light over time](clock.md), the boundary was a wave history and the least squared slope of its extension measured an action. Here the boundary coordinate is the strength of a known physical interaction. The extension relies on analyticity. Identifying these two boundaries physically, or making the auxiliary surface into spacetime, would require an additional law.

## Assessment after nine studies

| Question | What survives |
|---|---|
| What follows by proof? | With a calibrated energy-to-phase interaction, a mean cap and conservation during the probe, specified ideal responses can force the amount and location even with continuous spectra. The bounds are for the undisturbed memory and time averages. |
| What became simpler? | An extra coherent arm replaces a large optical inference problem by a comparison of two arcs. It removes the need to characterize recovery. It adds a trusted physical control. |
| What would conventional physics predict? | Ordinary unitary evolution gives the clock probability immediately as one quarter of the squared difference between the two arm vectors. The geometry is useful for solving the inverse problem. It makes no different prediction for this apparatus. |
| What have we measured? | No physical data. All power calculations are proposals. [One command](verify_budget.py) checks 42 numerical tables and nine figures in a temporary copy. |
| What still needs an explanation? | Why a source and a detector should realize these responses, how an individual stable record arises and why one action scale applies to all systems. Changing the target energy and recalibrating the clock leaves the argument intact. |

The next practical check is to divide the receivers into groups afresh. Neighbors on a circle can be placed in different groups. Compare the resulting resolution and cost with probing the named receiver directly. Then return to the missing physical step of generating a deposit. A successful test of a chosen amount does not explain its origin.
