# 35V · What would it mean to forget a phase?

[Proof](scramble-proof.md) · [Experiment and limitations](scramble-check.md) · [Research plan](../RESEARCH_PLAN.md)

Send two units of light together through a balanced splitter. Let the two paths meet at another balanced splitter. Before they meet, turn one wave through a randomly selected angle. Does this give the same final readings as preparing definite amounts in each path with the same chances?

If the answer is yes, **a wave calculation explains why two identical photons arriving separately leave together**.

## Try it with two units

1. With the phase set to $\theta$, the fraction of wave power at one output is $(1+\cos\theta)/2$. For two units from one original source, the [one-input rule](order.md) gives a probability $\sin^2\theta/2$ that the final readings split. Average over the four quarter turns. The result is $1/4$.
2. Now actually prepare two on the left, one on each side or two on the right with chances $1/4,1/2,1/4$. When both start together on either side, they split half the time. Those preparations alone account for $1/4$ of all launches.
3. If the two procedures agree, the preparation with **one on each side** cannot contribute any splits. They must leave together.

Give the two separately prepared photons different polarizations. The agreement fails. The intermediate energy histograms are unchanged. The equivalence requires physical control over what could distinguish the paths.

## Three units show why the phase matters

[The earlier three-port test](reverse.md) allowed two rules with identical individual energy histograms. Randomizing a phase and comparing the two source procedures can tell them apart. Any equal pair among the three input powers hides the difference. The best choice here sends **78.87% and 21.13%** to two inputs and leaves the third empty.

![Power fractions that expose or conceal the three-port ambiguity. The dark regions show a larger difference.](scramble.png)

Use four quarter turns again. [Three equally spaced angles](scramble-phases.csv) can accidentally give the correct value of one comparison while other probabilities are wrong. The [proposed test](scramble-check.md) compares 60,960 launches from each preparation, subject to demanding calibration. A direct comparison of the two proposed tables takes fewer launches.

## What this establishes

For a fixed finite number of units and paths, sufficient versions of this preparation equivalence force the full ordinary boson counting rule. The [calculation](scramble-proof.md) starts from one populated source, classical addition of phase arrows and a law for the energy distribution from one input. It also needs those rules to work through an entire recombining network.

The phase comparison is an **extra physical premise**. Quantum theory already explains it by averaging away the interference terms between different input occupations. The conditional argument helps locate exactly what information the apparatus must forget. It gives no mechanism for a unique irreversible result, and no measured disagreement with standard physics.
