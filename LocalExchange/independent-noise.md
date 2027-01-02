# Can one meter always use the same rule?

[One pulse](../ONE_PULSE.md) · [Previous guide](who-knows-the-angle.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine a signal split between two detectors. The last receiver we studied could use a message from the source telling it which rule to apply. Take that message away. Let the source vary the direction of polarization and let the detector independently vary the threshold for its yes answer.

**It works, with a catch.** There are infinitely many ways to choose those two distributions to get exactly the usual probability at every angle. They have to fit together precisely. We have no physical reason why a source and a detector would arrange that.

## One experiment that tells the stories apart

Turn the analyzer to the setting where the usual probability is 70%. Each of the two examples below gives exactly 70% plus answers over many launches in the mathematical limit. Their actual incoming split varies from trial to trial.

Now bypass the source and supply exactly 70% of the action on the plus side on every launch. In [one example](oneknob.md) the meter should answer plus about **83.7%** of the time. In the other, about **69.7%**. The difference is a calibration prediction about a programmable classical receiver. It relies on the meter using the same response during the bypass.

![Different meter responses to the same split, and the errors that appear if the devices are mismatched](oneknob.png)

## Why the fit is so delicate

Think of the measured angular curve as a sum of a straight line and successively finer ripples. Averaging over a tilted beam weakens each ripple by a particular factor. The meter contributes its own factors. To get a straight line exactly, at least one device has to eliminate each unwanted ripple completely.

* [One rule](oneknob.md) gives the source every other ripple to eliminate. The meter takes the rest.
* [The cutoff calculation](tiltedge.md) shows why the two kinds of noise cannot be entirely ordinary. Under the stated regularity conditions, they must meet at a particular angle and one density must grow without bound near that edge. The field strength stays finite.
* [The classification](switchdegrees.md) shows that some pairs of ripples can trade places. The first attempt required negative probability and failed. A different exchange worked. The allowed pairs in this class form a countably infinite family.

## What survived

One monotone receiver can work without being told the type of each pulse. The two random draws are independent. Their **distributions** still require a joint explanation. This is a precise distinction between dispensing with a communication channel and explaining the physical apparatus.

A geometric distance between wave histories does not yet provide these distributions. Neither does a boundary encoding of the wave. The conventional overlap calculation remains much shorter. We still supply the total action and require a single final recipient. No experiment here establishes an additional time direction or a difference from quantum mechanics.

The next useful test is a range of measurable incident polarizations that even irregular independent noise cannot reproduce. Such a test would avoid trying to resolve a mathematical divergence with a finite instrument.
