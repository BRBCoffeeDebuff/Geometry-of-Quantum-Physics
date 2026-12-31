# 55U · Which ports can recognize a common turn?

[Proof](flatports-proof.md) · [Checks](flatports-check.md) · [Literature and protocol](flatports-protocol.md)

An invisible phase turn should leave every power reading unchanged. With four paths, check each one alone and then check four equally weighted mixtures. If all eight power levels stay still, can a ninth port see anything change?

**It can go from completely dark to receiving everything.** The first two pairs of signals turn in opposite senses. Our four balanced mixtures happen to keep the two directions separate. A ninth port that brings them together exposes the full variation.

![Eight flat readings miss a port that swings from dark to bright. A small mixer change can reveal a very small variation in the original ports.](flatports.png)

We can make a stronger test. Give each path two real components. Try a proposed phase rotation drawn as a great circle of the whole input. Mix the paths with a list of real weights, using the same weights for the two components. Measure power at three equally spaced points on the circle for each mixture.

* For four paths, **six well-chosen mixtures** suffice in exact arithmetic if total power is known. Five can always miss a full swing. For $m$ paths the threshold is $2m-2$.
* Six poorly chosen mixtures can be almost useless in practice. A design using twelve readings per angle for four paths gives a simpler bound with error bars.
* With the successful test, every occupied pair rotates in the same sense. Either common sense passes. No power test of this kind chooses which we call positive.

The geometric picture is simple. Split a circular motion into two pieces turning opposite ways. Put both into one port and their separation changes as they turn. Its power oscillates. Enough different ports force any two nonempty pieces to meet somewhere.

**What did we already supply?** The real mixers treat the two entries in each pair identically. That identifies how one pair lines up with another. We recovered which circles are invisible *given that alignment*. The more fundamental question is whether we can recover the alignment from apparatus data that do not impose it.
