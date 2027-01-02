# A signal and the energy to write it

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [What the leading edge reveals](what-arrives-first.md) · [Index and replay](README.md)

**A lamp can have enough information to choose the right moment and too little energy to do what it chose.** Imagine asking a lamp to raise a tiny calibrated weight each time it reports a detection. The raised weight keeps the energy. Lowering it to run the next trial would return energy, so any such return must be metered.

## Try three turns

One unit of energy can raise one weight. The lamp starts with one spare unit. A split wave brings half a unit whenever this lamp is in use. Suppose the instructions tell it to raise a weight three times in a row.

| Active turn | Available with the new half | Cost | Left |
|---:|---:|---:|---:|
| 1 | 1½ | 1 | ½ |
| 2 | 1 | 1 | 0 |
| 3 | ½ | 1 | Short by ½ |

A lamp receiving a whole particle on each success has no such problem. A mains-powered lamp can fund the difference too. An ordinary flash of a display tells us very little about who paid.

## Why test a detector that misses half the pulses?

Choose a pair out of A, B and C independently on every launch. For one photon shared equally between the chosen pair and 50% absorption efficiency, either chosen lamp has a one-in-four chance to light. Half the trials are blank.

A classical imitation is easy. Draw one of four cards marked A, B, C or nobody before the pair is chosen. The named lamp lights if it receives light. The pair statistics are exact and the cards can be independent from trial to trial. Choosing the lamp has been separated from funding its work.

Now read 64 launches straight through. Find any stretch where a lamp's bill exceeds its half payments plus its entire spare unit. **The one-photon prediction is that 84.21% of these blocks contain such a stretch.** A detector limited to that budget cannot produce any of those records. The [exact result](paidpairs.md) proves that refusing only a mark the lamp cannot afford achieves the closest possible joint distribution in total variation. This statement concerns choices and all recorded flags, including every miss.

![Impossible records become common with repeated trials, even with a small average energy deficit](paidpairs.png)

Over a long series a supply averaging just **one extra unit per 52 launches** across the whole apparatus can fill the gaps if it can deliver energy whenever needed. Means hide large fluctuations. Check the local input on each trial, the largest usable reserve, every other way power can enter, and the actual net transfer for a mark. If only average input power is known, a randomly routed whole particle already gives a counterexample.

## What changed for the geometry?

We first tried to prevent the lamp from learning which other lamp was active. A clocked filter can hide a known delay by rejecting the part of the wave that changes. [The cost calculation](erasepath.md) found a decisive limit. Exact removal over an interval of possible delays extinguishes the entire transmitted field for a pulse with a lower frequency bound. Seven calibration points can pass even though the next one fails. The [earlier sharp slots](beforetail.md) are an ideal envelope model. Predicting what a real detector can resolve takes a separate physical account.

The energy bound survives even if we tell a detector the whole future. It uses just three running totals of bills minus income and the lowest previous value of each. It adds a store capacity and a payment premise to the two-path optical setup. Standard optics with a prepared photon and known absorption efficiency gives the count law immediately. Geometry simplifies the question of which histories are possible given a budget. It has yet to explain the payment unit, the production of a photon, or how a record persists. Minimizing a distance between histories and representing a wave by [boundary data](what-a-boundary-predicts.md) supply no missing energy.

## Evidence and next question

[67C](erasepath-protocol.md) and [67D](paidpairs-protocol.md) record prior work and the two comparisons before the runs. Seeds 67003 and 67004. The sum of the two stated primary false rejection bounds is below $3.2\,10^{-11}$ under their independent-trial or independent-block premises and separate error allowances. This excludes calibration failures, other studies and exploratory variants. The results are mathematical and simulated. The raised weight is an illustration.

How much must the division of energy vary from launch to launch if the lamps have only a limited store and the measured long-term division is equal? A lower bound on that variation would show what extra calibration would be informative.
