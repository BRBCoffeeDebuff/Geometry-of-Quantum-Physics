# When one bad launch hides two mistakes

[Research plan](../RESEARCH_PLAN.md) · [Who shares the clock?](a-clock-without-a-time.md) · [Reproduce the tests](README.md#replay)

Suppose a source is meant to produce exactly one report. Four counters watch it at the same time. In fourteen launches one instrument gives two blanks and twelve single reports. Another gives thirteen single reports and a triple.

Which instrument did better?

| Fourteen launches | Launches with a problem | Total number of missing or extra reports |
|---|---|---|
| Two blanks and twelve singles | 2 | 2 |
| Thirteen singles and one triple | 1 | 2 |

The second instrument looks better if we just record whether each launch passed. Both made the same total number of mistakes. This distinction changes what an experiment can rule out.

## The experiment

Choose one of seven ways to mix a wave after the source is committed. Each of ten supported output paths appears in two mixers. We give these paths names like **13**, which appears in settings 1 and 3. Both appearances go to the same physical receiver. We watch the other exits too. A wave detector can have a clock synchronized with the other receivers. Give the whole incoming wave a fresh random phase, then apply a separate private phase shift to one receiver, A.

The photon prediction for direct counting is insensitive to both phase shifts. For a competing family of classical wave detectors, the private shift prevents A from coordinating its response through the common angle. The other three readers still have considerable freedom.

![The wiring and a simulated strategy with a rare group of triple reports.](reroute.png)

The right-hand plot is a **counterexample**. A wave model can guarantee one report in six settings. In setting 1 it gives one or three with equal probabilities. Only one launch in fourteen fails on average. Checking all 1,632 assignments of the supported paths showed that even the best wiring for one private phase allows this rate or better. [Read the failed test](reroute.md).

## Why the extra report matters

Give settings 4, 5 and 7 a plus sign. Give settings 1, 2, 3 and 8 a minus sign. Put the private control at A as pictured. Every supported path at the other three receivers appears once on each side. Its average contribution cancels because the common angle is uniform. Even a very sharp phase-sensitive reader gets the same probability of answering at either appearance.

The two private names can be treated as having prewritten answers, because their independent phase has broken the coordination with the others. Either answer contributes zero or two marks with the same sign. An even signed sum cannot match seven single reports, whose signed sum is odd. At least one unit of error remains across the seven settings **on average**. [The conditional proof](threecounts.md) spells out precisely which prewritten answers are allowed.

Count a blank or a double as one error and a triple as two. A report on an exit that should be dark costs at least one error. Keep every launch. The classical family must now average at least **14.29 errors per hundred launches**, rounded. A single photon at 95% efficiency gives **five**. The [proposed 2,048-launch test](threecounts.md#a-prospective-decision-with-memory-allowed) includes additional adverse allowances. This comparison assumes enough detector resolution to separate the replies. Storing just the first answer destroys it.

## What could change our conclusion?

The calculation tests a specific class of local wave models. The phase controls must be independent and the physically repeated fields must agree up to a scalar phase. Ordinary optics can violate those premises. An added length of path delays a pulse, rotating its different frequencies by different angles. A clock may see the delay itself. The next question is whether that measurable time translation can carry the argument.

The geometry helps explain the cancellations and identifies an informative measurement. Predicting the photon counts still takes fewer assumptions with conventional quantum mechanics. A fixed amount of action and the formation of a lasting individual record remain separate problems.
