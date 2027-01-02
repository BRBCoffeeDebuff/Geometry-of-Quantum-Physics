# Balanced multinomial division and a bound without phase averaging

[Reader](fixedthree.md) · [Checks](fixedthree-check.md) · [Literature and protocol](fixedthree-protocol.md)

## Setup

Use [56L's assumptions](onecurve-proof.md), replacing the random source splitter by fixed equal thirds. Readers are independent given number allocations on the source route and use the same fixed number-diagonal effect $f$ everywhere. Assume one occupied mode and vacuum elsewhere. Allow arbitrary input coherence when specified. The source count statistic is insensitive to that coherence because its effect commutes with total number. For every $n\ne1$ we prove

$$
e_n=E[(C-1)^2\mid n]\ge1/6.
$$

Consequently $p_1\ge1-6e$. For $e<1/6$ we have $e_1\le e$, $h=f(0)<1/4$, $2h+2h^2\le e_1$ and $\eta=f(1)\ge1-e_1>5/6$. Indeed use $e_1=1-\eta+(4\eta-2)h+2h^2$ as in 56L. The bound on $h$ gives $h<1/12$ and hence $\eta\ge1-e_1-2h>1/2$. The claimed stronger inequality follows. No optimality claim for six.

For a number mixture both transfer bounds in 56L hold with seven replaced by six. In the heavy-penalty proof use $p_1(1-2h)\ge p_1-p_1 e_1\ge1-6e$. The equal-weights bound needs only the sign of $\eta-h$ and the source guarantee.

## Why one coefficient matters

Conditional on $n$, the three counts are multinomial with probabilities $1/3$ each. Write $K$ for a single count, $Z=(3K-n)/\sqrt{2n}$, $t=E f(K)$, $b=E[Z f(K)]$. Expand the response in orthonormal binomial polynomials. The constant and linear coefficients are $t,b$. For two distinct sites equal orders $j$ have correlation $(-1/2)^j$ and unequal orders have zero correlation, since each photon slot has correlation $-1/2$ and only equal subsets of slots survive centering. See the [derivation in 55A](blindtriple-proof.md). For $j\ge2$ the correlation is at least $-1/8$. Higher coefficients have squared sum $E f^2-t^2-b^2\le t-t^2-b^2$. Therefore

$$
 e_n=1-3t+6E[f(K_1)f(K_2)]
 \ \ge\ (3t-1)^2+\frac94(t-t^2-b^2).
$$

A bound on $E|Z|$ alone loses too much near the optimum. Shift the absolute value to account for the mean response. With $s$ the sign of $b$ (either sign if zero),

$$
 |b|\le\tfrac25 t+E(sZ-2/5)_+
 =\tfrac25 t+\tfrac12(E|Z-2s/5|-2/5).
$$

For $n\ge7$ both shifted means are at most $9/10$ as proved below. Thus $|b|\le 2t/5+1/4$. Substitution gives

$$
 e_n\ge\frac{639}{100}t^2-\frac{21}{5}t+\frac{55}{64}
 \ge\frac{769}{4544}>\frac16 .
$$

## Certificate for all sizes

**Large.** [Goldstein, Theorem 1.1](https://arxiv.org/pdf/0906.5145#page=2) ([Annals of Probability](https://doi.org/10.1214/10-AOP527)) bounds the integral distance between the binomial and standard normal distribution functions by the standardized third absolute moment of one slot divided by $\sqrt n$, here $5/(3\sqrt{2n})$. Integration against the slope of any 1-Lipschitz function bounds the expectation difference by that same amount. For standard normal $G$, the even function $E|G-a|$ has value $\sqrt{2/\pi}$ at zero and second derivative at most $\sqrt{2/\pi}$. Thus for $n\ge1024$ the desired expectation is bounded by

$$
\sqrt{2/\pi}(1+2/25)+5/(3\sqrt{2048})<0.9 .
$$

**Intermediate.** For $7\le n<1024$, put $K_0=10^6$, $R=\lfloor K_0\sqrt{2n}\rfloor$. Replacing $1/\sqrt{2n}$ by $K_0/R$ increases the expectation weakly. The expectation as a function of this nonnegative multiplier is convex and has its minimum at zero by Jensen, since $E(3K-n)=0$. The [integer loop shifted](fixedthree.py) checks both signs by verifying

$$
 10\sum_i {n\choose i}2^{n-i}|5K_0(3i-n)\pm2R|\ \le\ 45R\,3^n.
$$

**Small.** Vacuum gives $1-3h+6h^2\ge5/8$. For $2\le n\le6$, put $A_i=3{n\choose i}2^{n-i}$ and $B_{ij}=6{n\choose i}{n-i\choose j}$ with impossible choices zero. Then $3^ne_n=3^n-\sum A_i f_i+\sum B_{ij} f_i f_j$. Independently round each $f_i$ up or down to adjacent quarters preserving its mean. Only diagonal products change in expectation, adding at most $\sum_i B_{ii}/64$ to this scaled score. Subtract this allowance from the exact grid minimum. The [integer loop low](fixedthree.py) enumerates the first $1+\lfloor n/2\rfloor$ grid entries and takes the cheaper endpoint for each remaining entry since no two high indices fit. The five certified lower bounds rounded down to three decimals are $0.302,0.197,0.200,0.273,0.187$. This finishes the proof.

## Input coherence

For the transfer route let $X$ be the effect pulled back to the source for the deficit $z=1-B+D$. In operator order $0\le X\le2I$. Purify the input, split it into orthogonal one-photon and other-number components, apply $\sqrt X$ on the optical system and use the triangle inequality. Writing $p=p_1$,

$$
 \sqrt{p z_1}\le\sqrt z+\sqrt{2(1-p)}.
$$

By [56L](onecurve-proof.md), $z_1\ge(1-\sqrt3/2)(1-F)$. Thus without randomizing the common phase,

$$
 F\ge1-\frac{(\sqrt{1-B+D}+\sqrt{12e})^2}
 {(1-\sqrt3/2)(1-6e)},\qquad e<1/6.
$$

Clip negative bounds to zero. This uses no photon cutoff. For a mixture the numerator improves to $1-B+D$ by positivity. In contrast, assuming an incoherent mixture for an arbitrary input incorrectly drops cross terms.

## Exact balance

If the largest fraction strictly exceeds the second, fix a threshold between them times a chosen large input number $n$. By concentration, the probability of exactly one report approaches one. The error is bounded by four on failures. The threshold can also be set to click at one without changing this limit when every fraction is positive. This family suffices to disprove any uniform robustness to imbalance without controlling the input or reader. A limit over increasingly bright sources and readers differs from testing one fixed source as balance improves.
