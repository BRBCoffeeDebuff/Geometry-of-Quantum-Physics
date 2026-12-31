# How to check a distance without trusting an optimizer

[Reader](signspace.md) · [Proof](signspace-proof.md) · [Literature and protocol](signspace-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B signspace.py
OPENBLAS_NUM_THREADS=1 python3 -B signspace_plot.py
~~~

[Values and bounds](signspace-data.csv) · [Nearest sign laws](signspace-laws.csv)

Each row of the law table represents a sign list **and its negative** with the displayed combined probability. Each pair can be split equally. SLSQP chooses candidate weights, with an optional conditional-gradient refinement. The code evaluates fidelity by the singular values of the product of rectangular factors. It separately forms the effects, enumerates every actually successful input projector for each record and computes the achieved score. It checks every dual slack using $\max_s d_s^\dagger H^{-1}d_s$ in the upper-left correction. This gives a valid upper bound even at suboptimal weights in exact arithmetic. Numerical residuals include completeness, slack, score mismatch and the achieved-to-bound gap. The largest was below $3.5\times10^{-9}$ for tolerance $10^{-7}$. These floating-point checks are separate from the analytic proof.

A linear program tests exact membership of the real part in the sign polytope. A nonzero imaginary component rules out full membership independently. Seed 5031 supplies the real and complex held-out cases in three dimensions with four to six weighted directions. Repeated antipodes and orthogonal triples are perfect. A 90° phase offset in a single mode fools the real-only test. The plot marks cases that this control incorrectly declares perfect. For the trine the code uses equally spaced lines, one sign reversal away from the illustrated arrows.

The dimension here counts signal modes, with one further reference mode. The weighted Gram table determines this score up to unitary equivalence. Enumerating $2^m$ potential answers can be expensive. The distance formula simplifies the interpretation and gives an instrument. It is no general computational shortcut for arbitrary lists.
