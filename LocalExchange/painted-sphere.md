# Can the wave itself remember?

[One pulse](../ONE_PULSE.md) · [Previous guide](when-the-setting-arrives.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A detector model can get the right frequency on every single launch and still reveal a pattern over many launches. Our [least costly controller](rangecontrol.md) needs a private number it can update. A wave offers an appealing place to keep that number. A pair of amplitudes with a fixed total strength still has a relative phase.

## A test with two light pulses

1. Set the first splitter so one pulse in four should go to A.
2. Let the model reset its private wave. Only then choose the second splitter.
3. Make A rare on that second pulse. Across many pairs, among the second As, how often did the first pulse also go to A?

Independent preparations give **one in four**, however rare the second A becomes. The same answer follows from a fresh random number on each launch.

Draw the two-mode memory as a sphere. Height says how much of the wave is in one mode. Longitude gives relative phase. The model reads height alone. Paint the top quarter of the surface to mark the first A. Now let the memory evolve smoothly and reversibly. The paint can move, but its edge remains smooth. A rare second A looks through a tiny circular window around the top.

**What fraction of a shrinking window can stay painted?** The window eventually sees a solid color or a smooth edge cutting it in half. A quarter is impossible in the limit. [The argument and simulated examples](polememory.md) also explain why a balanced first setting can conceal the memory.

![The earlier label among rare later events, and the missing histories at three balanced cuts.](polememory.png)

The sphere here is a space of possible wave states. The window is a selection of those states by the detector setting. Neither is a new place that light has to travel through. Describing the wave by boundary data leaves the question of how that data is updated.

## What could an experiment settle?

One can use two settings and count all pairs, including missed pulses, **if** a separate calibration shows the edge cannot bend too much. At least one earlier fraction then misses the ideal quarter by nine percentage points or more. The [finite test](twowindows.md) spells out the two count rates, error limits and a conservative sample size.

A smooth twist can draw stripes so fine that both windows see almost a quarter. The control actually did this. Smoothness alone tells us nothing about the required magnification at a fixed scale. The finite test is best suited to an engineered wave device whose dynamics can be measured.

## What this buys us

| Account | What it supplies | What we still have to assume |
|---|---|---|
| Two independent quantum inputs | The joint probability in one multiplication | Prepared states, apparatus and measurement law |
| One isolated two-mode memory | A simple limit that rules out exact independence for every split | Closed, reversible evolution before the next setting and one population threshold |
| Piecewise rearrangement | Correct joint labels for arbitrarily many launches | A sharp cut, a private continuous coordinate and increasingly precise storage |

We get a clearer test of a candidate detector, without deriving the detector. The amount of action in a record, the creation of a durable record and the origin of the incoming quantum state are still separate problems. No experiment here distinguishes conventional quantum theory from every geometric account.
