# 61T · A bound on hidden payment differences

[Index](README.md) · [Prior work and test design](range-protocol.md) · [Program](range.py) · [Data](range-data.csv) · [Checks](range-tests.csv) · [Precision](range-probes.csv) · [Replay](README.md#replay)

Suppose the meter has only two possible states behind its accepted mark. They might store different energies. Can their separation be much larger than the change we see in the mean when we vary the incoming wave?

**Sometimes yes.** In [61S](smallest.md) the mean stayed exactly the same. But on four modes, if every input succeeds more than one time in eight, a large separation has to show up somewhere in the means. For example, at a minimum success probability of 20%, at least **96.8% of the gap** must be visible as a change in mean between two suitably chosen inputs. The response need not be flat.

![Allowed minimum acceptance as a function of the fraction of the gap visible in the means, and two precision estimates](range.png)

## What the meter must reveal

Keep a common independently prepared mixed receiver and a closed isometry as in [61Q](mixed-ready.md). Count the entire accepted sector. Assume a sharp readout preserving this sector and two different energies $x<y$ there. Each occupies one direction. Let $A,B$ be the input effects for the low and high receipts, $G=A+B\succeq pI_N$ with $p>0$. Let $M=xA+yB$. For unit input $v$ the conditional mean is $v^\dagger Mv/(v^\dagger Gv)$. Its range over all inputs has width $D$. Put

$$
T=G^{-1/2}BG^{-1/2},\qquad W=\lambda_{\max}(T)-\lambda_{\min}(T).
$$

As the normalized vector proportional to $G^{1/2}v$ covers every direction, $D=(y-x)W$. Use a **lower** bound $p$ valid on the entire input space. A mean success rate over selected inputs does not suffice.

**Result.** For even $N$ the sharp inequality is
$$
\boxed{p\le \frac{4}{N^2(1+\sqrt{1-W^2})}.}
$$
Thus for $2/N^2<p\le4/N^2$, a certified upper bound $D_+$ implies
$$
y-x\le\frac{D_+}{\sqrt{1-(4/(N^2p)-1)^2}}.
$$
A larger $p$ rules out the two-direction model already. The conditional standard deviation at any input cannot exceed half this upper gap, since a binary distribution has variance $(y-x)^2 z(1-z)$ for high probability $z$. At $p\le2/N^2$ the example of 61S with slower coupling allows zero width in the means even at nonzero gap. There is then no bound on the energy scale from these data alone. If the energies coincide the gap is zero without defining $W$.

## Why the common ready state matters

Write the positive ready weights as $q_i$, with $Q=\operatorname{diag}(q_i)$. For each accepted direction $a=0,1$ put its amplitudes from ready label $i$ in row $i$ of $X_a$, multiplied by $\sqrt{q_i}$. Then $A=X_0^\dagger X_0$, $B=X_1^\dagger X_1$. The two physical output rows of the isometry each have squared norm at most one, so
$$
\sum_a\operatorname{Tr}(Q^{-1}X_aX_a^\dagger)\le2.
$$

Normalize by the same contraction on the input, $Y_a=X_a\sqrt p\,G^{-1/2}$. Their two input effects are now $p(I-T)$ and $pT$. With $R=Y_0Y_0^\dagger+Y_1Y_1^\dagger$, contraction gives $\operatorname{Tr}(Q^{-1}R)\le2$. By matrix Cauchy–Schwarz applied to $Q^{1/2}$ and $Q^{-1/2}\sqrt R$,
$$
\operatorname{Tr}\sqrt R\le\sqrt{2\operatorname{Tr}Q}=\sqrt2.
$$

Let $t_1\ge\cdots\ge t_N$ be the eigenvalues of $T$. Pad the spectra with zeros when needed. The vector with entries $p(1+t_i-t_{N+1-i})$ majorizes the spectrum of $R$. Indeed each summand has the same nonzero eigenvalues as its input effect. The largest $j$ eigenvalues of a sum have sum bounded by the two separate largest-$j$ sums, by maximizing the trace on a rank-$j$ projection. The full traces agree. Concavity of the square root now gives

$$
\sqrt2\ \ge\ \operatorname{Tr}\sqrt R
\ \ge\ \sqrt p\sum_i\sqrt{1+t_i-t_{N+1-i}}.
$$

Pair opposite terms. For $0\le z\le W$, $\sqrt{1+z}+\sqrt{1-z}$ decreases with $z$. Consequently for any $N$,
$$
p\le\frac{2}{\big[\lfloor N/2\rfloor(\sqrt{1+W}+\sqrt{1-W})+(N\bmod 2)\big]^2}.
$$
This gives the stated even result. The argument uses [established majorization and compression facts](range-protocol.md). Sharpness for odd $N$ is unresolved here.

**Separate bounds can miss this restriction.** Take $N=4$, $G=pI$, and $T$ diagonal with entries $0,t,t,t$. Applying the trace-square-root test separately to $A,B$ gives $p\le\min\{1/(9t),1/(1+3\sqrt{1-t})^2\}$. At $t=0.75$ it is actually stronger than the width-only bound. This attempted separation failed. At $t=0.73$ it permits 0.15, whereas the joint ceiling is 0.14851. The latter uses the fact that both directions draw on the same preparation. Retain both checks when the full spectrum is known.

## Equality and failure controls

For even $N$ choose diagonal $T$ with equal numbers of entries $(1+W)/2$ and $(1-W)/2$ in that order. Write $J$ for the permutation interchanging the halves, unrelated to a physical phase rotation. Use $X_1=\sqrt{pT}$ and $X_0=J\sqrt{p(I-T)}$. Each has the same row norms as the other. Choose $q_i$ proportional to those norms, dropping rows of zero weight. Unweight the rows of each $X_a$ by $1/\sqrt{q_i}$ and flatten it into one physical amplitude row. The two flattened rows have disjoint support. The squared norm of each is
$$
p N^2(\sqrt{1+W}+\sqrt{1-W})^2/8 .
$$
At equality both have norm one. The two corresponding orthogonal incident vectors can be rotated into the accepted states by the [61S interaction](smallest.md#the-conserving-interaction), completing the total with a residual energy on each branch. This constructs equality even under bare energy conservation with degenerate incident modes. A fixed finite total of course separately limits the payment gap.

A **third direction** destroys the inference. Use three orthogonal Bell rows instead of two on four incident modes, each accepting $I_4/16$. Give the three directions energies $1,2,3$ in units of $\Delta$, with residual energies $3,2,1$. Every wave gives total rate $3/16$ and conditional mean 2. The conditional variance is $2/3$ in squared energy units. Counting all hidden channels is essential.

## Finite precision on four modes

The [design](range-protocol.md) estimates two Hermitian matrices. On each trial use the success indicator and the score $(m-2)/2$ on success, zero on failure, with receipt $m$ in units of $\Delta$ and $0\le m\le4$. The latter observable has effect in the signed sense $S=(M-2G)/2$. Take the four coordinate inputs and equal-amplitude superpositions of each pair with relative phase 0 and $\pi/2$. The two superpositions give respectively the real and negative imaginary parts of the off-diagonal entry after subtracting the mean of the two coordinate readings.

Consider the nominal dataset with all success rates $3/16$ and all signed scores zero. A rate error at most $e$ yields an error at most $e$ on the diagonal and $2\sqrt2 e$ in magnitude on any off-diagonal. Thus $p=3/16-(1+6\sqrt2)e$ is safe by the row bound. Allow signed score error $2e$. Applying the row estimate twice to the spectral diameter gives $D\le 8(1+6\sqrt2)e/p$. At $e=0.002$ the resulting gap ceiling is **1.02871**. This misses the specified test of a gap of one.

A tighter estimate uses both extreme eigenvalues together. The Frobenius norm satisfies $\|S\|_F\le20e$ by summing squared entries. The spectral diameter of a Hermitian matrix is at most $\sqrt2$ times its Frobenius norm by Cauchy–Schwarz on its largest and smallest eigenvalues. Hence
$$
D=2\,\operatorname{diam}(G^{-1/2} S G^{-1/2})\le40\sqrt2 e/p.
$$
At the same error allowance we get $p=0.16853$, $D\le0.67132$ and the gap is at most **0.76689** in the chosen units. The refinement arose during the calculation. Freeze it before collecting any laboratory data. Both comparisons use the same simultaneous uncertainty region. For off-nominal readings take $p=\lambda_{\min}(\widehat G)-(1+6\sqrt2)e$ and replace $20e$ by $\|\widehat S\|_F+20e$. Reject a gap of at least one only when the resulting bound is strictly below one, or when the dimension model itself is impossible. If $p\le1/8$ this test is inconclusive.

For 4 million independent launches per setting allow absolute systematic errors 0.0005 and 0.001 for indicator and score, and sampling errors 0.0015 and 0.003. Hoeffding with outcome widths one and two gives simultaneous sampling failure at most $64e^{-18}<9.8\times10^{-7}$. Here the exponential uses Euler's number. Calibrate meter scale, acceptance, source support and all phase settings independently. Keep every trial and include missing events adversely. The **64 million** launches are an illustrative cost of bounding means. If individual energies are resolved, [61S's direct histogram](smallest.md#tests-and-limits) is much simpler. The third-direction example has precisely the nominal means. This protocol cannot establish a physical upper bound on the dimension from those means.

## Independent checks and assessment

The [program](range.py) constructs unweighted amplitude rows and sets their common scale by the actual operator norm. [Curves](range-data.csv) use 101 settings per even size, including rank-deficient endpoints. Matrix exponentiation checks three four-mode interactions. [Checks](range-tests.csv) use 300 random contacts per size at 2, 3, 4, 5, 6 and 8, with changed row strength, mixed preparations, generalized eigenvalues and independent direct probabilities. Seed 616037, target $10^{-8}$. One early check failed numerically when a spread of one rounded down by $4.4\times10^{-16}$ before a square root. If ready rank is below $N$ and $G$ invertible, both effects have a kernel so the two extrema are exactly 0 and 1. The program checks and uses that identity. [Precision checks](range-probes.csv) include all 65,536 corners of the individual score error box in the program and report both gap estimates against error.

**Assessment.** The finite bound survives variation in success probability. Inferring a payment from a large family of calibrated means is expensive. More importantly, the two-state cap remains an external assumption. The next question is whether **any** finite cap forces one payment when the response approaches the largest value it can support.
