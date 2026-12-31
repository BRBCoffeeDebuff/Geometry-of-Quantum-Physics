# 41F · A missing count for every group of modes

**If the source physically forbids two or more quanta, a bank with $r$ active modes must be blank on at least one trial in $r+1$, in probability.** For one mode, the best chance of a single quantum is half. For two, it is two thirds. The [shared-vacancy construction](several.md) reaches every one of these limits.

This is a sharper and simpler result than [41D](resolved.md) and [41E](several.md). It covers the same smooth free-stream mixers at any drive strength. An exact single every time is a special case of forbidding multiples, so one proof now disposes of both earlier questions.

![The maximum rises with the number of active modes. Phase coherence tightens the ceiling even for a single mode.](neverpair.png)

## Why a phase reference helps

Consider one accepted shape. Mix the filled and empty levels only halfway in probability, then use a balanced analyzer. The meter sees one quantum a quarter of the time. It also detects a repeatable mean field when compared against a reference. The squared mean is one eighth. Half the mean occupation is therefore in that repeatable field. The strongest possible single rate with that fraction is **one quarter**. Ignoring the phase gives only the weaker ceiling of one half.

An energy-selective operation can prepare a superposition of empty and one with the same repeatable fraction and twice that single rate. This separates two physical ways to drive a stream. It cannot decide between this geometry and quantum mechanics, which gives the same answers.

## Where the number comes from

In the simplest design two missing places have independent addresses among $r+1$ equal options. Matching addresses cost a blank. In the general proof, a forbidden second move forces all first moves to share one end. In disk coordinates that shared end uses up some of the available wave normalization. Orthogonality limits how efficiently the other ends can use what remains. The resulting bound agrees with the simple address picture, even for more complicated histories.

No finite string of single readings proves the absence of a rare double. The stated result assumes exact exclusion. A [weak coherent drive](neverpair-check.md) shows why applying the phase formula to a small observed double rate can fail.

[Shorter joint proof](neverpair-proof.md) · [Checks and proposed observation](neverpair-check.md) · [Screen](neverpair-protocol.md) · [Index](README.md)
