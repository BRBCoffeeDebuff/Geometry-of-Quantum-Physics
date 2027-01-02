# What a second reading writes

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-a-shortest-turn-explains.md) · [Programs and replay](README.md#replay)

**If a detector gives the same answer twice, what happened the second time?** It might have looked again. It might have copied the first answer. It might have done both and left an extra record somewhere else. A list of perfectly repeated answers cannot tell these apart.

Here is a thought experiment that can. Work with a reversible path label while the light is still available. Send the labeled wave through two arms.

* In the first arm apply the same device again. Keep the second label.
* In the other arm copy just the old path label. Leave the wave alone.
* Subtract the arms at a balanced splitter. Add up the light leaving the difference outputs, dividing by all the launched light.

If the complete waves are identical, the difference is zero. Even if their **labels** are identical, a 30° phase shift applied to one of two equally populated routes on each pass gives 3.35%. The [two-use calculation](readtwice.md) shows how one number can bound the error of an optical device compared to ideal projections. It needs a trusted copy of an orthogonal label, a phase reference and a lossless description.

## Where a record enters

Suppose each reading also writes into a fresh private memory. Draw its two possible states as arrows. For a perfectly readable record they are perpendicular. A blank arrow halfway between them lies at 45° to both. The reread and the copy then overlap by $\cos45^\circ$. The difference output gets
$$
 \frac{1-\cos45^\circ}{2}=0.1464466\ldots
$$
of the launched power. Moving the blank away from halfway makes the comparison worse in this example.

![Fresh private records produce a lower bound on a separate measurement of interference](privateread.png)

The surprise is how broadly this picture works. For balanced labels and a uniform signal that stays uniform on average, **no fresh private register that reveals the answer perfectly can do better** under the [specified repeated interaction](privateread.md). At 90% accuracy the minimum is about 5.28%. The reader gets only the private output from one use. The interference is measured separately. An experiment on a programmable meter could test this by scoring the reader, checking the signal in three bases and measuring the difference port.

A single shared record breaks the argument. Write it on the common input, then leave it alone in both arms. Both arms can now agree perfectly. An apparatus that dumps part of the initial wave into a hidden register can also give a dark port, even with identical interactions on each use. Check whether a uniform input stays uniform to catch that reset. None of this establishes how long a memory lasts or how much energy it consumes.

## Why look at waves if we can read the answers?

The shortest argument depends on what we measure.

| What we keep | What works | What can fool it |
|---|---|---|
| Both exit powers | [Two pieces that sum to zero](twoexits.md) outside the initial space have equal power. | Keeping only one arm allows [biased illumination](biasedbeam.md) to imitate a reset. |
| Every answer from two alternating analyzers | [One hidden coin](missingbits.md) gives the chance of repeating. A test still works when answers are erased. | A controller remembering the earlier outcomes can break the coin law. |
| Successful returns through three analyzers | [One order change](thirdaxis.md) cuts a particular transmission from 19.57% to 9.78% despite agreement on every pair test. | A classical controller remembering the previous visit reproduces the example. |
| Interference between two orders of closed paths | [Six pair transmissions](twoloops.md) predict a difference power from a squared volume in the space of settings. [Six weak returns](smallreturns.md) bound errors for imperfect angles. | A stray arm phase can give the entire signal. |
| A repeat compared with a copy | [One power](readtwice.md) tests the assumed projections. A [private reader](privateread.md) can force a positive minimum. | A change in the signal distribution or a memory shared between uses changes the prediction. |

## What has this simplified?

For two analyzers the coin is simpler than propagating a wave to predict a string of recorded answers. For the two loops, six calibrated powers replace the internal rotation matrices under the equal-angle assumption. For the private record, two arrows give the optimal trade-off for arbitrarily many hidden modes. These are useful reductions of particular calculations. Ordinary wave optics or quantum mechanics is still the shorter general theory for a known splitter. The numerical results are simulations. No new physical effect has been observed.

The [shortest turn](what-a-shortest-turn-explains.md) constrains the shapes of the waves. Our [time-history work](../TemporalPaths/minimum.md) shows why selecting a single light path too early loses interference. These new comparisons ask what gets carried forward and what gets left behind. They do not show that light travels a shorter physical route through an extra time dimension. Nor does a [boundary description](capfield.md) by itself give an action scale.

**Next experiment to design.** Reuse one finite memory for several launches. Compare a fresh write, a retained bit and erasure. Keep every launch, including failures and blanks. Test which changes in the timing, outgoing wave or supply energy could separate these cases without reading the memory. A claim that each mark costs a universal amount still has to explain why rescaling the incoming classical wave fails.
