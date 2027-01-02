# Fixed-angle dominance by the two-coordinate character

[Reader](sixthturn.md) · [Checks](sixthturn-check.md) · [Literature and protocol](sixthturn-protocol.md)

Use the [53C representation and reader](pairprobe-proof.md). Calibrate uniform permutations with determinant-one representatives and uniform independent powers of the central scalar $e^{-2\pi i/m}I$. Masks are unnecessary here. Let $e$ be the mean wrong or missing probability, $\delta$ the weight outside the two fundamental types. Draw $g$ from Haar measure on $SU(m)$ and set $R=\mathrm{diag}(e^{i\pi/3},e^{-i\pi/3},1,\ldots,1)$. For a purified unit vector $v$ define
$$W=\frac m2\,\mathbb E_g\|(U(R)-I)U(g)v\|^2
=2m\Pr(\mathrm{dark}).$$
For any $m\ge3$,
$$W\ge 1+\kappa\delta-2D\sqrt{\delta e/m}-De,\quad
D=\begin{cases}16/9&m=3,\\2m/(m+1)&m\ge4,\end{cases}
\quad\kappa=\min(1/2,D(1-1/m)-1).$$
Here $\kappa\ge5/27$. Thus for perfect labeling the least $W$ is one. Every minimizer has only fundamental and conjugate rotation types. This statement concerns the relative representation. Arbitrary lifted common orders and multiplicities still fit.

### Why a fixed turn dominates the continuous test

Haar averaging on each irreducible type gives its normalized trace. In particular the resulting state is invariant under further mixing of the first two axes. Restrict to that $SU(2)$ subgroup. In a degree $n$ spin block the frequencies are $-n,-n+2,\ldots,n$. Its [standard character](sixthturn-protocol.md) at the sixth turn is
$$t_n=\frac{\sin((n+1)\pi/3)}{\sin(\pi/3)}\in\{1,0,-1\}.$$
The trace mean of four times the dark probability is $2(1-t_n/(n+1))$. The trace mean for the continuous turn of 53C is the average of $\min(|k|,2)$ over those frequencies. For even degree the central zero saves two, and for odd degree the two unit frequencies save one each. Both means therefore compare as
$$2(1-t_n/(n+1))\ge 2n/(n+1).$$
This is a trace comparison within every spin, even when an individual frequency aliases. Multiplicities add. Haar symmetry makes the first pair equivalent to a uniform pair, so the fixed test dominates the **Haar component** of 53C. For the ordinary mark its score is exactly one. All operators used for a fixed $m$ are bounded.

### The three-path exception disappears

On a nontrivial type with trivial center character the Haar bound of 53C gives $D$ for $m\ge4$, and at least $16/9$ on three paths outside the adjoint. The latter uses the zero-weight fraction at most $1/9$ in [53A](softmark-proof.md). For the adjoint, conjugation on matrices has character $|\mathrm{tr}\,R|^2$. Subtract the scalar and divide by $m^2-1$. Its score is
$$m\left(1-\frac{(m-1)^2-1}{m^2-1}\right)=\frac{m(2m-1)}{m^2-1},$$
which is $15/8>16/9$ when $m=3$. The price of the opposite pair $e_1\otimes\bar e_1$ is this score times $1-1/m$ because of its scalar weight $1/m$. At $m=3$ the result is $5/4$. For any other unwanted nontrivial center character the Haar excess from 53C is at least $\kappa$.

For center-trivial weight $x$ and invariant weight $p$, the center average in the path check projects onto weight $x$. The orthogonal correct pieces argument of 53C without its mask gives $\sqrt p\le\sqrt{x/m}+\sqrt e$. Thus
$$W\ge (1-\delta)+(1+\kappa)(\delta-x)+D(x-p),$$
which implies the bound. A calibrated ordinary mark attains one at zero error. With perfect calibration the two signs in a minimizer are separated by the distinct center characters. Permutations fixing any input coordinate other than the first while moving the first exclude such coordinates, as in [52Z](pathmark-proof.md). The usual path law then follows at the calibrated common lift from the assumed reader rule. Ordinary theory starts directly with the column of the mixer.

### How the argument can fail

Remove random mixing and a sixth power of the first path is a perfect label at zero cost for this turn. Keep mixing but take angle $\pi$, normalizing by the ordinary mark's new score. For $m=3$ the rotation trace becomes $-1$ and the paired mark has normalized score $1/2$. Thus picking an arbitrary finite chord can change the minimizer.
