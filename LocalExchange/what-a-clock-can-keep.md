# Can the clock tell which turn it is on?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-clock-can-label.md) · [Research plan](../RESEARCH_PLAN.md) · [Proofs and replay](README.md#research-record)

At twelve o'clock the hands of a clock look the same at noon and midnight. A date display could resolve the ambiguity. Why would adding it cost anything?

Try a clock for light. Its dial has four positions and the source can launch a flash in five successive time slots. Label them **0, 1, 2, 3, 0**. On some runs the source sends a flash in just one slot. On others it prepares one wave spread coherently over two slots. The two contributions can reinforce or cancel when we delay one and bring them together.

We want the same receiver to answer two questions. **Which position did the flash come from? How well can we still see the interference?** The first score is the fraction of correct dial readings. The second measures how closely the phase in the report follows the variation of the interference as we change the source phase. The [recipe](datepairs.md) needs only four settings for each pair. Each mean score can reach one on its own.

## An experiment with one pair missing

First test the four slots starting at the beginning. Then test the last four. Each group can score at most 1.5 for the two questions together. Save the pair of slots furthest apart for later. No earlier preparation ever made those two contributions interfere with each other.

Suppose the groups together score 2.99626 out of 3. Predict what you will see when you finally put the first and last contributions together.

![Two groups of four slots overlap. The closer the score is to three, the more contrast must survive on the missing pair.](lastdate.png)

The corrected interference contrast on that pair must be at least **94%**. The arithmetic is short. Multiply the missing .00374 by 16, then subtract from one. [The proof](lastdate.md) compares what the receiver does when we exchange the first and last slots. At a perfect score of 3 those two slots give identical distributions of **all** reported data. There is no way to look up the visit, even in an extra column of the same file.

If we insist that the instrument always distinguish those visits, it must sacrifice about **.13335 points** out of 3. The [calculation and optical example](cycledate.md) use every intermediate slot too. Looking at the two ends alone could only prove a cost of .0625. This is a limit on a single shared measurement. Sending the detector a secret bit telling it which kind of question is coming can defeat the test.

## How much delay buys a good dial?

Now require the dial to be the actual arrival time reduced modulo four. Use a receiver whose whole arrival histogram moves by one slot when we launch one slot later. Split the incoming wave into paths of different lengths. Let paths with delays of zero, four and eight slots carry most of the power. These preserve the dial position. The weaker paths help waves sent at other separations meet and interfere.

![Nine delay paths can reach 1.43898 out of 1.5. Increasing the longest allowed delay helps most when the splitter is adjusted as well.](dialdeadline.png)

A [nine-path design](dialdeadline-taps.csv) predicts a correct dial reading 80.09% of the time and a phase score of .63809. Its sum of 1.43898 is the best possible with eight slots of allowed delay, even if we redesign the box completely within the stated measurement rules. Four time positions and one phase estimate are enough to check the score. To check the delay premise we also record the absolute output slot.

| Timing question | What the model requires |
|---|---|
| How wide is the distribution of arrival times? | With early and late reports allowed, a [sharp large-width calculation](dialwidth.md) gives a best score loss of about $5/(24\sigma^2)$ when the standard deviation $\sigma$ in slots is large. |
| How long is the wait in the worst case? | With only forward delays, the [smallest deadline](dialdeadline.md) for 1.49 is 26 slots. At 25 even an ideal receiver falls short. |
| How long do we wait on average? | The [large-mean cost](dialmean.md) is about $1.578/\mu^2$ for a mean of $\mu$ slots. Moving one report in a thousand much later can raise the mean without changing either score. |

We have reduced the design calculation to one real symmetric matrix. The largest eigenvalue gives the best score. The corresponding normalized vector gives the splitter amplitudes. With nine paths this specifies eight independent power fractions, eight relative phases to align, a fixed nine-port mixer and the slot duration. The ordinary wave calculation tells us to delay the amplitudes, combine them and square the results. The standard quantum prediction for one excitation gives those same normalized port intensities as the chances of the different records. Geometry helps us **choose** a design. It has saved no physical calibration or assumption about how one outcome happens.

