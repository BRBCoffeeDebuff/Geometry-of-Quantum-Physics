# 45B · Can random tilts expose a hidden oscillation?

Draw four arrows of length one. Tilt the first pair up and down by equal angles. Give the other pair a different tilt. Arrange their forward components to add to exactly one. Together they can replace a single arrow. There are infinitely many ways to do it.

Pick a number uniformly between −1/2 and 1. Make it the forward component of each arrow in the first pair. Give each of the remaining arrows the difference between 1/2 and that number. For example, two arrows pointing straight ahead and two tilted by 120° add up to one forward arrow.

**Varying this construction repairs the blind spot in the [fixed-angle test](fourcopies.md).** If a weak path interacts with a reference in the ordinary way, the interference oscillates once as a dial goes around. The replacement never changes that part of the reading. For any other number of oscillations, the root mean square change is at least 1.24 times the size of that unwanted component. The hardest case is four oscillations per turn.

![Different harmonics under fixed and randomized tilts and the bias from reusing a noisy measurement](tilts.png)

In our simulation, a rule with 882,768 oscillations almost fooled the earlier test. Under random tilts its discrepancy reached **14 percentage points** in root mean square. This is a deliberately constructed control. We have no evidence for such a detector.

Two qualifications matter. First, a real detector may distinguish the paths. We can shuffle the arrows and the identity of the single path to test that too. Second, a finite menu of precisely repeatable tilts can still be fooled. The mathematical guarantee uses continuous random angles and repeated independent launches at a chosen setting. Certifying the physical controls to that standard would be demanding.

What we learned concerns the shape of a pair's interference. We still need the magnitude of that interference, an explanation for which detector makes a record and a reason for the amount it takes.

[Proof and failure cases](tilts-proof.md) · [Counting experiment](tilts-check.md) · [Screen](tilts-protocol.md) · [Research plan](../RESEARCH_PLAN.md)
