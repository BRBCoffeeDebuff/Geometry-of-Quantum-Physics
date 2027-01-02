# One port and one amount

[One pulse](../ONE_PULSE.md) · [Previous guide](why-a-third-path-matters.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Can the same geometry explain which port receives light and why it gets one fixed amount?** We can now separate the question into three experiments. The first two have conditional geometric explanations. The last needs a further physical observation.

| Question | What to compare | What still has to be justified |
|---|---|---|
| Which port? | [Turn two unused paths](unusedpair.md) and compare the rate of each port together with a distant label. | The response must ignore how a setting was implemented. The assigned rays and remote source remain inputs. |
| Does it split? | [Count blank launches](positivemarks.md) or use [a smooth score](smoothsplit.md) on three simultaneous readings. | The relevant phase symmetries, alignment and total response must hold. |
| Does the amount vary? | [Try to read it twice](passedwave.md) and compare the outgoing waves on independent launches. | The first reader has to pass on a signal. The second must receive all its information through that signal. Both meters need calibration. |

## A mistake that three good histograms can hide

Imagine 100 launches, with the first meter moving 24 times, the second 24 times and the third 24 times. How often did anything arrive?

* It could have been 72 times, with one meter moving each time.
* It could have been 36 times, with two moving each time. Each of the three possible pairs occurs 12 times.

The first experiment has 28 blanks and the second 64. Both can keep **all** local statistics independent of a distant choice. [The explicit construction](positivemarks.md) even preserves the individual port rates for each distant tag. Throwing away blanks discards a decisive comparison.

![The two possibilities for a receiver with identical individual rates](positivemarks.png)

At alignment, a ray along one path leaves the wrong paths dark. That gives a starting point where sharing is excluded. A phase argument can keep the mean number of active ports fixed as we turn the analyzer. If the blank frequency also stays fixed, every nonblank launch still has one active port. The argument leaves the size of each deposit free to vary continuously.

## A small piece of optical holography

Imagine two arrows of the same length starting at the same point. The distance between their tips grows from zero to twice their length as we turn one arrow. The difference of the arrows can encode a desired amplitude.

Suppose we have three equal waves with total squared length one. Each arrow has length $1/\sqrt3$. Twice this is larger than the largest possible target amplitude, one. We can draw the three desired lengths with three chords. The surprising part is that the reference wave needed to subtract the second arrow can come from the **same light**. A phase change to the uniform part of the wave supplies the subtraction, exactly, because the wave before and after it has the same norm.

[The calculation](smoothsplit.md) gives two concrete controls for an experiment. One shifts phases on the individual paths. The other shifts only the phase of their uniform combination. For three paths, at most thirteen such operations can set any lossless analyzer. A single reference shift between phase banks can prepare any one target wave up to four paths. Five paths are a useful control because this short recipe can concentrate at most 96.8% of the power into one path.

This is ordinary optical holography and interference. The geometry concerns the possible wave amplitudes. The chord length is dimensionless after normalization. It supplies neither a physical distance travelled by light nor an elapsed time. A holographic theory relating a boundary to a spacetime region would need its own dynamics and tests.

## A pointer that barely moves

In practice it is difficult to tell zero from a small positive reading. Choose a reference amount $L$ and give a reading $q$ the score $1-e^{-q/L}$. Add the scores and subtract the score of the sum. The excess is zero for blanks and for a single active port. Two equal halves of $L$ give an excess of about 0.155. [This bounds sharing](smoothsplit.md) at an explicitly chosen resolution. The same phase controls can propagate a prediction for that average from alignment under weaker assumptions about individual meters.

## The remaining step

A meter might take the whole pulse and see a different amount every time. Suppose instead that it can record a reading and then release a wave for a second device. If that wave is always in the same pure state, how can the second device know whether the first reading was large or small?

It cannot, unless some other message reaches it. [Two independent copies of the outgoing wave](passedwave.md) give a way to put numbers on the argument. Perfect repetition of two amounts occurring 70% and 30% of the time limits the average squared overlap to 58%. The two readers can agree with 100% overlap if they share a hidden electrical signal. Independence and a complete inventory of the signal are crucial.

**Where we stand.** Conventional quantum mechanics gives a shorter calculation once we specify a single excitation, an energy eigenvalue and a passive detector. The geometric arguments explain which assumptions force particular parts of those predictions. They do not yet explain the quantum of action, the physical creation of the excitation, the permanent record or a universal clock. Multiplying all amounts and the calibration $L$ by four leaves the dimensionless comparisons unchanged. An independent physical relation between a measured amount and a measured frequency is still needed.
