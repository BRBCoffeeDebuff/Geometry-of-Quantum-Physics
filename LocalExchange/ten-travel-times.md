# Ten travel times and one misplaced tick

[Research plan](../RESEARCH_PLAN.md) · [Two pencils on a time line](two-pencils-on-a-time-line.md) · [Reproduction](README.md#replay)

**A detector can learn something from the end of a time interval.** Suppose a pulse arrives anywhere from 0 to 25 on one route, or from 1 to 26 on a second. An arrival at 12 fits either route. One at 25½ tells you which route was used. Even if both pulses have exactly the same color, shape and brightness, the ends give away some information.

In our [proposed experiment](twotimes.md) there are four readers and seven possible ways of mixing a pulse. The experimenter chooses one mixer setting at random. A given path appears in two settings and reaches the same reader. We give a classical explanation considerable freedom. The readers can arrange a plan together in advance and have perfect clocks. They must answer separately when the pulse arrives. We ask how reliably they could arrange **exactly one report**, counting blank launches, extra reports and signals in forbidden outputs.

## A calculation small enough to do by hand

Three readers share one randomly chosen delay. The fourth, A, gets an independent random total delay. Each random time ranges over an interval of the same width. The two appearances of any given path may have slightly different additional travel times. There are eight such differences among the first three readers and two at A.

Take the first eight differences, with signs. Add them according to [this list of 34 short sums](travelsum-sums.csv). The rows come in three groups according to which path, if any, A usually reports. In each group measure the distance from its smallest sum to its largest. These three numbers tell us how much of the time range the other readers can exploit.

![Three groups of sums and the change in calibration uncertainty as the calculation becomes more precise.](travelsum.png)

If the two paths at A each repeat exactly, the biggest of the three distances suffices. In [one example](travelsum.md) it comes to $12+2\sqrt2$ picoseconds. An uncertainty of one femtosecond on each measured difference can change it by at most eight femtoseconds in either direction. We first had a [looser estimate](clockerror.md). The shorter calculation also gave the more precise answer.

## What if A has a timing error too?

One tempting shortcut is to take the widest of the three ranges and combine it with A's largest timing error. It fails. A's better clue might be on the wrong path to help the other three readers.

![The best error count changes differently when we move the same travel time error from one path to the other.](privateerror.png)

In the [worked example](privateerror.md), shifting one of A's paths by one tick leaves the best error count at 9.71 per hundred. Shift the other instead and the count falls to 9.51. The key is that the readers can arrange for **all their mistakes to occur at a single setting**. An extra report can repair a blank there. If the other readers already got it right, that same extra report makes a double. Keeping both possibilities gives the exact best score under the stated conditions.

## Where the explanation ends

For the specified one-nanosecond range with differences of at most four picoseconds, the most favorable allowed arrangement for the classical readers still costs about **13.78 errors per hundred launches**. The standard calculation for a single photon and the proposed wide recording gate gives about **five**. This is a conditional prediction for an apparatus. It has not been observed here.

The geometry of overlapping arrival intervals simplifies a calculation about what receivers can infer. It assumes external control of the delay. It does not explain why light should minimize a distance, why a particular receiver fires, or why a transition transfers a fixed quantum of action. The next practical question is whether the controls can really hide route information. A finite menu of delays may give it away to a sufficiently accurate clock.
