# 59F · One meter must work on overlapping groups

[Proof](overlapcost-proof.md) · [Checks](overlapcost-check.md) · [Literature and protocol](overlapcost-protocol.md)

Suppose a box has eight inputs. We can light any three equally. If the meter knew which three were lit, it could tune itself to just those. But a single fixed meter must also handle the other 55 ways of lighting three inputs. A report about one path has to mean the same thing whenever that path is in use.

That extra requirement closes the [gap left in 59E](anyinput.md). With one third of the interference left, the smallest possible worst cost is **0.35979**. Knowing the illuminated group in advance had given a lower bound of only **0.33333**. A meter that occasionally announces one definite path and otherwise says nothing costs up to **0.58333**.

![Three of eight paths give the largest cost at one third interference](overlapcost.png)

**A short list is optimal for any finite number of paths.** In this example the meter should return a list of three paths two thirds of the time and four paths the remaining third. Each definite path is treated equally within a list. Some listed paths can be dark. The person interpreting the report uses the preparation to rule those out.

The trick in the proof is to imagine arranging the paths in a random order for each possible report. Paths that more often give that report tend to come first. For any illuminated group, look at its first member in that order. This gives a way to evaluate all the groups with the same calculation. The order exists on paper. It tells us nothing about which path a real pulse took.

The result settles a design question about recording changes in estimates. It also defeats a proposed explanation of a single outcome. Even when we demand that a meter work on every input, a fully resolved path or complete silence costs strictly more in the worst case for three or more paths at any partial loss of interference.
