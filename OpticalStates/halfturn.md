# What if the detector respects only a half-turn?

[Proof](halfturn-proof.md) · [Checks](halfturn-check.md) · [Literature and protocol](halfturn-protocol.md)

Imagine the clock makes a record so complete that turning the input halfway around would simply exchange pairs of possible records. The reader then compresses that information into one of three symbols. Must this almost invisible symmetry cost anything?

For the three-mode clock it costs a great deal. At mean order at most one half, the best such device makes **15.85%** mistakes. The direct three-port receiver makes **11.02%**. The half-turn condition concerns the intermediate record, which may have far more than three values.

![The two useful chords of the half-turn receiver and comparison with an unrestricted reading](halfturn.png)

Only the middle component changes sign in a half-turn. The other two stay fixed. This makes it possible to solve the problem using two-dimensional vectors and the sides of a triangle. Each side says which two symbols get exchanged. The best arrangement uses two sides that share one symbol. All three sides can help for some fixed inputs, but the two-side design wins when the source is optimized too.

The conclusion assumes three occupied phase orders, a trusted wave preparation and the standard measurement law. A classical model with access to the exact input direction could violate this limit too.
