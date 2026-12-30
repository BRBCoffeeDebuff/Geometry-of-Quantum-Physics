# An equal-length addition test on a bounded disk

[Reader version](twosizes.md) · [Originality and antecedents](twosizes-protocol.md) · [Test](twosizes-check.md)

## What is assumed

For a fixed reference path $A$, let $F(z)=p(A+z)-p(A)-p(z)+p(0)$, where the plus in the event label means both paths are open. Use one event per launch and retain absence. A path contributing zero is equivalent to one blocked. In particular $F(0)=0$. Assume that any single path calibrated to $z$ has this same continuous contrast on $|z|\le2R$, $R>0$, and that the interaction with two paths adds the individual contrasts as in [45A](fourcopies-proof.md). A physical equality of readings under merging paths is a separate test. Neither a probability proportional to intensity nor a particular signed response is assumed.

The known equal-norm Cauchy theorem uses the full space and all equal lengths. Keep just radius $R$ at arbitrary angles and equal collinear summands of length up to $R$. Write
$$
 H(x,t)=F(2Rx e^{it}),\quad g(t)=F(Re^{it}),\quad
 S(x,t)=g(t+\arccos x)+g(t-\arccos x).
$$
Negative $x$ reverses the arrow. Sample $t$ uniformly on the circle, $x=\cos a$ with independent $a$ uniform on $[0,\pi]$. Let
$$
 E=H(x,t)-S(x,t),\quad E'=H(x/2,t)-S(x/2,t),\quad
 C=H(x,t)-2H(x/2,t).
$$
The first test checks $E$ and also $E'$ by changing the tilt. The second checks $C$. Their combination
$$
 D=S(x,t)-2S(x/2,t)=C-E+2E'
$$
can also be measured just from pair contrasts at radius $R$. All norms below are RMS with the specified sampling. The distribution for $E'$ is different from the one for $E$. Small RMS under the latter alone need not imply the same tolerance under the former.

## Estimate

Let $P$ be the orthogonal projection onto the first sine and cosine. Then
$$
 \|g-Pg\|\le\tfrac12\|D\|,\qquad
 \|H(x,t)-2x(Pg)(t)\|\le \|E\|+\|D\|
 \le 2\|E\|+2\|E'\|+\|C\|.
$$
The disk error is weighted by the stated samples, not by uniform area. At zero error continuity implies $F(z)=a_1\Re z+a_2\Im z$ on the entire disk. If raw measurements of a combined interaction replace a sum of separate pair terms, include any corresponding additivity error in these budgets. Imperfect angle calibration cannot be uniformly propagated to unlimited harmonics without additional input.

**Proof.** A phase mode $e^{ikt}$ has multiplier $2T_k(x)$ for $S$ and $2T_k(x)-4T_k(x/2)$ for $D$, using Chebyshev polynomials and $k\ge0$ (negative frequencies are conjugate). At zero the squared gain in $D$ is 4, at one it is zero. At $k\ge2$, orthogonality and the leading coefficient of $T_k(x/2)$ relative to $T_k(x)$ give
$$
 G_k=2+16M_k-8\cdot2^{-k},\qquad M_k=E\,T_k(x/2)^2.
$$
For $k=2,\ldots,7$, integrating even powers $E x^{2j}=4^{-j}{2j\choose j}$ gives $G_k$ respectively
$$
 19/2,\quad45/4,\quad211/32,\quad675/64,\quad2951/256,\quad3969/512.
$$
For all higher orders, $y=\arccos(x/2)$ has density $2\sin y/(\pi\sqrt{1-4\cos^2 y})\ge2/\pi$ on $[\pi/3,2\pi/3]$. Integrating $\cos^2(ky)$ there gives $M_k\ge1/3-1/(\pi k)$. At $k\ge8$ this gives $G_k>211/32$. Thus $G_k\ge4$ outside the first harmonic. The least higher-order value is $211/32$ at four. Parseval proves the first inequality. The first harmonic in $S$ gives exactly $2x Pg$ and its other multipliers have magnitude at most two. This proves the rest.

## Why both tests matter

Define a hypothetical wave contribution $B(z)$ and use $|b+\sum B(z_i)|^2$ for the monitored event with real reference $b$. Use the complement for every other record. In the weak region of [the test](twosizes-check.md), $R=1/4$ and $b=1/3$, there are at most two weak paths. For $z=r e^{it}$ consider
$$
 B_5(z)=R T_5(r/(2R))e^{5it},\qquad B_3(z)=r e^{3it}.
$$
Both vanish at zero and are continuous there. $|B_5|\le R$, and the physical input budget limits $\sum r_i\le2R$ for $B_3$. The probabilities are bounded by one, including with any paths blocked. These are event tables for the restricted experiment, without a microscopic realization.

At radius $R$, $T_5(1/2)=1/2$. Thus $B_5(Re^{i(t+a)})+B_5(Re^{i(t-a)})=R\cos(5a)e^{5it}=B_5(2R\cos a\,e^{it})$. Every fixed-radius merge passes, even for total rates. The aligned half-arrows fail. Conversely $B_3$ respects all equal collinear doublings but the tilted sums involve $\cos(3a)$ instead of $\cos a$. So neither family by itself determines the answer. Constant attenuation is invisible to the shape tests. The scale and the isolated-beam probability remain open.
