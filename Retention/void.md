# 31X · Can empty intervals tell us there was only one mark?

[Research record](README.md) · [Proof and measurement](void-proof.md) · [Literature](void-protocol.md)

The [earlier timing argument](silent.md) assumed one report somewhere in a pulse. Let us remove that assumption. Each run may leave no marks, one mark, or many. Measure time in fractions of the packet's calibrated wave weight.

Draw the recorded times around a circle. This is a way to put a window anywhere in a record, including across its two ends. It makes no claim that physical time is circular. Choose a starting point uniformly, independently of the record.

Suppose the first half of this circle is empty. Examine what remains. Does the chance of silence through any fraction of the remainder equal the chance of silence through the same fraction of a fresh circle? Call this the **restart test**. It compares probabilities, and it is a real restriction.

If this test holds exactly at all lengths, there is a sharp gap.

| Chance of silence through a half | What it implies |
|---|---|
| 100% | Every launch is empty. |
| Above 25% and below 100% | It must be exactly 50%. Every launch has one distinct recorded time. |
| 25% | Every launch has two distinct recorded times. |
| Above zero and below 25% | There are at least two distinct times. The half rate need not tell us how many. |

## A picture of the proof

Sweep a tiny window around the circle. Each distinct mark blocks that window for a little stretch. As the window shrinks the blocked fraction, divided by the width, counts how many distinct marks there are.

Now slide a window that already spans half the circle. To stay empty it has to fit in a gap between marks. At most one gap can be longer than half the circle. The restart test relates the response of this large window to that of the tiny one. That relation puts a ceiling on how many separate times can fit the observations. The [proof](void-proof.md) does not require independent or uniformly scattered marks.

![Two correlated times and three independent times both give one eighth silence through a half. Shorter windows can resolve a close pair.](void.png)

## A measurement that fails

Two correlated marks and three independent ones can each leave half the circle quiet on 12.5% of launches. Both pass the restart test. Switch to a quarter-circle window. Now the quiet probabilities are **51.56% and 42.19%**. The experiment can separate these two models.

There is a deeper failure. Two exactly simultaneous marks always look like one to every empty-window test. An instrument that shuts off after the first detection can also print one time when there were two arrivals. A real window has finite resolution, so even two close times can pass.

The result concerns the record. It leaves the number of photons and the size of the energy transfer unresolved. A threshold counter, a time tagger and an energy meter report different things. A random cut also does not prove that the actual arrival was uniform relative to the source clock.
