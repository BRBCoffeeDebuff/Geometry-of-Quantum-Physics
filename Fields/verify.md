# 26U · Two ways to pass the same test

[Research record](README.md) · [Prior work and test design](verify-protocol.md) · [Proof and accuracy limits](verify-proof.md) · [Previous assumption](steering.md)

Suppose two sources always pass a test aimed exactly along the direction written on the label. Both always fail if you reverse it. **Must they agree when you turn the test partway?** We need this inference if a distant tag and a local preparation are to stand for the same wave in [the half-turn argument](steering.md).

Here is a way it fails in ordinary quantum physics. Put three distinguishable two-state systems at the receiver. Use the same analyzer on all three and report the majority vote. Both recipes use all three systems.

* Prepare all three along the marked direction.
* Prepare one along it. Put the other two in a singlet, a pair that always gives opposite votes when tested along the same axis.

![Majority votes at alignment, two distinct probability curves after a turn, and a wider range of possible answers allowed by the aligned test](verify.png)

Both recipes pass the aligned check perfectly. Now choose an angle at which one aligned system has an 80% chance of voting A. In the second recipe the pair cancels, leaving exactly 80%. In the first, all three or exactly two must vote A. That happens with probability $0.8^3+3(0.8)^2(0.2)=0.896$. **The same detector gives 89.6% versus 80%.** Both preparations are insensitive to twists about the original direction. They agree again at a right angle. Looking only at the endpoints and the middle would miss the difference.

## What does the distant station see?

Use the pair source of [26T](steering-proof.md#source-and-conventional-prediction) to supply the first system of the second recipe, and attach a local singlet. Keep all launches. The distant station's tag tells us which direction to use for comparison later. There is no feed-forward. Before joining the logs, the right station sees exactly the same distribution of **all eight vote patterns** for either choice of distant basis. Changing the receiver angle also leaves the distant totals unchanged.

A different check can reveal the extra systems locally. In a direct aligned run all three votes agree. For the other recipe two votes necessarily differ, even after ignoring the distant tag. This is a concrete reason to save the fine readings. The three-system model is an engineered control. It is not a claim that an isolated photon contains three votes.

## Which assumption was doing the work?

If the receiver genuinely has just two levels and passing selects a single ray, every perfect passer has the same quantum state. The [usual proof](verify-proof.md#when-verification-suffices) is short. In a more general theory one needs only that all perfect passers agree on every measurement of interest. Demanding this is a substantive restriction on the device. Repeating the same coarse test cannot establish it.

We used the same three right systems, three common rotations with a single setting, one two-outcome vote rule and no fitted constants. The preparation includes an internal correlation invisible to this rule at alignment. The ordinary amplitude calculation explains the difference. The sphere of directions alone misses it. No change in flight time or extra spacetime coordinate enters the calculation.

**Decision.** Drop the inference from one perfect check to equality of all preparations. The next question is narrower. Can the tagged waves themselves be forced to obey the usual angle law without assuming that they agree with any directly prepared wave?

[Simulation](verify.py) · [Counts](verify-counts.csv) · [Raw patterns](verify-patterns.csv) · [Figure code](verify_plot.py)
