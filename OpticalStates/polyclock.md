# What does it mean to read an angle?

[Proof](polyclock-proof.md) · [Checks](polyclock-check.md) · [Literature and protocol](polyclock-protocol.md)

Printing three different angles on three output lamps says very little. A stronger statement is that when the input turns, the whole distribution of the intermediate reading turns with it. That statement can be imposed for every rotation, or just for a few special turns.

For the three-mode source, all the useful information about two opposite times fits in the first oscillation of each probability. Represent it by an arrow. If the instrument respects eight equally spaced rotations, these arrows come in octagons. Combining eight readings into three messages means adding arrows in three groups. The longest total comes from taking neighbors together, with groups as equal in size as possible.

![How three messages collect eight arrows and how the error depends on the rotation group](polyclock.png)

With three symbols, a triangle of possible rotations permits **11.02%** error. A quarter-turn symmetry forces **16.72%** or more. Full rotation symmetry forces **17.76%** in the same three-mode model. Six rotations actually do better than four, because six points divide neatly into three groups. Those symmetry requirements are not nested.

Adding labels that stay unchanged under rotation does not rescue the fully covariant model, provided the receiver still has to compress everything into the same three symbols. An unrestricted extra reading would change the question.
