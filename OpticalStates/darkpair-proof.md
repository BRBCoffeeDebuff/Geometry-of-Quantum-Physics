# Exact exclusion, analytic response and four optical settings

[Explanation](darkpair.md) · [Literature](darkpair-protocol.md) · [Numerics](darkpair-check.md)

## The assumption that matters

Set $x=(1+\cos\psi)/2$ in a passive interferometer. For each pre-existing, setting-independent paired instruction $Z$, take local click probabilities $p(\psi,Z),q(\psi,Z)$ with independent residual decisions. Here both variables are **click** probabilities. Write $L=\mathbb E p,\ R=\mathbb E q,\ C=\mathbb E[pq]$. A strictly local power-only response is included. Allowing both quadratures of phase actually enlarges the class. No inference about conditional harmonics follows from a sinusoidal mean.

Suppose the conditional curves are real analytic on a connected open domain containing the scan, or on the phase circle. If $C=0$ throughout a nonempty open interval, take a countable dense subset. Nonnegativity forces $pq=0$ there almost surely simultaneously. Continuity and analytic continuation give $pq=0$ everywhere for almost every pair. Thus at least one member is identically zero, and
$$
 L(0)+R(\pi)\le1 .
$$
For ideal marginal shapes $\eta_L x,\eta_R(1-x)$ this is also sufficient. With probabilities $\eta_L,\eta_R$ enable only the corresponding lamp with conditional curve $x$ or $1-x$, leaving both off otherwise. The 50% threshold for equal efficiencies is exact within this model. It does not follow from smoothness alone.

## A finite frequency ceiling

A nonnegative trigonometric polynomial of degree at most $n$ has at most $n$ distinct zeros per period unless identically zero. Each zero uses at least two of the $2n$ roots counted with multiplicity after clearing negative powers. Thus $2n+1$ distinct settings with zero doubles suffice. A uniform grid with $2n$ points can miss every double if its origin is chosen unfavorably. Put the roots of $P$ at angles $\pi+\delta_j$, $\delta_j=(j-(n-1)/2)\pi/n$, $j=0,\ldots,n-1$. Normalize $P(1)=1$. Use $p=|P(z)|^2,q=|P(-z)|^2$, $z=e^{i\psi}$. A conjugate pair has product modulus proportional to $|\cos\psi+\cos\delta_j|$, largest at zero, and an unpaired root at $-1$ also peaks there. Both are probabilities. Both bright endpoints are one but their combined root set is the indicated uniform grid. This demonstrates possible aliasing, not minimality among all adaptive designs.

For a quantitative bound use $2n+1$ equally spaced phases. The average of $pq$ is the constant Fourier coefficient. Factor $p=|P|^2,\ q=|Q|^2$ by Fejér–Riesz, degrees at most $n$. Put $A=p(0)$ and $B=q(\pi)$. Factoring into roots and applying $|z-r|\le2\max(1,|r|)$ at unit modulus gives $\sqrt A\le2^n M(P)$ with $M$ the geometric mean modulus by Jensen's formula. Similarly for $B$. Geometric means multiply and are bounded by quadratic means. Alternatively [Boyd's bound](darkpair-protocol.md) gives $\|P\|_\infty\|Q\|_\infty\le c^{2n}\|PQ\|_\infty$ with $c=\exp[(2/\pi)\int_0^{\pi/2}\log(2\cos(t/2))\,dt]$. Bound the last supremum by $\sqrt{2n+1}\|PQ\|_2$ by Cauchy on the coefficients. Use normalized circular means. Averaging and using $AB\ge A+B-1$ yields
$$
 \overline C\ge [L(0)+R(\pi)-1]_+
 \max\left(16^{-n},\frac{c^{-4n}}{2n+1}\right).
$$
These general constants are conservative.

## Sharper for one harmonic

Now use just the mean $C_*$ of the two balanced coincidences at $\psi=\pm\pi/2$. Then
$$
 C_*\ge\frac{[L(0)+R(\pi)-1]_+^2}{4},\qquad
 C_*\ge\frac{L(0)+R(\pi)-L(\pi)-R(0)-1}{4}. \tag{1}
$$

For the first, each probability in $[0,1]$ of degree one is a convex combination of constants 0, 1 and a full-visibility curve $(1+u\cos\psi+v\sin\psi)/2$ with $u^2+v^2=1$. This follows by taking twice the amplitude as its weight, with nonnegative leftover constant weights. Expand each pair as a product mixture. For two full-visibility curves use $(u,v)$ for the first and $(-s,t)$ for the second. Their balanced mean product is
$$
 (1+vt)/4\ge(u^2+s^2)/8\ge(u+s)^2/16.
