# A circle for the payments

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-meter-can-change.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**We can test an important claim about a candidate unit of action with a bounded reading. The origin and universality of that unit are still open.**

Imagine a meter whose hand makes one turn for every unit received. Record how much action was actually paid, subtract the starting charge, then draw that number on a circle. Whole incoming units bring the hand to the top unless some action stays in the meter. With room for a fifth of a unit, the hand can fall at most a fifth of a turn short.

![Possible positions for the hand, and how an unequal split can miss the whole-unit arc](thirdturn.png)

Compare two equal pieces with three pieces of sizes 1/3, 1/3 and 4/3. Each independently chooses the small arm with probability 20%. Same mean. Same noise. But the three-piece model can put the hand a third of a turn away.

* [A third of a turn](thirdturn.md) gives a sharp threshold. Given the stated calibration, two violations in seven independent blocks of eight launches reject the specified whole-unit model. The power against this particular alternative exceeds 99%. A smooth split can slip through that single length.
* [The smaller arm](smallside.md) explains why a different comparison emphasizing large payments works on paper but becomes expensive. Both results can deal with memory. To infer the full allocation rule from these restricted readings, we still assume a high degree of spatial symmetry.
* [Two levels of evidence](stillcurve.md) shows how a source that decides when to stop can have whole amounts and still give the wrong allocation rule. Recovering the entire law from long-run statistics takes stronger assumptions or more measurements.
* [Which pulse was paid?](tagthepulse.md) returns to an independently trusted optical count source. With private settings we can check whether the meter pays the correct launch, even when the total distribution looks right.

### What this picture explains

The circle is a way to compare energy accounts. It represents arithmetic remainders. To identify it with a wave phase would require a physical coupling. The [geometric wave history](../ONE_PULSE.md) supplies a continuous action, and common optical angle changes supply a way to control intensities. We have no proof that light travels a shorter path through a second time coordinate or that an auxiliary boundary quantizes the detector.

The next step is to replace the assumption of endlessly interchangeable spatial subdivisions. Two successive uses of a splitter can send the same average amount to two very different paths. Checking whether those paths are interchangeable in law might do more than comparing their means.
