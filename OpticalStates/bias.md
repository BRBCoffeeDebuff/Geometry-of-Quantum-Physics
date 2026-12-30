# 44L · The least a classical record must remember about a qubit

[Plan](../RESEARCH_PLAN.md) · [Prior work](bias-protocol.md) · [Proof](bias-proof.md) · [Checks](bias-check.md)

Imagine sending a direction to a friend. Your friend will be asked a yes-or-no question about it. You have to send your record **before you know which question**. For directions 60° apart the yes rate must be 75%. For opposite directions it must be zero. The task is to match the usual qubit law for every pair of directions.

There is a clever classical solution. Pick an arrow on the half of the sphere facing the requested direction. Bias it toward the middle in proportion to the cosine of the angle. Send the arrow. Your friend says yes if their test direction is in the half-sphere facing that arrow. This is the known Kochen–Specker construction. It is physically different from sending a qubit.

**Could a more economical classical record do the same job?** We measure economy by mutual information, the average knowledge about a uniform preparation gained from the complete classical record. The record can use continuous variables, shared randomness and an arbitrary decision process.

| Allowed directions | Information in the known construction | Lower bound from the argument here |
|---|---:|---:|
| A circle | 1.208801 bits | 1.208801 bits |
| The full sphere | 1.278652 bits | 1.278652 bits |

These numbers have been reported before. The [argument](bias-proof.md) seeks to prove that the lower bounds meet them for this precise model. This is a research result to check independently. It does not say that measuring a qubit reveals more than one bit, or that a classical transmitter can send a fraction of a physical bit on one trial.

![Cosine-shaped posteriors and finite lower bounds tending to the exact directional costs](bias.png)

## Why a hemisphere?

Think backwards from the record. Which original directions are still plausible? And for which test directions will the receiver say yes? One can add independent randomness to the record so that the receiver has a definite yes region occupying half the sphere, while preserving the comparisons used in the proof.

Give extra weight to close pairs of directions. For the same spread of plausible starting directions, the best way to score highly is to gather the most plausible ones around one pole and put the yes region around that pole too. A classical geometric inequality makes this precise. A sequence of increasingly selective comparisons then picks out the cosine profile. It gives a matching information bound without assuming the shape of the hidden record.

## What this explains

The [biased dial](region.md) can now be judged against all classical records of a specified kind. The cosine weighting is economical in a precise sense. This offers a reason to study that shape. It does not show that the physical source minimizes mutual information. We supplied the entire qubit table to solve this reverse problem. It cannot serve as a derivation of that same table or the missing phase rule for a real meter.
