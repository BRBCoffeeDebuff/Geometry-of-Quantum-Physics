# 39A · How many different receivers can the same pulse reach?

[Back to the tape](unwrapped.md) · [Screen and frozen comparison](band-protocol.md) · [Proof](band-proof.md) · [Proposed test and replay](band-check.md)

Imagine a receiver sensitive to a slightly different pitch each time you prepare it. Its starting momentum determines the pitch. You want the light to give it one step. Try a pure tone, a tone that changes sign halfway through and a tone that scans the whole range.

The three controls run for the same time at the same strength. The pure tone works almost perfectly at the center. The scan works less well there but reaches many more starting points. **On average the scan nearly doubles the hit rate.**

![The fixed pulse has a high narrow peak. A scan spreads the response. A pulse tuned separately on each launch lies outside the common-pulse bound.](band.png)

Now give the controller a slip of paper with the starting momentum before each trial. It can set just the right pitch. The rate jumps to 99.93%. That information changes the problem.

## What limits a single pulse?

In these units let $F$ be the time integral of the squared strength. Let $W$ be the width of the uniform range of starting momenta. Among all pulses prescribed without the slip of paper the mean chance of success is at most

$$
1-\exp(-\pi F/W).
$$

For the plotted example the ceiling is 26.54%. To raise the ceiling to 99% at the same peak strength, a pulse must last at least **14.93 times as long** as the original one. Attaining a ceiling is a separate question. The cost here is a constraint on a control signal. It is not a bill in joules for the apparatus.

## Why geometry helps

There is a useful connection to [filling a surface from a boundary](clock.md). Put the starting momenta along a line. For a mathematical test, give the momentum an imaginary part. This damps all the unwanted photon states relative to the empty one. Far from the boundary the damping reveals just the total squared strength we spent. A weighted average along the boundary then bounds how much transfer is possible across the various real starting momenta.

The [proof](band-proof.md) uses an auxiliary complex plane. This is one precise sense in which a boundary calculation helps explain a control limit. It supplies neither an extra time direction nor a new microscopic mechanism for collapse. The two-state version has a long history in magnetic resonance. Here even a receiver that can step backward arbitrarily many times respects the bound. The calibrated one-photon state, the exchange rule and conventional quantum probabilities remain assumptions.
