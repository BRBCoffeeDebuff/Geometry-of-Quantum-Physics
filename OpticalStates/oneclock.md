# A clock that only responds to a partial deposit

[Plan](../RESEARCH_PLAN.md) · [Prior work](oneclock-protocol.md) · [Mathematics](oneclock-proof.md) · [Trial and checks](oneclock-check.md)

Suppose one launch brings a known energy budget. A small absorber can keep some of it. We know the absorber began empty, received no extra work and cannot finish with more than the budget. Can we tell whether it ever keeps just a fraction, even if we don't know its possible energy levels?

Give a clock hand one turn for the full budget. If the meter keeps nothing, the hand stays put. If it keeps everything, the hand comes all the way back. **Every strictly partial deposit leaves the hand somewhere else.** An interference measurement compares this direction with the starting direction. At halfway the comparison responds with certainty. At a quarter it responds half the time.

![A full clock turn detects partial deposits while two turns miss half a deposit. The maximum gap in probabilities occurs a little before the full turn.](oneclock.png)

The hand represents the phase of a two-level reference. Making it turn in proportion to the absorber's energy requires a calibrated interaction with the absorber itself. Changing a delay after the light has left gives no such information. Even a perfect clock programmed to follow the lamp could be fooled.

## Two ways to choose a setting

Take an alternative where at least 20% of launches leave the absorber between a quarter and three quarters full. Count every launch. The right plot uses the hardest deposits at the quarter points.

* **Largest gap.** About .839 of a cycle gives a gap of 11.25 percentage points with an appropriate final phase.
* **Lowest long-run error at fixed trial count under ideal operation.** A full cycle gives a slightly smaller gap of 10 points but makes any response impossible at either endpoint. The error probability falls as fast as any allowed sequence of single-use clock tests can achieve in the exponential rate. This claim does not optimize a noisy apparatus or time spent per trial.

In an ideal full-cycle test 44 independent trials suffice for the example. With the specified imperfections the [proposed comparison](oneclock-check.md) needs 156. No trial has been run.

## What's still hidden?

The two absorbers of [46I](splitloss.md) both pass this full-turn test perfectly. They differ in **which** endpoint occurred. A half turn read along a different axis then reports their distinct full-deposit probabilities of 14% and 56%. Two turns would make even a half deposit invisible. Very small fractions are hard to see.

This gives a physical reason to study the angle of a clock. It also exposes the cost. We have assumed the link between time, energy and phase, a known input energy and a closed energy budget. The clock tests energy on a particular body at a particular time. Nothing in the construction forces nature to choose complete deposits or sets the universal action scale.
