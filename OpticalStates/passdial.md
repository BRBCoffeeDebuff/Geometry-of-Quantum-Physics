# 44T · What a reference beam can tell us

Compare an unchanged beam with one that goes through an optical circuit. Turn a phase dial. Suppose every route through the circuit encounters that phase at least once and always in the same direction. The apparatus is passive, so the outgoing amplitude cannot exceed the incoming amplitude. A reference beam lets us read one signed component of that amplitude.

**Under these conditions the way a perfect match first deteriorates can force the whole fringe.** If the miss probability grows at most as a quarter of the squared phase in radians, then the circuit must behave like one pass in this comparison. We no longer need to require that the two signed components have unit combined length at every phase. The calculation forces it.

Why? Every trip adds phase in the same sense. At a perfect match the minimum possible rate of phase change is one turn per turn of the dial. If the observed component falls away slowly enough, the hidden component has no room to move faster. The two bounds meet. This is a consequence of [classical complex analysis](passdial-protocol.md).

![A five-delay intensity counterexample and narrow errors of almost optimal reference arms](passdial.png)

There are two traps. On the left, a different experiment puts the meter directly at one output of a five-delay device. This measures intensity. The two curves start with exactly the same bend, yet at 60° the device gives 63.75% instead of 75%. On the right we return to the reference experiment. Relaxing the exact local condition by even a tiny amount can leave a deep dip at a single angle. A bound on the **average** error survives.

The standard calculation combines amplitudes and squares them. For a balanced combiner the difference of the two powers isolates the real component of the response. That relation is the bridge used here. A generic detector need not implement it. We have a test of a specified apparatus, with no derivation of why light is counted in fixed units.

[Proof](passdial-proof.md) · [Tests and instruments](passdial-check.md) · [Research plan](../RESEARCH_PLAN.md)
