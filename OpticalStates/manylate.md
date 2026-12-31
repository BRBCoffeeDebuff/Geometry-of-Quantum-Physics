# 58P · How often must the amount change?

[Proof](manylate-proof.md) · [Checks](manylate-check.md) · [Literature and protocol](manylate-protocol.md)

A meter says yes with probability 0.2 on empty, 0.8 on full and 0.5 on half. An unknown empty or full store can sit perfectly still through any number of readings. Suppose we know instead that it starts at exactly half and the meter always responds to the amount actually present. How much must a controller move to produce the same string of answers?

For three answers it must move at least **0.42 of a unit on average**, adding both changes without cancelling a reversal. The ordinary rule for updating our knowledge would move 0.492 if we made the contents follow it. Here is a cheaper rule.

- While still at half, toss a coin with a 60% chance to settle the question. On success choose empty or full equally, move there and give the corresponding no or yes answer.
- Otherwise give a random answer and stay at half. Once settled, use the ordinary noisy endpoint meter forever.

The answer while at half is still fair. One may equivalently generate it first and then decide whether to move. At most one jump occurs. This rule gives exactly the same chance for every sequence as the fixed but unknown binary store.

![The one-jump strategy and the more expensive probability trajectory](manylate.png)

Only adjacent pairs are needed to certify the minimum, even if the controller remembers everything. A long record therefore fails to show that the physical amount equals the changing probability. Ordinary quantum monitoring gives this label law with a single unknown occupation in the calculation. We have not explained why the source supplies a single excitation. Can we identify the cheaper imitation by recombining the two paths?
