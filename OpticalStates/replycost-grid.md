# 39S · Quantization comparison addendum

29 December 2026 UTC · [Fixed problem](replycost-protocol.md)

The preliminary search for a better 32-level staircase suggested effective strength 10.65. The original 32-level rule fails near there, and a fixed prior without a limit on the number of levels leaves a gap. Before attempting a sharper converse for a Gaussian position reading, checked one-dimensional quantization algorithms. [Doubchak et al., Algorithm 2 and Eq. (33)](https://arxiv.org/pdf/2409.06839#page=7) optimize indirect scalar thresholds on a grid. [Grønlund et al., Theorem 2 and Lemma 2](https://cs.au.dk/~larsen/papers/1dkmeans.pdf#page=5) give the Monge and monotonicity properties of one-dimensional squared-cost clustering. Treat both as established. Here a converse must include all continuous observation values and all possible sets of 32 responses.

Try a lower envelope of each likelihood. Work with a finite prior on 21 amplitudes including both endpoints. The observation itself is continuous. Account for every point between samples before applying a discrete optimization. Compare the fast computation with exhaustive predecessors on a smaller grid. As a control, allow arbitrarily many scalar reports and compare the two lower bounds. Neither scalar bound automatically applies to a different quantum measurement on the pointers.

~~~text
11 one dimensional optimal weighted quantization k means exact dynamic programming divide conquer Monge 1D squared error threshold algorithm Gronlund real line theorem O(nk)
12 site:arxiv.org quantization Gaussian mean finite outputs minimax finite likelihood lower envelope discrete approximation dynamic programming conditional means Doubchak Theorem nearest threshold
~~~
