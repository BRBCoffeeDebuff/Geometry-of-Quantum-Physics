# 62O · The first missing bit bounds recoverable phase

[Index](README.md) · [Prior work and test design](veil-protocol.md) · [Program](veil.py) · [Data](veil-data.csv) · [Trace checks](veil-tests.csv) · [Refinement](veil-steps.csv) · [Replay](README.md#replay)

Send the same wave with either a plus or a minus sign between two input alternatives. In one alternative it writes no marks. In the other it flips a bit on each successive link. A lab can read the input label and the first seven bits. It can also collect the moving wave coherently.

**How well can it tell the signs apart?** Take a separate run with only the writing alternative. Find the probability that bit eight is still blank. The largest possible difference in a binary test between the plus and minus preparations is the **square root of that probability**. Access to bits nine and onward gives no improvement if bit eight is missing.

![Opposite input phases become indistinguishable to a fixed reader when escape succeeds. With trapping the accessible position can still carry a large difference](veil.png)

This is a special case of [known partial erasure and infinite apparatus arguments](veil-protocol.md). The interest here is that the cost of writing a mark controls the phase experiment through exactly the same threshold as in [62N](prefix.md).

## The cut in the record

Use two orthogonal labels carried with the wave. On each right hop apply the identity for label zero and flip the corresponding bit for label one, with the inverse on a left hop. The diagonal energy of each set bit is independent of the label. These are fixed Hermitian couplings. No label transitions occur. With all bits initially zero the joint state is
$$
\alpha |0\rangle|a\rangle|\varnothing\rangle+
\beta |1\rangle\sum_{n\ge0} b_n |n\rangle|1^n0^\infty\rangle,
\qquad \|\!a\!\|=\|\!b\!\|=1 .
$$
Here $a$ is free propagation and $b$ is the paid propagation in 62N. Both are evaluated at the same time. The input mixture uses the same branch probabilities and drops the cross terms. Compare the coherent and mixed cases by the largest difference of a single outcome probability over all binary tests. This is half the trace norm of the state difference.

Let $M+1$ be the first inaccessible bit. After tracing the missing bits, a cross term survives only if their whole string is blank, equivalently $n\le M$. The off-diagonal block is rank one with left vector $|a\rangle|\varnothing\rangle$ and right vector
$$
|v\rangle=\sum_{n=0}^M b_n|n\rangle|1^n0^{M-n}\rangle
$$
tensored with ready later accessible bits. Its singular value is $|\alpha\beta|\|v\|$. The Hermitian difference has two opposite eigenvalues of this magnitude. Thus
$$
D_{\rm mix}=|\alpha\beta|\sqrt{\sum_{n=0}^M |b_n|^2},\qquad
D_{\pm}=2D_{\rm mix}
$$
where the latter uses opposite signs of $\beta$. A balanced superposition of the two normalized label-tagged vectors with the known relative phase, projected onto the positive eigenvector, realizes the optimum when the norm is nonzero. It requires coherent access, including to the position and a phase reference. The contrast is a probability **difference**. With equal priors the best guessing probability is $(1+D)/2$.

If position is discarded but the label remains accessible, tracing it out of the spatial wave functions replaces $b_n$ in this norm by $\overline{a_n}b_n$. Orthogonality of the different accessible strings gives
$$
D_{\rm mix}^{\rm no\ position}=|\alpha\beta|\sqrt{\sum_{n=0}^M |a_n|^2 |b_n|^2}.
$$
Thus the contrast of that smaller observer goes to zero for every fixed prefix even when the paid branch is trapped. Free amplitudes on finitely many sites vanish. The contrast with position tends to zero for every fixed prefix and nontrivial input exactly when the recorded branch escapes. This is equivalent to the form test of 62N. With **complete access** the normalized branch vectors are available at every finite time, and the opposite equal inputs remain perfectly distinguishable. One can undo the evolution before reading the input if full reversal is available.

For a successful array the label and any fixed nonempty prefix alone therefore approach the mixture of the all-blank and all-set alternatives with weights $|\alpha|^2$ and $|\beta|^2$. The overall state remains pure. Its amplitudes were given at launch and the measurement rule was used throughout. No individual choice or physical destruction of coherence has been derived.

## What the two laboratories could compare

At time 60 with equal inputs on the [inverse-square example](prefix.md), the following entries are opposite-sign contrasts. Each observer has the first seven bits and the label.

| Total cost in hopping units | With position | Position lost |
|---:|---:|---:|
| 0 | 0.01328 | 0.000110 |
| 0.25 | 0.02237 | 0.000156 |
| 0.5 | 0.06537 | 0.000367 |
| 1 | 0.45684 | 0.001380 |

Run **python3 -B veil.py** here. [Full product spaces](veil-tests.csv) use direct partial traces and diagonalization for short arrays, gaps, signs and phases at seed 621231. The largest trace-distance error was below $3\times10^{-15}$. Global inverse evolution returned each prepared input. Randomizing the sign equally gave the mixture. [Longer lines](veil-steps.csv) were refined from 64 to 384 sites with a separate loss of position comparison. An earlier missing bit matters even if later bits are available.

For the four with-position settings fix the interferometric projector from separate branch calibrations. Use 10,000 trials for each sign per setting. Calibrate the spatial mode overlap, phase drift, missing bits, loss, time and gap uncertainty. With bias at most 0.005 per mean the eight sampling errors fit within 0.025 except with probability at most $16e^{-12.5}$. Reject a predicted signed difference at absolute error above 0.060. The smallest two contrasts are unresolved at that accuracy. A contrast above the optimum challenges the assigned access or dynamics. A low one can also mean a bad recombiner. A sign-randomized control predicts zero. The comparison needs no remote setting. An ordinary quantum instrument predicts all of these results.
