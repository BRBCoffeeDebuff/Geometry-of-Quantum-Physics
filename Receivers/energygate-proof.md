# 32S · Two energy-constrained timing laws

[Reader's example and test](energygate.md) · [Screen](energygate-protocol.md) · [Short-window operator](arc-proof.md) · [Exploratory extension](energygate-extension-protocol.md)

## The same energy reference for both sources

Use the charged ground state $F_1$ and measure energies above it in units $\hbar\Omega$. Add $\hbar\Omega/2$ to refer back to the original uncharged ground state. Keep one extra net electron. Assume linear dispersion, ideal current modes, and the same number-faithful covariant time measurement on exactly one neutral quantum. Let $a$ be the gate fraction and $p$ the probability of a single quantum **and** an in-gate report. The budget $B$ is an upper bound on the unconditional mean grade. Costs of preparing the electronic states with external hardware are additional.

For either source, every covariant clock gives the norm squared of a sum of harmonics times vectors $u_m$ of length at most one as its single-sector density relative to uniform measure. This follows from the Gram factorization in [32R](arc-proof.md). Mixed initial components may be stacked into a direct sum with square-root weights. This permits energy variation across launches subject only to the stated mean, even if a device has a different covariant response for each member of a classical mixture.

## I. No vacancies below the original edge

Write $\psi_m$ for the extra orbital, $m\ge0$. Normalization is one and $\sum m|\psi_m|^2\le B$. Level 0 is silent. The single amplitude at harmonic $m\ge1$ is $\psi_m/\sqrt m$ by [Schneider et al. Eq. (3)](https://arxiv.org/pdf/0806.0027) or [32Q](orbital-proof.md). Cauchy–Schwarz with weight $m+t$ gives at every angle, for $t\ge0$,

$$
\left\|\sum_{m\ge1}\frac{\psi_m}{\sqrt m}e^{-im\theta}u_m\right\|^2
\le\left(\sum_{m\ge1}(m+t)|\psi_m|^2\right)G(t)\le(B+t)G(t),
\quad
G(t)=\sum_{m\ge1}\frac1{m(m+t)}.
$$

This argument also applies after stacking, or simply by averaging the affine right side. The bound is uniform in the gate. The series converges absolutely for finite mean grade by the $t=0$ case. Define

$$
C(B)=\min_{t\ge0}(B+t)G(t).
$$

Then $p\le a C(B)$ for every width. **The coefficient is sharp** in the limit $a\downarrow0$. To see it, put $S=-G'=\sum 1/[m(m+t)^2]$, $H=G-tS=\sum 1/(m+t)^2$ and $D=H/S$. The derivative of the objective is $S(D-B)$. The weights proportional to $1/[m(m+t)^2]$ have mean $D$. Differentiating gives the covariance of $m$ with $-2/(m+t)$, strictly positive since both increase. At zero $D(0)=\zeta(2)/\zeta(3)=B_*\simeq1.36843$, and $D$ tends to infinity as shown below. This fixes the unique parameter.

* For $0\le B\le B_*$ take $t=0$, so $C(B)=\zeta(2)B$. Use $\psi_m=\sqrt{B/\zeta(2)}\,m^{-3/2}$ on positive modes. Put the remaining norm squared $1-B/B_*$ at zero.
* For $B>B_*$ solve $D(t)=B$. Set $\psi_0=0$ and $\psi_m=1/[\sqrt{mS}(m+t)]$. The budget and both inequalities are saturated at angle zero with the canonical clock.

A time translation centers the peak anywhere. Continuity gives the claimed limit of the optimal gate ratio by squeezing it between the integral for this fixed state and the pointwise upper bound. The extremal tail has finite first moment but divergent second moment for all $B>0$. Truncating it while restoring unused norm to zero approaches the bound. A uniform variance cap could change it.

For a particularly simple rigorous check at $B=2$, choose $t=1$. The series $G(1)=\sum(1/m-1/(m+1))=1$. Thus $p\le3a$ exactly, including for mixtures. The sharper numerical coefficient is 2.98734714. The gate need not reach the peak coefficient at finite width.

## Large budgets and finite cutoffs

From partial fractions $tG(t)=\log t+\gamma+O(1/t)$ as $t\to\infty$. At integer $t$ the left side equals a harmonic number and monotonicity sandwiches intermediate values. Integral bounds give $tH(t)=1+O(1/t)$, so $S=(\log t+\gamma-1+O(1/t))/t^2$. Hence $B=D(t)\sim t/\log t$ on the interior branch. Taking logarithms gives $\log t=\log B+\log\log B+o(1)$ and $BG(t)=1+o(1)$. Therefore

$$
C(B)=\log B+\log\log B+1+\gamma+o(1).
$$

The variational method and double-log phenomenon are standard in the [cited interpolation work](energygate-protocol.md). Keeping the zero orbital changes the low-budget branch here.

If only $N$ positive harmonics exist, $D(t)$ tends to $N/H_N$ with $H_N=\sum_{m=1}^N1/m$. Beyond that budget, maximizing the peak subject to normalization alone works. The coefficients are proportional to $1/\sqrt m$ and the ceiling is $H_N$. An early numerical attempt to solve $D(t)=25$ with 48 harmonics failed for precisely this reason. This is a real cutoff effect. Separately a constrained line search stalled in unscaled variables. Using energy coordinates $\sqrt m\,\psi_m$ gives two simple quadratic constraints and a linear objective. No new fit parameter was introduced.

## II. A directly prepared single at fixed mean grade

Allow a coherent single density quantum $f_m$ on $F_1$ without requiring a vacancy-free initial sea relative to $F_0$. The single sector starts at one step, so $B<1$ is infeasible. At $B=1$ only the fundamental works and $p\le a$. For fixed $b=B-1>0$, isolate the fundamental, remove its common phase, and write $g_k=f_{1+k}$, $k\ge1$. Then $\sum k|g_k|^2\le b$. The tail alone is exactly a Dirichlet wave of cost at most $b$. By [32R](arc-proof.md) and the triangle inequality on the time gate,

$$
\sqrt p\le \sqrt a+\sqrt{b\,\Lambda(a)}.
$$

For mixed sources the same bound follows in the stacked space. Set $L=\log(1/(2\pi a))$. This gives $p/a\le bL+2\sqrt{bL}+1+3b/2+O_B(L^{-1/2})$.

**First control.** Let $N$ be the integer part of $1/(2a)$. Set $g_k=\sqrt{b/H_N}/k$ through $N$, then zero. Fill out unit norm with a positive fundamental. This is possible for sufficiently large $N$ since the tail norm squared is at most $b\zeta(2)/H_N$. The mean is exactly $B$. In the centered gate $|\sum_{k=1}^N(e^{-ik\theta}-1)/k|\le N|\theta|=O(1)$, so the ratio is $bL+2\sqrt{bL}+O_B(1)$. Thus a fixed mean **alone** does not prevent logarithmic enhancement of the density relative to uniform time.

## III. Matching the constant term, exploratory refinement

This refinement was [recorded separately](energygate-extension-protocol.md) after testing the first control. Use the average amplitude on the gate. Put $s_k=\sin(\pi ak)/(\pi ak)$ and $\beta=\sum s_k^2/k$. The constant-vector Rayleigh quotient of the rescaled [32R kernel](arc-proof.md) gives

$$
\beta=L+3/2+O(a^2).
$$

Indeed averaging $e^{-ik\theta}$ gives $s_k$, the antisymmetric imaginary term integrates to zero and the log-sine correction is uniformly $O(a^2)$. Set $g_k=\sqrt{b/\beta}\,s_k/k$, which spends exactly $b$ above the fundamental. The tail mass $\alpha=\sum |g_k|^2\le b\zeta(2)/\beta$ tends to zero. For small enough $a$ add $f_1=\sqrt{1-\alpha}$. The squared mean of the demodulated wave is no larger than its mean square. Therefore

$$
p/a\ge(\sqrt{1-\alpha}+\sqrt{b\beta})^2.
$$

Matching the upper bound yields for the optimum over directly prepared singles at each fixed $B>1$

$$
\boxed{\sup p/a=bL+2\sqrt{bL}+1+\tfrac32b+O_B(L^{-1/2}).}
$$

Although this ratio diverges, **the probability still tends to zero**. These results concern a shrinking gate relative to a fixed period, not superluminal motion or timing beyond the reference clock.

The rising energy spread is calculable. Parseval on the normalized rectangular gate gives $\sum_{k\ge1}s_k^2=(1/a-1)/2$. Also $\sum s_k^2/k^2=\pi^2(1-a)^2/6$ by integrating the cosine series $\sum\cos(2\pi kx)/k^2=\pi^2(x^2-x+1/6)$ twice with zero slope for the fourth-order series at zero. The grade variance for this construction is exactly $b(1/a-1)/(2\beta)-b^2$. It is unbounded as the resolution increases. The [extension table](energygate-extension.csv) checks both moment identities by direct sums at larger widths. The column for the upper estimate uses finite cells for $\Lambda$ and is not a certified enclosure. Extreme widths test formulas only. The proof uses the exact norm bound.
