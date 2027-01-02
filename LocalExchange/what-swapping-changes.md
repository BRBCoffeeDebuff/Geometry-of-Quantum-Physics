# Why swapping the wires matters

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Previous guide](what-one-receiver-gets.md) · [Studies and replay](README.md)

Suppose one of two lamps lights on every trial. Each lights half the time. Even the longest sequences have exactly the probabilities of independent coin tosses. Does that tell us the light came in indivisible packets?

**No. A continuous wave can reproduce that whole record in a particular two-setting apparatus.** The trick is to let one of the lamps start with half a unit of energy saved. We found a way to keep the trick going forever with the same total reserve. It reveals an experimental difference between moving the wires and changing the labels in a spreadsheet.

## Try two launches

One analyzer separates two incoming modes as they are. A second separates their sum and difference, normalized to conserve energy. A wave that goes entirely into one output of the first analyzer splits evenly at the second, and conversely. This is a 45-degree rotation in the plane of wave amplitudes.

Start with half a unit at A. The source guesses which analyzer will be used and sends a unit wave aimed at A for that analyzer. Only then choose the actual analyzer. Each lamp pays one unit of heat whenever it has enough.

| What happens | Arrival at A | Arrival at B | Heat paid by | Who has the next half? |
|---|---:|---:|---|---|
| Right guess | 1 | 0 | A | A |
| Wrong guess | ½ | ½ | A | B |

If the initial half had been at B, reverse the letters. The source learns the previous analyzer choice before preparing the next pulse. It can work out where the half now sits. An observer sees the analyzer and the payment, yet cannot tell whether the guess was right. With a fair initial choice of lamp and a fresh fair guess each time, the next payment remains unpredictable, even given all earlier results.

In conventional quantum mechanics one photon in the equally mixed pair of modes has state $I/2$. Any lossless mixer $U$ gives $U(I/2)U^\dagger=I/2$. Perfect absorption therefore pays one lamp with probability one half each. The calculation is shorter. The wave construction additionally needs a hidden readiness bit, information about previous settings, local storage, accurate optical control and a rule telling a lamp when and how much to pay. Both accounts take the unit as given.

## Predict what happens when the wires move

Physically swap the connections to the lamps on a launch. Where will the next half be relative to the lamp that just paid?

* With a correct guess the entire wave goes to the opposite lamp. It pays one. The original half stays put.
* With a wrong guess each receives half. The prepared lamp pays one. The other now has half.

Either way the remaining half is **opposite** the lamp that paid. If the next launch is unswapped, that opposite lamp must pay next. Record the physical lamp on both launches. The supplied photon law predicts a repeat half the time under the same choices. A software name change keeps the repeat probability at one half too.

![Efficiency boundaries and the exceptional swapped then unswapped pair](bankswap.png)

In 150,000 simulated pairs with both swap flags chosen independently and fairly, 18,917 pairs had the specified flag order and a repeat after software relabeling. Physical swaps gave zero for this rule. [The 128-pair control](bankswap.md#what-breaks-the-explanation) spells out the calibration needed to test that device. A repeat could expose this particular rule. It cannot exclude every wave explanation.

## What generalizes?

With $m$ distinct binary analyzers, the model can imitate the independent single-photon payment record up to absorption $2/m$ with fixed connections. If both physical connections are possible for every analyzer after launch, the limit is $1/m$. These are [exact boundaries for a stated class](bankswap.md), with finite reserves of unspecified size and information about previous settings. Loss means a blank and one unit of discarded light. Measuring which lamp discarded how much is a different experiment.

The reason is geometric. A unit wave can be perfectly aimed along only one incoming direction at a time. A long run of full payments to one lamp allows only a bounded total shortfall. Each distinct input direction that could route the whole pulse there has a cost in probability. [Count a shared direction only once](rayshare.md). Physical swaps double the list at a given lamp. The exact necessity argument uses rare runs, which can be too costly to observe.

## What would be worth building?

| Available measurement | What the calculation buys | Main cost |
|---|---|---|
| Total input over a block and heat at every receiver | [Repeated heating](repeatheat.md) can expose any fixed reserve, even at low positive absorption, by increasing the array size. | One example uses 2,048 receivers. [Four-way checks](phasepeaks.md) can miss dangerous correlations between phase settings. |
| Upper energy of each pulse | [A 32-receiver example](metered.md) works at 50% absorption. | The upper limit must apply on each launch. |
| Two heat totals and eight random phases | [Complete runs](twolamps.md) need 99,556 blocks under one common risk comparison. [Partial credit](heatchord.md) cuts this to 52,882. [Allowing a fresh aim after every launch](aiming.md) and bounding the best possible performance cuts it to 32,029. | The two-lamp design assumes 95% absorption, one unit of available reserve, tight energy calibration, and twelve launches per block. |
| Two individual heat readings on successive gates | [The two-gate control](bankswap.md) tests the specific half-unit mechanism. | Threshold response, information flow, loss and memory must be independently characterized. |

These are separate proposed experiments. Combining them on the same data would require a new error budget. A powered counter can use a small signal to release energy supplied elsewhere. A click alone cannot settle the energy question.

## Back to the geometry of time

[Distances between light histories](what-sliding-loses.md) can discard phase information that changes which output is bright. [A boundary calculation](what-a-boundary-predicts.md) can constrain timing while leaving the overall energy scale free. Here even every visible payment in a long sequence can hide where energy was stored. The same caution applies to a holographic description. We must specify which information the boundary retains and which physical resources it represents.

The strongest lesson is a limit on what one can infer. Neither minimizing a distance in a space of time histories nor matching an independent sequence of detector marks tells us why a particular amount of action is paid. Multiplying every energy and the threshold by the same factor preserves the entire construction. No new light path, universal action spacing or disagreement with quantum mechanics has been established.

The next question is whether the source can manage without learning **anything** about earlier analyzer choices.
