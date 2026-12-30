# 45D · Can three paths tell us the chance of one click?

**Yes, conditionally.** Suppose different arrangements producing the same combined wave strength give the same chance of a particular detector event. Then two kinds of three-path checks force a simple rule. After correcting for the two endpoint readings, half the amplitude gives a quarter of the chance. An amplitude of $1/\sqrt2$ gives half.

This is a statement about a detector's response to a known optical signal. It gives no reason why every detector should ignore all the other information in the paths.

## Try drawing the two pictures

* **A sideways pair.** Draw an arrow to the right. Add equal arrows pointing straight up and down. Together the extra arrows cancel. With just one extra arrow the length comes from a right triangle. Open and close the paths separately. If pairs account for the whole reading, the response to the hypotenuse must equal the sum of the responses to the two legs, measured above background.
* **Three arrows pointing the same way.** They can use the full input. If pairs again account for everything, the response at full length is fixed by the responses at a third and two thirds of that length. Two applications of this rule extend the right-triangle result across the whole range.

The first picture turns addition of squared lengths into addition of chances. The second gets around the practical fact that the sideways paths use up input power. [The proof](thirdbeam-proof.md) doesn't assume a smooth detector.

![One excitation, a coherent pulse and a deliberately steep response, with the two checks on the steep response](thirdbeam.png)

## What can go wrong?

The green curve changes almost entirely at the bright end. A cancellation test can miss it by as much precision as we like. Three aligned paths expose it. Conversely, a response proportional to length passes every aligned test.

The orange and blue curves are ordinary quantum optics. A coherent pulse and a single excitation are different preparations. We chose them to have the same chance of a click at complete transmission. Halfway through the intensity range their click probabilities are **55.37%** and **40.12%**. A threshold counter can therefore fail a path-addition test for perfectly familiar reasons.

And even perfect path tests need another premise. Take two equal half-length arrows separated by 60°. Their combined length is $\sqrt3/2$. A hypothetical device that rotates each phase three times as fast sees the two arrows cancel. It passes every third-difference test but knows the difference between these two paths and a single arrow of the same resultant length.

[Derivation and finite check](thirdbeam-proof.md) · [Instrument and simulations](thirdbeam-check.md) · [Related work](thirdbeam-protocol.md) · [Live plan](../RESEARCH_PLAN.md)
