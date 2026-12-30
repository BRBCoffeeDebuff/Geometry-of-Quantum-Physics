# 45P · How far is a half-power wave from the original?

[Plan](../RESEARCH_PLAN.md) · [Screen](halfway-protocol.md) · [Proof](halfway-proof.md) · [Checks](halfway-check.md)

The [time drawing](route.md) compares entire histories of light. Here we give that drawing a very direct challenge. Compare a pulse with a copy that has the same timing, shape and phase but half its power. The field amplitude changes by the factor $1/\sqrt{2}$. The squared distance of the difference is just **8.58% of the original action**.

If two waves are hard to tell apart, a given receiver should find it hard to give them very different answers. Suppose this holds for each local detector even when we specify the state in which it was prepared. We will allow arbitrary coordination in advance. After that, the two detectors decide independently.

## The experiment in three settings

1. Send the whole wave left. Count how often that detector fires.
2. Send the whole wave right. Do the same there.
3. Split it equally. Count how often **both** fire.

For example, let each full rate be .8. Assume the squared overlap of each pair of binary response distributions is at least .75 after fixing the initial detector conditions. This is a dimensionless measure of similarity, with one meaning identical. Then the double rate at balance must be **at least 8.625%**. This is the best possible lower bound from the two equal full rates alone in the stated response model.

![Individual half and full probabilities .4 and .8 sit in the allowed region. The sharp double-click bound rises with the full rates and the strength of the overlap assumption.](halfway.png)

Here is the surprise. The ideal one-photon individual readings, .4 and .8, fit the shaded region. They have squared overlap about .832. Yet a one-photon input with loss alone gives **zero** doubles. If the two counters make separate decisions, each has to be capable of responding moderately often to the half wave on too many of the same launches. That is what the joint record exposes.

## Where this can fail

A bound checked only on average single rates leaves a loophole. Two [coordinated thresholds](quietshare.md) can reproduce both single rates and zero doubles. Some instructions then assign opposite answers to full and half power with certainty. They violate the stronger conditional similarity premise.

The missing physical step is important. In ordinary coherent-state optics a known pair of waves gives an overlap bound for any fixed detector. A single photon split between two arms is a joint preparation, and a laser pulse of the same mean energy is a different experiment. Our [7,500-launch design](halfway-check.md) would test a specified local explanation. Quantum optics already explains the expected records.

The calculation connects the distance in time to a number a pair of detectors could report. It still needs an action calibration and an assumption linking the boundary wave to each local response. It has not established that light minimizes a physical path through an extra dimension.