## Why this matters for a quantum of light

A timing report and an energy receipt are different. If the detector records exactly the whole energy $E$ and each excitation has exactly the same known positive action $J$, the rule $E=J\omega$ would tell us the angular frequency $\omega$ exactly. Different frequencies would always leave distinguishable records. Timing a pulse relies on interference between frequencies.

[The continuous clock result](paymentclock.md) makes this tension precise. Assume ordinary quadratic event probabilities, a frequency-diagonal energy reading with the same law of action at every frequency and a clock that follows **every** time shift. Even a nonzero fraction of events priced at one exact positive action is incompatible with those joint readings. A hidden fixed action, energy rounded into bins, an external supply or a clock that works only over a finite range each needs separate analysis. This argument does not rule out a universal quantum of action.

Here is a [finite check](guessdate.md). Use eight equally likely, distinguishable launch times and an ideal flat spectrum. A calibrated reading dividing that band into 64 equal energy bins leaves at most 17.10% success in guessing the date, just above blind guessing at 12.5%. The [pair test](datepairs.md) reaches almost the same limit from the measured interference score in that example. A mixer port supplies a phase number. Calling it energy requires evidence about what the detector absorbed.

## What the geometry explains so far

* [Sliding histories past one another](what-sliding-loses.md) minimizes their distance over an unknown time origin. Two changes can have the same minimum distance and very different detectability. Which clock the apparatus shares with the source matters.
* [Filling a time boundary](what-one-delay-fixes.md) with the surface of least integrated squared slope gives a representation of wave action. It fixes no elementary amount per flash. The present tests need observations on the boundary only. They offer no evidence for a shorter physical path through another time direction or for a gravitational interpretation of the surface.
* [The original routing model](../PhaseRouting/FollowUp/README.md) can split action near a tie and its deposits scale continuously with amplitude. A sharper bound on timing cannot turn those deposits into one permanent click. We still need a physical account of the source, the action scale and the creation of a durable record.

## How much could go wrong in a test?

The following are upper bounds on false rejection from sampling alone if each proposed primary comparison is run once under its own stated assumptions. Every note links to the design recorded before simulation, the code, the data and the closest prior work.

| Test | What an excess would challenge | Sampling bound |
|---|---|---:|
| [64W](paymentclock.md) | The calibrated energy law together with the translating clock | $4\times10^{-17}$ |
| [64X](guessdate.md) | A common 64-bin reading and date guess | $e^{-64}$ |
| [64Y](datepairs.md) | A common measurement on single dates and pairs | $1.7\times10^{-17}$ |
| [64Z](lastdate.md) | The contrast predicted for the missing pair | .000127 |
| [65A](cycledate.md) | The cost of a visit bit | $3\times10^{-18}$ |
| [65B](dialwidth.md) | The phase bound from measured time histograms | $5\times10^{-10}$ |
| [65C](dialdeadline.md) | The eight-slot deadline bound | $e^{-40.5}$ |
| [65D](dialmean.md) | A fixed penalty for reports delayed by 32 slots or more | $e^{-36}$ |

Adding the bounds gives less than .000128 for any such false rejection, assuming independent launches within each test and all specified systematic budgets. Add the risk of calibration failure separately. Counts include missed, late and ambiguous records. The fitted networks, parameter variations and broken controls supply no extra experimental trials.

**One design failed an important check.** The original 65A threshold could miss even a detector given the secret bit once its allowed bias is included. A more sensitive threshold is a proposal for a fresh test. The simulated success of the first threshold cannot repair its power guarantee.

All eight investigations are mathematical or simulated. The first device to build for this deadline question is the eight-slot bank. Measure the time histogram of each input first, then randomize the single and paired preparations without changing the receiver. The most informative follow-up would add an independent energy measurement to the same records and check which interference survives.