$$
The first right side of (1) uses the positive part of $(u+s)/2$ squared and divided by four. A constant zero gives a zero bound and a constant one satisfies it directly. Jensen applied to the convex positive-part square proves the result for mixtures and hidden records. At equal bright rates $r\ge1/2$ it is attained with $u=s=2r-1$, $t=-v$. These extremizers allow phase sensitivity. For $r<1/2$ the disabled-lamp mixture suffices.

For the second inequality write $D=p(\pi), E=q(0)$. The sine coefficients have magnitudes at most $\sqrt{AD},\sqrt{BE}$ by nonnegativity. Averaging the product at the two quadratures cancels the terms linear in those coefficients, leaving at least
$$
 \frac{(A+D)(B+E)}4-\sqrt{ABDE}
 \ \ge\ \frac{AB}4-\frac{\sqrt{ABDE}}2
 \ \ge\ \frac{A+B-1-D-E}4 .
$$
The first step uses $AE+BD\ge2\sqrt{ABDE}$, the second $AB\le1$ and $2\sqrt{DE}\le D+E$. Average over the records. For zero opposite-port rates and equal bright rates $r\ge1/2$, enable both with probability $2r-1$ and each alone with probability $1-r$. Enabled lamps use $x$ and $1-x$. The bound is sharp then. With exact power-only dependence the sine coefficients vanish and either balanced point suffices. A single balanced setting is unsafe in the enlarged model. For example $p=(1-\sin\psi)/2,\ q=(1-\cos\psi)/2$ has bright sum 1.5 and no double at $+\pi/2$.

## Smooth defeat using finite common instructions

For any $0<\eta<1$ put $h=1-\eta$. Take $N>1/h$ equal cells on $[0,1]$ and smooth their joins using radius $w=(h-1/N)/4$ with $2w<1/N$ (choose the least qualifying integer). At join $j/N$ replace a unit step by $S((u-j/N)/w)$ where
$$
 S(t)=\left(1+\exp\left[\frac{1}{1+t}-\frac{1}{1-t}\right]\right)^{-1},\quad |t|<1,
$$
extended by zero to the left and one to the right. This is smooth with flat ends and $S(t)+S(-t)=1$. Take differences of consecutive increasing steps, earlier minus later, with exterior steps 1 and 0. The resulting nonnegative functions $\psi_j$ sum to one, integrate to $1/N$, and have support width at most $1/N+2w<h$.

Choose the same uniform cell index for both sides. Independently draw $U,V$ from density $N\psi_j$ conditional on it. Marginally both are uniform. The local probabilities of $U<\eta x$ and $V>1-\eta y$ are smooth in the respective fractions. If $x+y\le1$, simultaneous firing would imply $V-U>1-\eta(x+y)\ge h$, contradicting the cell width. Thus even **the entire attenuated record table** can be imitated with smooth local responses and a finite common seed of entropy $\log_2 N$. Compare the [lower bound](quietshare-proof.md). Smoothness has not supplied the needed physical premise.

## Analytic approximations preserve both single rates exactly

Here is a further failure of any noise margin **without** a degree cap. After the initial screen we checked [Bernstein copula approximation, Sancetta and Satchell (2004)](https://www.cambridge.org/core/journals/econometric-theory/article/abs/bernstein-copula-and-its-applications-to-modeling-and-approximations-of-multivariate-distributions/7888A7083A9587FC76C213013A7DD6E5). The mechanism below uses the ordinary binomial polynomial basis and the [complementary thresholds](../Absorption/locality.md).

Take a common uniform $T$. Independently given the settings, draw $J\sim{\rm Bin}(n,x)$, $K\sim{\rm Bin}(n,y)$. Fire when $T<\eta J/n$ on the left and $T>1-\eta K/n$ on the right. At fixed $T$ each response probability is an analytic polynomial in its fraction of degree at most $n$, hence of phase degree at most $n$ for the full splitter. The two marginal rates are always $\eta x,\eta y$. The coincidence probability is
$$
 \mathbb E[(\eta(J+K)/n-1)_+]\le
 \frac{\eta}{2n}\sqrt{\operatorname{Var}(J+K)}\le\frac{\eta}{\sqrt{8n}},
$$
since the centered positive part has half the mean absolute deviation and $x+y\le1$. The same table uses a finite shared label by recording the interval containing $T$ between all the possible thresholds. Thus even analytic curves with perfect mean calibration offer no uniform finite separation as complexity grows. These draws are an artificial simulator and assume the fractions are locally accessible.
