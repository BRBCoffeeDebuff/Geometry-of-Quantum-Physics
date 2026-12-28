# 29P · What can a crowd remember about one arrival?

[Research plan](../RESEARCH_PLAN.md) · [Prior work and frozen test](many-protocol.md) · [Proof](many-proof.md) · [Data](many-data.csv)

Imagine eight possible arrival times marked around a dial. A recording surface has many patches. Ask each patch separately which time was sent. On other trials send a wave spread over two neighboring times and check whether the two halves can still interfere. The apparatus must handle both kinds of input without being told which it received.

**Try to keep a quarter of the interference.** One option is a little interference everywhere. Another is perfect interference on just two of the eight comparisons. In the picture the surface treats 0 and 1 identically and also treats 2 and 3 identically. It remembers which of six groups was sent. A reader naming one time in each group gets six of eight right on average.

![An eight-slot clock with two blurred pairs. Accuracy for a uniformly blurred recorder falls toward chance, while a recorder of six groups keeps 75 percent.](many.png)

The surprise is that **six out of eight is the exact optimum in the limit of many independent reports** at this mean contrast. Independent here means that, given the true time, the joint probabilities multiply. All readers can agree perfectly on a deterministic group and still meet that definition. Copying one noisy answer breaks it.

With eight readers the six-group device already beats identical equally blurred records, 75% against 54.84%. A general upper bound at eight is 90.52%. The finite optimum in that example remains open. The shaded interval shows where to look. At a slightly lower contrast of 21.875% and 128 readers, the [tighter bounds](many-sharp.csv) place the optimum between 76.1413% and 76.1492%, rounded outward.

## How to count the groups

Draw a line for each pair the apparatus can compare. Give it the fraction of trials spent on that pair. Draw boundaries so the lines **inside** groups account for at least the required contrast. Keep as many groups as possible. Divide their number by the number of equally likely times. That is the best limiting accuracy, even if every reader has to meet it. At full contrast only the connected parts of the drawing can be distinguished.

Why does this work? If two times reliably leave different traces in many independent places, combining those traces makes their origin easy to identify. Little interference can remain between the two. Conversely, enough comparisons must retain overlap to explain the measured fringe. On those links a typical reader loses the ability to tell the two times apart. A chain of such links ties a whole group together. The [proof](many-proof.md) counts the lost distinctions without double counting loops.

The most economical standard calculation gives each time a group tag. Quantum theory multiplies interference by the inner product of the tags. Equal tags give one and orthogonal tags give zero. A classical table gives the same decoding accuracy. The graph replaces a large space of possible tables with one partition in the limit. It uses the tested pairs, their weights, the uniform time prior and conditional independence. It adds no fitted scale. A holographic recording surface is one possible apparatus. Nothing here demands such a surface, identifies a shortest path through time or explains why only one result is experienced.

## What the instrument could actually report

Use eight calibrated orthogonal time modes and the [four-phase analyzer](witness-proof.md). Check the mean contrast separately. Pick a random neighboring pair and repeat it twice with a full independent reset and fresh secret phases. Score each launch as bright or dark, assigning an independent fair bit to an out-of-pair or missing result. Keep both launches. For that pair with contrast c, the chance of two matching bits is $(1+c^2)/2$. Averaging over pairs reveals the spread of contrasts when the mean is known.

| Fixed device with mean contrast 1/4 | Agreement on the same pair | Agreement with a fresh random pair |
|---|---:|---:|
| Equal contrast everywhere | 53.125% | 53.125% |
| Two perfectly preserved comparisons | 62.5% | 53.125% |
| Independent random phase signs, equal inside each group, no time readout | 62.5% | 53.125% |

**Primary rule.** For 480 independent repetitions of this two-launch test (960 launches), reject the calibrated equal-contrast device at 282 or more agreements. With absolute bias at most .002 on each agreement probability the exact binomial size is at most .00957 and power at least .9501 against the persistent two-pair device. The [cost table](many-cost.csv) counts **pairs** in its launches column. The [synthetic batches](many-trials.csv) check nominal rates. Their sampling errors differ from the worst-case design margins. No other row is a rejection test.

Calibrate phase, readout bias, mean contrast, mode leakage and misses on independent trials. Compare randomized gaps and interleaved known phase masks to bound shared drift. Reshuffling groups independently each shot can hide the variation. Keeping a random phase mask through both shots can raise agreement to 100%. If the drift and calibration budget cannot be certified, the test is inconclusive. Classical fields followed by randomized intensity readout reproduce this control. No inference to a unique event follows from the fringe statistic.

## Checks and open issue

[Code](many.py) · [Plot](many_plot.py) · [Three readers](many-counter.csv) · [Graphs](many-graph.csv) · [Unequal reports](many-random.csv) · [Phase controls](many-agreement.csv)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/many.py
python3 -B LoopPhase/many_plot.py
python3 -B LoopPhase/verify.py
~~~

Exact rational comparison, direct propagation of density matrices, enumeration by partitions and independently by edge subsets, 240 random tables and 10,000 simulated batches per primary model. Seeds 2912161–2912163, tolerance $10^{-8}$, versions in the [index](README.md). Rounded values in tables are numerical, not certified intervals. All evidence here is mathematical or simulated.

The most demanding assumption is that **all** the reports factor given the time. Pairwise checks alone cannot prove this. Does the group count actually need that much independence?
