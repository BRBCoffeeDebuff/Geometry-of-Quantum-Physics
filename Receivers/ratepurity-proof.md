# 32X · A bound that allows imperfect purity

[Instrument and example](ratepurity.md) · [Frozen comparison](ratepurity-protocol.md) · [Joint amplitudes](purity-proof.md)

## Statement

Keep the same chiral, free, equally spaced charge-one sector. Only one extra electron with no original vacancies is prepared. Allow any coherent orbital and any classical mixture. Modes $j\ge K$ are resolved with a sharp floor, the rest are inaccessible. The number herald preserves the modal state on the one-resolved subspace. Write $p$ for its probability, $\rho$ for the normalized visible single, $H=\|\rho\|_{\rm op}$ for its largest eigenvalue and $U=\operatorname{Tr}\rho^2$ for purity.

At $K=64$, **$p\ge.820$ implies $H<.71357$ and $U<.59123$**. The coefficients below give a general upper bound. It is a relaxation. No assertion of sharpness is needed. As $K\to\infty$, any sequence of these sources with $p$ approaching the unrestricted count maximum .8284995069… has $U\to0$. This includes sequences with unknown phases.

## One cell and one diagonal at a time

Let $A_r$ be the probability of no resolved quantum at grade $r$ and $B_n$ of one at grade $n$, as in [32U](longring-proof.md). Write $b=\max_n B_n$. The independent coordinates are the visible harmonic $j\ge K$ and residual grade $r\ge0$. Define a vector $V_n$ supported only on $j+r=n$, with entries $\sqrt{A_r/j}$. For $n<K$ it is zero. Otherwise its squared norm is $B_n$. A pure orbital $\psi$ produces the **unnormalized** joint vector $\sum_n\psi_n V_n$ on the single branch. Different grades are orthogonal. In particular $p=\sum B_n|\psi_n|^2$.

Take any unit product vector $u\otimes v$ in the visible and residual spaces. Put $h_n=|\langle u\otimes v,V_n\rangle|^2$. Two simultaneous constraints follow.

1. $h_n\le c_n=\max_{K\le j\le n} A_{n-j}/j\le1/K$. Each row and each column occurs at most once along this diagonal, and $\sum_{j+r=n}|u_j v_r|\le1$ by Cauchy–Schwarz. This is the single-grade Schmidt bound.
2. $\sum_{n\ge K}h_n/B_n\le1$ by Bessel's inequality for the orthonormal vectors $V_n/\sqrt{B_n}$.

The first constraint limits how much of one product can come from any one grade. The second limits their sum even for a broad orbital. No assumption that arbitrary assignments of these weights are physically possible is made.

## Add the measured rate

For every $t>0$ weighted Cauchy–Schwarz gives

$$
\left|\left\langle u\otimes v,\sum_n\psi_n V_n\right\rangle\right|^2
\le (t+b-p)\sum_{n\ge K}\frac{h_n}{t+b-B_n}.
$$

Put $z_n=h_n/B_n$. Maximize the right sum subject only to the previous constraints. Fill mass up to $c_n/B_n$ in decreasing order of $B_n$ until the total reaches one, using a partial last entry as needed. This works for every $t$, since $B/(t+b-B)$ increases with $B$. Moving any available mass from a lower to a higher weight never reduces the objective. Call the resulting sum $D_t$.

Maximizing the product overlap on the left gives $pH$, the largest squared Schmidt coefficient of the unnormalized vector. For a mixture the unnormalized reduced matrices add with their mixture weights. Their operator norm is subadditive and the right side is affine in $p$. Thus the **same** bound holds without any knowledge of the individual components. For a lower rate guarantee $p\ge p_0>0$,

$$
H\le h=\min\left(1,\frac{t+b-p_0}{p_0}D_t\right).
$$

Use any valid $t$ or the least of several bounds. This is deterministic optimization of a proof, not several experimental tests. For a trace-one state with eigenvalues at most $h$, shifting weight to larger eigenvalues increases the sum of squares up to the cap. With $l=\lfloor1/h\rfloor$ this gives $U\le l h^2+(1-lh)^2$. This function is continuous and increasing in the cap, including at reciprocal integers.

## Exact finite certificate

At $K=64$ the [rational calculation](ratepurity.py) uses $p_0=41/50$ and $t=1/64$. The recurrence in [32U](longring-proof.md) uses only rational operations. Evaluate through $n=256$, sort the nonzero grades and fill as above. The last grade used is 132, with $B_{132}\simeq.732019$. Its probability exceeds $B_{256}$ and all later probabilities since 168 is the peak and subsequent values decrease. This proves that the finite calculation covers the infinite ladder. The [tabulation](ratepurity-certificate.csv) is rounded for reading. The inequalities $H<71357/100000$, $U<59123/100000$ and the coincidence lower bound below are asserted with fractions before conversion to floating point. The grid of $t$ values includes the displayed rational. It can also be checked by setting the code's grid to that single exponent $-6$.

Two independent identical copies both pass with probability $p^2$. Their opposite-output probability conditioned on that input is $(1-U)/2$ by [32W](purity-proof.md). Equal mode-independent output efficiencies $\eta=.9$ give the following unconditional rate, counting every attempted pair.

$$
C=\eta^2p^2(1-U)/2\ \ge\ .11131.
$$

This is a lower bound on coincidences conditional on a rate premise, with **no conditioning of the experimental denominator**. Shared random shifts or source memory can invalidate the product-copy hypothesis.

## Limit for near-optimal sources

Here is a direct proof independent of the numerical certificate. Let $u_*=1+\sqrt e$. For any fixed small $\delta>0$ let $I_K$ contain the grades within $\delta K$ of $K u_*$. The probability gap outside $I_K$ is bounded below by some $g_\delta>0$ for all sufficiently large $K$. Indeed [32U](longring-proof.md) proves unimodality, convergence of the maximizing ratio, and convergence at the two endpoints to values strictly below the maximum. This avoids assuming a uniform approximation at arbitrarily large grades.

Let the rate deficit $b-p$ tend to zero. The orbital probability outside $I_K$ is at most $(b-p)/g_\delta$. In a pure orbital, the maximum product overlap of the contribution inside $I_K$ is bounded by $\sqrt{(2\delta K+2)/K}$ by the per-grade bound and Cauchy–Schwarz. Outside, the norm alone bounds it by $\sqrt{(b-p)/g_\delta}$. For mixtures apply the triangle inequality in the square-summed mixture components, or average the squared bound using concavity of the square root. Therefore

$$
pH\le\left(\sqrt{2\delta+2/K}+\sqrt{(b-p)/g_\delta}\right)^2.
$$

First take the large-ring limit, then $\delta\downarrow0$. Since $p$ approaches a strictly positive constant, $U\le H\to0$. This proves a genuine stability statement near the **count** maximum. It does not set the best rate for every prescribed intermediate purity, or prove the exact-purity ceiling is continuous at purity one.

## Attempts to break the result

[Direct checks](ratepurity-check.csv) construct the joint matrix rather than using the bound to generate the inputs. They include sharp grades, packets of several widths, phase translation, quadratic phase, complete dephasing and an exactly pure geometric case. The numerical finite-support tests at $K=16,37,64,256$ use positive-index grades up to $4K$. This truncation limits the challenges, not the rational proof. At $K=64$, for example, an aligned packet of standard deviation $0.08K$ in grade has rate .82703 and purity .16836. The upper bound is .33381. A wider packet at rate .76954 makes the bound trivial. The geometric construction remains compatible with purity 1. Translation leaves purity unchanged and erasing phases cannot restore lost purity in this basis.
