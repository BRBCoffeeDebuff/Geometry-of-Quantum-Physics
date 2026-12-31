# 37L · One reproducible reading can fix the whole energy ladder

[Plain account](again.md) · [Prior results](again-protocol.md) · [Calculations](again-check.md)

## Two bounded quantities

Use the [one-mode optical assumptions of 37K](split-proof.md#statement). No sharpness, pre-existing energy spectrum or variance of the energy report is assumed. Fix $s>0$ and write $U=e^{-sY}$ for any finite nonnegative report $Y$. It suffices to collect the same set of direct and split records and compare two averages, for $U$ and $U^2$. Assume the split identities on a neighborhood of complex amplitudes with a quiet blank and identical independent copies. Then [37K Eq. 2](split-proof.md#short-proof) gives

$$
B=\int e^{-sy} E(dy)=a^N,\qquad C=\int e^{-2sy} E(dy)=b^N .
$$

Here $a,b$ are the first two moments of the score on $|1\rangle$ and $N$ is the occupation number in the optical representation. Thus $0<a\le1$ and $a^2\le b\le a$. The case $a=1$ reports zero on every input. For the rest suppose $a<1$.

**Claim.** Suppose a preparation gives one fixed score $u\in(0,1)$ with certainty, or a sequence of preparations has mean squared score error about this same $u$ tending to zero. Then the meter is the sharp spectral measure of

$$
Y=cN,\qquad c=-\log(a)/s.
$$

This is a statement about the reports on the one-mode domain. They have spacing $c$ in calibrated units even if the particular reproducible amount is a higher multiple of $c$. The existence of this preparation is additional physics. A reliable blank alone gives no result.

## Uniform obstruction to imitating a fixed nonblank reading

On any number state $n$ the expected squared error is

$$
r_n(u)=b^n-2u a^n+u^2=(a^n-u)^2+b^n-a^{2n}.
$$

For $n=0$ this is $(1-u)^2$. For $n\ge1$, $b^n\ge (b/a^2)a^{2n}$. Completing the square in $a^n$ gives $r_n(u)\ge(1-a^2/b)u^2$. Both operator moments are diagonal, so the error on **any** preparation, including a coherent superposition, satisfies

$$
\mathbb E(U-u)^2\ \ge\ \min\{(1-u)^2,\eta u^2\},\qquad
\eta=1-a^2/b. \tag{1}
$$

Thus the claim's premise forces $\eta=0$. The standard [two-moment theorem](again-protocol.md) now applies because $C=B^2$. Directly, on every number row the score has zero variance and equals $a^n$ with certainty. Every score event has an effect with diagonal entries only zero or one. Positivity of that effect and its complement fixes its action on each basis vector. Strict monotonicity of the score recovers the claimed measurement. In particular a limiting interior $u$ must belong to $\{a^n\}$, whose only extra accumulation point is zero.

## Reading twice without preparing a known number

Let an arbitrary first procedure produce a valid label and a state of this oscillator. Give the oscillator to a fresh instance of the tested meter with its electronics independently initialized. The second device may receive only the represented state, with the same measurement law regardless of the first answer. The state can depend arbitrarily on that answer. In particular the argument allows feedback that prepares a new state in the same mode. For continuous labels assume a conditional state description as in ordinary measurement theory.

Let $U_1,U_2$ be the two scores and compute on the entire ensemble

$$
T=\mathbb E(U_2-U_1)^2,\qquad W=\mathbb E\min\{(1-U_1)^2,U_1^2\}.
$$

Condition on the first result to apply (1) and then average. Since $0\le\eta\le1$,

$$
T\ \ge\ \eta W . \tag{2}
$$

In particular one preparation with $T=0$ and $W>0$ suffices. A fresh copy that always gets the first finite nonzero amount right cannot obey the two split laws with a random step. This need not be a repeatable instrument on all inputs. Conversely sharp effects alone do not make a destructive instrument repeatable.

As in [26M §3](../Fields/energy-proof.md#3-a-one-brightness-test-allowing-all-higher-conversions), if $a,b$ are already known exactly from optical calibration, equality $b=a^2$ can be tested directly. The repeat measurement is an alternative operational assumption and a consistency check, not a logically necessary extra measurement. Equation (2) is useful when agreement and independence have a more direct physical justification than exact moment calibration.

## Finite errors

Suppose the actual two moment operators differ in norm by at most $\epsilon_1,\epsilon_2$ from $a^N,b^N$, respectively, with $a^2\le b\le a$. It is sufficient to have expectation error bounds on the preparations actually used for the repeat. Since $(U-u)^2$ has expectation determined by $C-2uB+u^2I$,

$$
\eta\ \le\ \min\left(1,\frac{T+\epsilon_2+2\epsilon_1}{W}\right) \quad (W>0). \tag{3}
$$

Use an upper bound on $T$ and lower bound on $W$ including flags and calibration uncertainty. If this yields $h<1$, the ideal one-row score variance obeys $b-a^2\le a^2h/(1-h)$. Under the operator norm premise the actual one-row mean squared error about $a$ is at most this plus $\epsilon_2+2a\epsilon_1$. For any fixed $n$ the corresponding bound is $a^{2n}[(1-h)^{-n}-1]+\epsilon_2+2a^n\epsilon_1$. A report differing from $cn$ by at least $\Delta$ costs squared score error at least $a^{2n}(1-e^{-s\Delta})^2$. This gives a row probability bound by division, clipped to one. Large $n$ and near-blank or very large first readings make the guarantee weak. Nothing bounds an unbounded mean energy from these bounded errors alone.

**Caution.** A finite sample of coherent states is not an operator calibration. The unitary counterexample at the end of [37K](split-proof.md#where-the-assumptions-matter) can also reprepare its own eigenvectors and repeat perfectly. If $B,C$ are controlled only on a finite subspace, applying (3) to possible states outside that subspace needs a separate tail estimate. The formula is conditional on actual error bounds.

## Why the second score is doing work

Set $s=\log 2$ in fixed units. Read each even number unchanged. On odd $n$ report $n-1$ with probability $1/3$ or $n+1$ with probability $2/3$. Prepare the even number reported. The fresh device then agrees exactly. Yet the first score has expectation $2^{-n}$ on **all** rows and passes the first split test. Its second moment on $n=1$ is $3/8$, and on $n=2$ is $1/16\ne(3/8)^2$. The second split test fails. The mean on odd inputs is $n+1/3$, so this is a counterexample when only the single-score and repeat conditions are imposed. It does not preserve a separately supplied mean calibration on all inputs.

An unmonitored classical wire that copies the first answer can break (2) even with perfect split tests. A hidden degree of freedom in the returned system can play the same role. These failures locate the strong assumption in identifying the system passed to the fresh meter. No claim follows about a permanent record or energy provenance.
