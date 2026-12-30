# 43U · Where one turn can come from

[Proof](turnclass-proof.md) · [Calculations and experiment](turnclass-check.md) · [Prior work](turnclass-protocol.md)

We previously supplied a rule. If every input dial makes one turn together, the output makes one turn at the same rate. Can we get by with less?

Start by requiring only that changing the common input phase preserves the **ray** of the output. A ray describes a state up to an overall phase. The output arrow can run ahead, fall behind or even move backward while staying on that ray. Count its net turns. That integer is the same for every input as long as the preparation varies continuously and never disappears.

**There are two ways to fix the number of turns in this model.**

* If the input and output have the same number of components, and different input rays always remain different, topology forces one net turn in either direction. It does not select the direction or the speed.
* Suppose instead that every choice of basis achieves the smallest possible total harmonic cost for the observed winding. A nonconstant ray map with two input components needs at least three output components to turn twice and at least four to turn three times. With only two output components, one turn in either direction is forced even without requiring distinct rays to remain distinct.

![The vector winding agrees with a measurement using ray triangles. Equal winding can hide an excess phase cost.](turnclass.png)

For a double turn the simplest example takes two input amplitudes $x,y$ to three outputs $x^2,\sqrt2xy,y^2$. Their total intensity is $(|x|^2+|y|^2)^2=1$. Each output carries two phase steps. Leaving out the middle term and renormalizing can hide the problem in one basis. A balanced splitter changes that.

At **one turn**, attaining the minimum also forces the phase to advance uniformly along a common rotation. The preparation then preserves lengths and is linear (or conjugate-linear for the other sign). Two input components need only the two bases of [43S](twomix.md) for this implication. The shorter proof counts which harmonics could supply a constant term and uses the fact that a single nonzero vector cannot point along every different output ray.

What can go wrong? The same output rays, even with exactly one winding, can acquire a phase that depends on the input. In the [worked test](turnclass-check.md) 8.70% of the readings move outside the intended ports with no change to any ray comparison. The reference and the minimum both do real work.

This replaces a one-turn assumption with conditions on dimension, phase equivalence and the cost of coherent control. It is a conditional explanation for a **dimensionless shift label**. The Hilbert space, coherent measurement and the physical scale converting the label to action are still supplied. The number of accessible output modes matters, including any unmeasured modes. Nothing in the proof forces nature to minimize this cost.
