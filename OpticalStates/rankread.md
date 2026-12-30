# 53E · Can a ranking explain the square?

[Proof](rankread-proof.md) · [Checks](rankread-check.md) · [Literature and protocol](rankread-protocol.md)

Imagine a reader with labelled lamps. On every launch exactly one lights up. We know how to prepare examples that light each lamp with certainty. We have a geometry for comparing waves with those examples. We want a rule for the other preparations.

Here is a proposed connection. Take several independent launches of the same wave. Ask for the same lamp every time. Compare this demand with a string of successes on a single fixed reference. **Whenever one whole string is a closer geometric match, it must be at least as likely.** Lengths on the two sides can differ. Nothing in the rule sets the probability of the reference.

This sounds modest but it has considerable force. Repetition makes small discrepancies in rankings easier to expose mathematically. Every chance must be the same power of its geometric match. The [sixth-turn minimum](sixthturn.md) selects waves on which those matches are just the magnitudes of the entries of one column. The column has squared length one. Probabilities must also sum to one. Together these facts select the square.

![Finite rankings bracket the ordinary probability and two trials distinguish a normalized fourth power.](rankread.png)

Take a wave with first component $\sqrt{.70}$. Twice in a row the overlap is .70. A balanced reference has overlap about .7071. A double success must be less likely or equally likely. The usual probabilities give .49 versus .50. Squaring the intensities again and rescaling to sum to one would give .714 versus .50, reversing the order.

This replaces an assumed quantum reader by a specific comparison law. The new law already implies a common power. It needs a physical explanation. A detector with memory can pass the rankings and get individual rates wrong. Lost records allow different powers. The argument assumes there is an outcome and does not tell us how one happens.
