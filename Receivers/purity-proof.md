# 32W · The visible single and the unread waves

[Reader's explanation](purity.md) · [Prior results and test design](purity-protocol.md) · [Threshold law](longring-proof.md)

## A weighted array of amplitudes

Take a normalized orbital $\psi_n$, $n\ge0$, adding one electron without vacancies below the original sea. Grade $n$ costs $n\hbar\Omega$ above the charged ground. Use the ideal linear edge with access to every harmonic $j\ge K$, and trace out every lower one. An ideal number test selects the **subspace** with exactly one resolved quantum. Do not learn which harmonic. Do not count low waves or make corrections based on them.

Let $A_r$ be the probability of no resolved quantum at grade $r$. From the [partition amplitudes](orbital-proof.md), the soft configurations of grade $r$ form a common vector of squared norm $A_r$ with coefficients $1/\sqrt{\prod_{m<K}m^{k_m}k_m!}$. Distinct grades are orthogonal. With exactly one resolved mode $j$ the extra factor is $1/\sqrt j$. In the basis of normalized soft vectors the joint amplitudes and reduced matrix are therefore

$$
M_{jr}=\frac{\psi_{j+r}}{\sqrt j}\sqrt{A_r},\quad j\ge K,\ r\ge0,
\qquad R=MM^\dagger,\qquad p=\operatorname{Tr}R.
$$

This matrix is Hilbert–Schmidt as an amplitude array, since its squared norm $p$ is a probability. The purity when $p>0$ is $\operatorname{Tr}(R^2)/p^2$. Its maximum 1 requires a product vector, equivalently rank one of $M$. For a fixed grade $n$ the matrix $R$ is diagonal with weights $A_{n-j}/j$. The residual energy records which frequency was seen. Each weight is at most $1/K$, so purity is at most $1/(Kp)$. Thus a fixed grade realizing the [32U optimum](longring-proof.md) has purity tending to zero as $K$ grows.

## The exact condition for purity

For $K=1$, only $r=0$ is available. Every nonzero single projection of a pure input has purity one, recovering 32Q. For $K\ge2$, $A_r>0$ for every $r$ because any number of fundamental quanta can remain unread. All the row and column factors are nonzero. Rank one of the infinite array is equivalent to every two-by-two minor vanishing and one entry being nonzero. We only divide individual entries, so no bounded inverse of the weights is assumed.

Put $h_d=\psi_{K+d}$. The remaining array is $h_{i+r}$, $i,r\ge0$, a Hankel matrix. If its first nonzero $h_d$ occurs at $d>0$, rows and columns $0,d$ have determinant $-h_d^2$. Hence $h_0\ne0$. The minors from rows 0,1 and columns 0,$d$ now imply $h_0 h_{d+1}=h_1 h_d$. The condition is precisely

$$
\psi_{K+d}=c z^d,\qquad c\ne0,\qquad |z|<1 .
$$

Sufficiency follows by multiplication. This is the elementary infinite version of the [known finite rank-one classification](purity-protocol.md). The entries below $K$ never contribute and can be arbitrary. A finite-support input can be exactly pure only if the visible tail has just its first entry. A linear phase in the grade shifts the time origin. Generic phases with the same populations destroy the proportionality.

For a mixed orbital input, write it as a convex sum of pure states. If the visible output is pure, every component with positive yield must contribute the same rank-one direction by positivity. Two consecutive output components determine $z$. Hence mixing does not raise the optimum. Heralding on the unread waves, encoding several electrons, or measuring the visible frequency and then preparing a new wave changes the problem.

## Yield among all exactly pure designs

Write $y=|z|^2$ and $S_K(y)=\sum_{j\ge K} y^j/j$. The highest yield for fixed $z$ uses no probability below $K$, hence $|c|^2=1-y$. The soft generating function is $\sum_{r\ge0}A_r y^r=\exp(\sum_{j<K,\ j\ge1} y^j/j)$. Summing the squared entries gives

$$
p_K(y)=(1-y)y^{-K}S_K(y)\exp\left(\sum_{1\le j<K}y^j/j\right)
=y^{-K} S_K(y)e^{-S_K(y)}.
$$

The endpoint $y=0$ gives $1/K$ by continuity. The other endpoint tends to zero. The mean grade is $K+y/(1-y)$. A voltage leviton starting at grade zero has weight $y^K$ on the relevant tail and yield $S_K e^{-S_K}\le1/e$. Removing the low grades is a new physical preparation, not a different voltage adjustment.

There is a unique maximum for $K\ge2$. Indeed $p_K(y)=(1-y)\sum_{d\ge0} B_{K+d}y^d$ with $B_n$ the fixed-grade single probability. The coefficients after the constant are successive increments of $B_n$, positive initially, then negative, with at most one zero at the change by [32U](longring-proof.md). The derivative has the same single change of sign in its coefficients. Dividing by the power of $y$ of its first negative term makes the derivative strictly decreasing in sign-test form on $0<y<1$, since positive terms have negative powers and negative terms nonnegative powers. Initial increase and the zero endpoint ensure exactly one root. Differentiation also gives the scalar equation

$$
S_K(y)=\frac{y^K}{K(1-y)+y^K}.
$$

## A fixed physical frequency floor as spacing shrinks

Set $y=e^{-t/K}$, $t>0$. At fixed $t$ the tail sum tends by decreasing Riemann sums to

$$
E_1(t)=\int_1^\infty e^{-tu}\frac{du}u,\qquad
p_\infty(t)=e^t E_1(t)e^{-E_1(t)}.
$$

For the maximum it suffices to bracket the unique finite stationary point. The limiting equation is $1/E_1(t)-t e^t=1$. Its left side increases strictly from zero to infinity. To check, put $I=e^t E_1(t)=\int_0^\infty e^{-x}/(t+x)\,dx$. Jensen gives $I>1/(t+1)$. Cauchy–Schwarz and integration by parts give $I^2<1/t-I<1/[t(t+1)]$. Thus the derivative $e^t(1/(tI^2)-1-t)$ is positive. At large $t$, expanding the integrand with an integrable remainder gives $I=1/t-1/t^2+O(t^{-3})$, so the left side diverges. Any two fixed positive values on opposite sides of the root eventually bracket the unique finite root. The Riemann error at bounded $t$ is at most $e^{-t}/K$, giving convergence of the maxima.

The root is about .526848154, with optimal yield **.5276125933** and mean grade divided by $K$ tending to $1+1/t\simeq2.89808$. The fixed-grade design maximizing count alone needs about 2.64872. The two optima have different energy requirements. Neither includes the work of the source apparatus or the converter. The 52.76% limit is for **exact** conditional purity at each finite spacing. It is not yet an upper bound for a source of approximate purity.

## How to test the visible state

For two independent normalized singles described by $\rho_1,\rho_2$ in common modes, the coincidence probability at a lossless balanced splitter with no internal mismatch is $(1-\operatorname{Tr}\rho_1\rho_2)/2$. On pure inputs this follows by squaring the antisymmetric part of their tensor product. Linearity gives the mixture result. For equal independent preparations the trace is the purity. With independent heralds of probability $p$ and per-output efficiency $\eta$, score $p^2\eta^2(1-\operatorname{Tr}\rho^2)/2$ per attempted pair. This assumes no false heralds or backgrounds before calibration.

For the geometric orbital the visible mode has intensities $w_j=y^j/(j S_K)$. An independent random shift uniform over a period diagonalizes each visible single and leaves all counts unchanged. The purity is then $\sum w_j^2$. A common unknown shift on both inputs does **not** have this effect. It preserves their overlap and violates the independent-mixture comparison. This distinguishes knowing an angle from sharing a phase operation.

## Verification

[Code](purity.py) constructs the reduced matrix by enumerating each leftover occupation through grade 12. It separately groups by total residual grade and uses singular values. [Checks](purity-check.csv) include $K=1$, finite-support tails, shifted phases, fixed grades, and a quadratic phase. Cutting the geometric sequence causes small but real impurity. At grade 512 the quadratic control at $K=4$ still gives about .20724 against nearly 1 for the translated case. The tolerance $10^{-9}$ concerns agreement between finite calculations. It is not a tolerance for replacing a finite tail with an infinite one.

[Finite optima](purity-data.csv) compare the root to optimizing a weighted average of independent count recurrences with an explicit omitted probability. [The limit](purity-limit.csv) uses both an exponential-integral routine and direct quadrature. [Simulated records](purity-record.csv) use random permutations via their sequential cycle lengths to obtain visible counts. A simulated grade is bookkeeping for a count, not an energy measurement on a coherent preparation. In the dephased interference arm the visible-label probabilities are truncated at 4,096 for simulation only. The omitted mass is bounded by $y^{4097}/[4097(1-y)S_K]$, below $10^{-54}$ at the chosen setting. The interferometer check is a synthetic prediction using the quantum splitter law.
