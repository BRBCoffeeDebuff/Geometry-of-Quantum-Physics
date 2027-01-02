# Two pencils on a time line

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](how-many-extra-reports.md) · [Reproduce the calculations](README.md#replay)

A reader who watches a wave crest can see its phase. A reader who watches the whole flash can also see **when the flash arrived**. Our earlier drawings rotated a hand around a clock face. This time we move the whole flash down a time line.

## A delay you could try to build

Put two pencils on a ruler. Pick the first position at random between 0 and 1 nanosecond, the second independently between 1 and 2. Let the whole pulse travel the extra distance corresponding to the first pencil. After the mixer, add the distance **between the pencils** on the route to receiver A alone.

Suppose the positions are 0.4 and 1.7. The extra delay to A is 1.3 ns. If the first position were 0.9 instead, we would use 0.8 ns on A's route to keep its arrival at 1.7. Choosing the two lengths independently would leave A's arrival correlated with the other three. Here the two final delays are independent by construction.

![The two time intervals and the predicted effect of losing part of a pulse outside the detector gate.](twotimes.png)

In the [seven-setting experiment](threecounts.md), four detectors watch the exits at once. Score one missing or extra mark as one mistake. A triple counts as two. We retain **every** launch. With the specified waveform and gate, a single photon at 95% efficiency gives about **five errors per hundred**. For a particular family of classical wave readers the lower bound is about **13.78**, even allowing up to four picoseconds of relative timing error between repeated paths. [Read the assumptions and the numerical test](twotimes.md).

## What can timing hide?

Picture the range of possible pulse times as a strip of paper. If a detector gets exactly the same waveform at exactly the same time in two different experiments, a reader with a fixed internal state must give the same answer. Put a line between the two points. A yes then covers both points. At either end of a strip a timing difference can leave a point with no partner. A reader can answer there independently.

This is why replacing time by a circle can be misleading. A circle has no ends. Two layouts can agree on the net delay around **every loop** and still have different numbers of unpaired arrivals. [See three examples](clockgraph.md).

## The rule that survived

Keep both repeated paths at A exactly matched for this part. For a fixed arrangement of the other delays, there is one duration $B$. If we vary the width $W$ of the random delay interval, the lowest possible average number of mistakes per launch is

$$
 \frac17\max\left(0,1-\frac BW\right).
$$

If $B=32$ ps and $W=1,000$ ps, the result is $(1-.032)/7$, about **13.83 mistakes per hundred**. The 13.78 above allows timing errors at A too. A zero lower bound need not mean the model reproduces **which** detector answers.

![One duration predicts a whole curve of best possible scores as the timing range changes.](countends.png)

[One finite diagram](countends.md) supplies this duration when differences are whole multiples of one tick. [The continuous argument](uncutclock.md) extends the rule to arbitrary real differences, in the sense of an infimum. The individual decisions of an extremely fast receiver can change under a tiny perturbation. Bounding the best score requires accounting for that error explicitly.

## What we learned about the larger question

The geometry here is a geometry of **possible arrival records**. An observer at the boundary of the apparatus can rule out some proposed explanations without following the pulse through its interior. The calculation uses the actual distances light would propagate in a delay line. It assumes the delays are selected by a controller. It supplies no evidence that a photon minimizes its distance in another time dimension or that a boundary description alone supplies a unit of action.

The conventional comparison is shorter. Square the four output amplitudes, then integrate the arrival distribution over the recording gate. The geometrical construction earns its place by explaining **why timing information can compromise the comparison**. A laboratory would still need to rule out changes in shape, loss and other visible signals from the delay mechanism. Even a fine digital delay grid can reveal the difference between two paths to an unrestricted reader. These results are proofs and simulations. There are no new laboratory data.
