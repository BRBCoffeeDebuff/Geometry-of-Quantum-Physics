# A finite lower bound on the sensitivity of private responses

[Reader](darkturn.md) · [Screen](darkturn-protocol.md) · [Tests](darkturn-check.md)

## A rectangle of four events

As in [49I](dialrate-proof.md), allow any shared variable independent of the later settings. Given that variable the first reader has minus probabilities $f_0,f_1$, the second $g_0,g_1$, and the third $r$ at its fixed setting. Assume conditional independence and write $K_{ij}=E[r f_i g_j]$, $H=E[r]>0$. These are unconditional event probabilities. They need no access to the hidden labels. Set

$$
A=\sqrt{K_{00}},\quad B=\sqrt{K_{11}},\quad
Q=\frac{\big[\sqrt{K_{10}+K_{01}+2AB}-A-B\big]_+}{\sqrt H}.
$$

Write $X_i=\sqrt{f_i},Y_i=\sqrt{g_i}$. Then

$$
Q\le \left(\frac{E[r(X_1-X_0)^2(Y_1-Y_0)^2]}{H}\right)^{1/2}.
\tag{1}
$$

In particular, if each reader's Bernoulli statistical angle changes by at most $Lh$ for its dial step $h$ radians, then

$$L\ge 2\sqrt Q/h.$$

Indeed $\sqrt f=\sin(\arcsin\sqrt f)$ changes by at most half the statistical distance $2|\Delta\arcsin\sqrt f|$. The result bounds the geometric mean of two separate caps as well.

**Proof of (1).** Work in the norm $\|U\|^2=E[r U^2]$. For $U=X_1Y_0+X_0Y_1$ and $V=X_0Y_0+X_1Y_1$ their squared norms have identical cross term $2C=2E[r X_0X_1Y_0Y_1]$. This is the diagonal product identity familiar from [cut and paste](darkturn-protocol.md). By Cauchy–Schwarz $C\le AB$. When $K_{10}+K_{01}>K_{00}+K_{11}$ the difference $\|U\|-\|V\|$ decreases with $C$, so replacing $C$ by $AB$ gives a lower bound. Otherwise the proposed lower bound is zero. Apply the reverse triangle inequality to $U-V=-(X_1-X_0)(Y_1-Y_0)$. This proves (1) without regularity or dimensional restrictions on the shared variable.

## The three-output example

In [49F's coordinates](localdial-proof.md) take $(a,b)=(ih,-jh)$ with $i,j\in\{0,1\}$. The third dial stays at zero. Let $v$ be the retained fraction in [49H](neardark-proof.md) and $k=(1-v)/8$. Direct substitution gives

$$
H=3v/16+(1-v)/2,\qquad K_{00}=k,\qquad K_{01}=K_{10}=k+\frac{5v(1-\cos h)}{128},
$$
$$
K_{11}=k+\frac{v(\sqrt3\sin h+1-\cos h)^2}{128}.
$$

The last numerator for the pure channel contribution follows from $(2\cos(\pi/3+h)-1)^2$. The output of that channel is itself a mixed state. At $v=1$,

$$
Q=\frac{\sqrt5-\sqrt3}{\sqrt{24}}h+O(h^2),\qquad
L\ge (0.6415047\ldots+O(h))h^{-1/2}
$$

for small positive $h$, with leading constant $2\sqrt{(\sqrt5-\sqrt3)/\sqrt{24}}$. Consequently no **finite common angular speed** suffices even for these events, irrespective of shared memory. At fixed $0<v<1$, rationalize the numerator of $Q$. Its numerator after rationalization is $v h^2/64+O(h^3)$ and its denominator approaches $4\sqrt{kH}$. The speed lower bound tends to $\sqrt v/[8(kH)^{1/4}]$. A positive background stops this divergence. Independent fixed loss instead multiplies $K$ by $\eta^3$ and $H$ by $\eta$ in the observed minus-registration experiment and leaves the exponent unchanged.

## Sharpness for the five probabilities at one scale

Normalize by $H$ and write $a=A/\sqrt H$, $b=B/\sqrt H$, $m=K_{01}/H=K_{10}/H$. For $Q>0$, choose $c>d\ge0$ with $c+d=\sqrt{2m+2ab}$ and $cd=ab$. Thus $c^2+d^2=2m$ and $c>\max(a,b)$. Set

$$
x=(c-a)/\sqrt Q,\quad t=(c-b)/\sqrt Q,\quad z=b/t,\quad y=a/x.
$$

When $x,t\le1$, use $r=H$ and two equally likely assignments of the square roots. The first gives $(x,z)$ to reader one and $(y,t)$ to reader two. The second swaps those assignments. Since $(c-a)(c-b)=cQ$, we have $xt=c$, $zy=d$, $xy=a$, $zt=b$ and $x-z=t-y=\sqrt Q$. This attains (1) and all five rates. For the ideal source at small $h$, $x,t=O(\sqrt h)$, $y=0$ and $z\le x$. Hence the angle estimate too is asymptotically sharp, since $\arcsin u=u+O(u^3)$ near zero.

The instructions change with $h$. They only fit the five specified rates. This construction cannot certify a single response rule for the whole continuum, nor does it predict all the other outcomes. In particular it is no counterexample to the [finite support obstruction](localdial-proof.md).
