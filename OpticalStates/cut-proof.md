# 37U · Derivative of a reflected interaction integrated over the cut

[Reader version](cut.md) · [Prior work](cut-protocol.md) · [Checks](cut-check.md)

## 1. Opening the surface

Keep the real smooth compact primitive $f$, $v=f'$, $B$, $\mathcal A$ and Fourier sign of [37S](seam-proof.md). The real part of the target is $B$ and the imaginary part is $-\sigma(f,g)=-\int f g'$ by [37T Eq. 1](turning-proof.md). At each $b$ use the following functions of $x>0$.

$$
o_f(x)=f(b+x)-f(b-x),\qquad
e_f(x)=f(b+x)+f(b-x)-2f(b).
$$

Each is bounded, vanishes at least linearly at zero and is unchanged by adding a constant to $f$. For two such traces $u,w$, put $r=x+y$ and $Lu(k)=\int_0^\infty e^{-kx}u(x)dx$. The decrease in the reflected pairing per unit **total** gap is

$$
D(u,w)=\lim_{h\downarrow0}\frac1{\pi h}\iint_{x,y>0} u(x)w(y)
  [r^{-2}-(r+h)^{-2}]dxdy
=\frac2\pi\iint\frac{u(x)w(y)}{(x+y)^3}dxdy
=\frac1\pi\int_0^\infty k^2 Lu(k)Lw(k)dk. \tag{1}
$$

The quotient is bounded by $2/r^3$ before the trace factors. The Jacobian of $(r,x/r)$ is $r$. This proves absolute integrability at both ends and justifies the Laplace integral. The centered even trace has a constant tail. Apply the difference **inside** the integral, equivalently truncate both traces together before removing the cutoff. Subtracting two separately infinite interactions is undefined. Dropping the centering instead produces a divergent self slope at zero for $f(b)\ne0$. Equation (1) describes synthesized traces and an exact continuum kernel. It does not turn one measured interaction on the original pulse into all those data.

## 2. One distance and an attenuated area

Define $O_f=kLo_f$, $E_f=kLe_f$, on $(b,k)$ with real pairing $\langle\cdot,\cdot\rangle$ in measure $db\,dk/\pi$. Fourier transformation **in the cut location** gives respective multipliers

$$
\frac{2ik\omega}{k^2+\omega^2},\qquad
\frac{-2\omega^2}{k^2+\omega^2}.
$$

Either squared modulus integrates over $dk/\pi$ to $|\omega|$, since both $1/(1+z^2)^2$ and $z^2/(1+z^2)^2$ integrate to $\pi/4$ on the positive axis. The mixed multiplier integrates to

$$
-\frac{4i\omega^3}{\pi}\int_0^\infty\frac{k\,dk}{(k^2+\omega^2)^2}=-\frac2\pi i\omega .
$$

Plancherel and real polarization thus give
$$
\langle E_f,E_g\rangle=\langle O_f,O_g\rangle=B(f,g),\qquad
\langle E_f,O_g\rangle=-\frac2\pi\sigma(f,g).
$$
The zero frequency has zero weight. The maps extend by continuity to the action completion. In particular they apply to the tent and Schwartz tests. The trace units are square root of action, $D$ is action per time, and $db\,dk$ is dimensionless.

Using the complex inner product conjugate linear first, $Z_f=(E_f+iO_f)/\sqrt 2$ gives

$$
\langle Z_f,Z_g\rangle=B(f,g)-i(2/\pi)\sigma(f,g). \tag{2}
$$

Reversal conjugates the answer. No normalized fixed linear combination $\alpha E+\beta O$ improves the factor since $|2\operatorname{Im}(\bar\alpha\beta)|\le|\alpha|^2+|\beta|^2$. No common change in action units fixes the ratio. With $J$ the Hilbert transform, multiplier $-i\,\mathrm{sgn}\,\omega$, $B(f,Jg)=-\sigma(f,g)$. The raw skew operator squares to $-(2/\pi)^2I$. Its orthogonal polar part is $J$. **Selecting** that part is a separate normalization, consistent with an independently imposed complex structure. The spectral direction still needs a convention or physical input.

## 3. A strictly causal computation

The difference of the two traces eliminates the future. Integration by parts gives

$$
P_f(b,k)=\tfrac12(O_f-E_f)=\int_0^\infty e^{-kx}v(b-x)\,dx,\qquad
(\partial_b+k)P_f=v.
$$

Equation (2) or the resolvent integral gives
$$
S(T)=\frac2\pi\int_{-\infty}^T db\int_0^\infty P_f^2\,dk,\qquad S(\infty)=\mathcal A(f).
$$
The equality for finite-action real fields in the completion also follows by integrating $2/[\pi(k^2+\omega^2)]$. With a silent initial past and the admissible extensions of [33H](../ActionScale/credit-proof.md), $S$ is causal and increasing and can never exceed the total of any extension. Therefore
$$
S(T)\le C(T)=\int_{-\infty}^T q(b)^2db,\qquad
q(b)=\frac1{\sqrt\pi}\int_0^\infty\frac{v(b-x)}{\sqrt x}dx
=\frac1\pi\int_0^\infty k^{-1/2}P_f(b,k)dk .
$$
The final expression for $q$ is a weighted amplitude sum, with a weight outside $L^2(dk)$. It need not be a bounded operation on arbitrary noise in the memories.

For bounded $v$ with compact past, write each cumulative score as $\iint_{u,w<T}v(u)v(w)K(T-u,T-w)\,du\,dw$. Their kernels for $x,y>0$ are

$$
K_S=\frac1\pi\log\frac{x+y}{|x-y|},\qquad
K_C=\frac1\pi\log\frac{(\sqrt x+\sqrt y)^2}{|x-y|}.
$$

Indeed integration in $k$ gives $1/(2b-u-w)$ for the memory product before its factor $2/\pi$. For the scalar square integrate $1/\sqrt{(b-u)(b-w)}$ from $\max(u,w)$ to $T$. Logarithmic singularities are integrable. The inequality holds for signed fields by the extension argument. Pointwise order of kernels alone would not suffice. A constant field from 0 to 1 at $T=1$ gives $S=2\log 2/\pi<C=2/\pi$. The two scores coincide for the full zero-area pulse in the infinite-time limit. The positive rate difference need not have a fixed sign in time since a deficit must close.

Finite devices also lose part of the distance. Restricting rates to $[l,h]$ retains the following fraction at a nonzero angular frequency.

$$
\frac2\pi\left(\arctan\frac h{|\omega|}-\arctan\frac l{|\omega|}\right).
$$

No finite positive interval works uniformly into the infrared and ultraviolet. Neither an infinite memory nor a count process follows from the abstract minimization.
