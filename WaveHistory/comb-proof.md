# 27W · Finite delay and exact agreement with a single route

[Physical picture](comb.md) · [Prior work and hypotheses](comb-protocol.md) · [Independent calculation](comb-test.md)

## Model

On each link the freely propagating right-moving field obeys $(\partial_t+v\partial_x)a=0$. Its retarded output is $a(0,t-\ell/v)$. Compose delays and constant lossless mixers without feedback, in one direction. Use one known input mode and monitor the complete complex output in a fixed calibrated basis, relative to the same clock. Remove a known common flight and fold fixed carrier phases into the mixers. The convention $\exp(-i\omega t)$ gives a positive phase for positive delay. With slot duration $\tau>0$, write $\theta=\omega\tau$, $z=\exp(i\theta)$, and

$$
H(z)=\sum_{j=0}^{D}c_jz^j,\qquad c_j\in\mathbb C^m,\quad
\|H(z)\|=1\quad (|z|=1).
$$

Here $D$ is a certified nonnegative integer **upper** bound. $H$ is a single transfer column. A translated pulse at slot $j$ has power fraction $\|c_j\|^2$ for disjoint output pulses or orthogonal resolved time modes. Parseval gives $\sum_j\|c_j\|^2=1$. Losslessness at all frequencies is much stronger. All positive-lag coefficient correlations must vanish.

Compare with $ez^d$ for a unit vector $e$ and $0\le d\le D$ integral. At $K\ge1$ points $z^K=1$ agree on all complex components and angular derivatives of orders $0,\ldots,L-1$, $L\ge1$. A common grid offset can be absorbed into tap phases. Measuring frequency derivatives in physical units requires the factors $\tau^j$ for order $j$. These are data at points, not a claim to know the field on open intervals. Define $F=H-ez^d$. Each component has factor $(1-z^K)^L$ because the local change of variable has nonzero derivative.

## Sharp criterion

For $m\ge2$ a *different* response agreeing on the data exists if and only if both conditions hold,

$$
\boxed{\quad\min(d,D-d)\ \ge K\lfloor L/2\rfloor,\qquad
       \max(d,D-d)\ \ge KL.\quad}
$$

Whenever possible, the alternative can have nonzero output at slot 0. For $d>0$ this changes first support. For $d=0$ there is no earlier causal slot. Uniqueness of the column implies uniqueness of the impulse response, with no claim of unique internal paths. No unitarity premise for unknown additional input columns is needed.

### Why both inequalities are necessary

By conservation on the unit circle,

$$
u(\theta)=\|F\|^2=-2\operatorname{Re}(z^{-d}e^\dagger F).
$$

The right side has trigonometric degree at most $r=\max(d,D-d)$ even if $D$ is larger. The left side has a zero of order at least $2L$ at each node. Multiplying by $z^r$ gives a polynomial of degree at most $2r$. Unless $F=0$, counting zeros gives $r\ge KL$. This part works at any $K$ distinct frequencies modulo the period.

Write $q=\lfloor L/2\rfloor$. Divide by $|1-z^K|^{2q}$. The left side extends continuously and has strictly positive average for nonzero $F$. On the right one obtains

$$
-2(-1)^q\operatorname{Re}\left(z^{qK-d}e^\dagger
        \frac{F}{(1-z^K)^{2q}}\right).
$$

The available powers inside the real part run from $qK-d$ to $D-qK-d$. The average vanishes unless they include zero, proving the first inequality. Equivalently for $L\ge2$, [Bolotnikov's Theorem 1.3](https://arxiv.org/pdf/math/0605121#page=1) gives this restriction for the Schur functions $e^\dagger H$ and $z^D\overline{e^\dagger H(1/\bar z)}$ with target degrees $d$ and $D-d$. Exact equality in either projection forces the other components to vanish by the norm. That theorem allows arbitrary nodes. Its nonuniqueness statement alone does not synthesize this finite vector column.

### Why the bounds can be attained together

Set $w=z^K$. Suppose first $D-d\ge KL$. Use a Laurent polynomial $A(w)=\sum_{j=-q}^L a_jw^j$ with real coefficients. Require

$$
\operatorname{Re}A(w)=|1-w|^{2L}=\sum_{j=-L}^L b_jw^j,\qquad
b_j=(-1)^j{2L\choose L+j}.
$$

Take $a_0=b_0$, and $a_j+a_{-j}=2b_j$ for $j=1,\ldots,L$, with missing negative coefficients zero. Choose the $q$ free differences $a_j-a_{-j}$ for $1\le j\le q$ by imposing

$$
\sum_{j=1}^L j^{2s-1}(a_j-a_{-j})=0,\qquad 1\le s\le q.
$$

The coefficient matrix is Vandermonde on $1^2,\ldots,q^2$ times a nonsingular diagonal. The real part already vanishes to order $2L$ at angle zero. The imaginary part is odd and these equations kill all odd orders below $L$. Thus $B=w^q A/(1-w)^L$ is a polynomial of degree at most $q$. It is nonzero. If $q=0$ there are no difference equations.

Set $P=1-\epsilon A$ with $0<\epsilon<2/(\sum_j |B_j|)^2$, using the coefficients of $B$. Then

$$
1-|P(w)|^2=|1-w|^{2L}(2\epsilon-\epsilon^2|B(w)|^2).
$$

The bracket is strictly positive and of trigonometric degree at most $q$. By Fejér–Riesz it equals $|Q(w)|^2$ for a polynomial of degree at most $q$. Remove any leading monomial so that $Q(0)\ne0$. For a unit $e_\perp$ orthogonal to $e$, take

$$
H=e z^d P(w)+e_\perp (1-w)^L Q(w).
$$

The first term has delays $d-qK$ through $d+LK$, the other lies in $[0,(L+q)K]$. Both fit by hypothesis. The norm is one, the matching orders hold and the transverse output at slot 0 is nonzero. If $d\ge LK$ and $D-d\ge qK$, use $P(w^{-1})$ in the first term only. The modulus on the circle stays the same because the coefficients are real. This proves sufficiency for the equally spaced scan.

### Physical realization and limiting checks

Suppose the actual degree is $n>0$. The highest lag of $\|H\|^2$ gives $c_n^\dagger c_0=0$. Let $\Pi$ project onto $c_n$. Acting by $(I-\Pi)+z^{-1}\Pi$ creates no negative term and removes the top degree. This transformation is unitary on the circle. Repeat to reach a constant unit vector. Reversing the steps realizes the column with at most $D$ [passive one-slot sections](lag-proof.md). The cancelling terms require coherent phases. The polynomial does not ask any wave to propagate backwards in time.

* At $L=1$ the obstruction is ordinary delay aliasing. Delays $K$ slots apart agree, and uniqueness for this pure target holds when neither side has room for that displacement.
* At $L=2$ and $d=K$ an alternative requires $D\ge3K$. A particularly simple one has
  $H=(w-(w-1)^3/4,\ (1-w)^2(1+w)/4)^t$. The integer tap numerators in the [example](comb.md) have squared norm sum 16 and lag sums $0,0,0$. The first entry differs from $w$ at third order, and the other starts at second order. The full vector fails the second derivative test.
* With just one lossless scalar output, the highest nonzero lag between the extreme taps cannot vanish unless there is a single tap. Values and slope then fix the delay outright. A constant unitary change of basis in the fully measured vector preserves the result.
* With no delay cap, all finite $L$ still face the first inequality. A pure zero-delay target is rigid once the slope is included. Arbitrary nonuniform spacings do not inherit the construction. Exact data on any open frequency interval force polynomial identity. The finite scan and a full band are distinct inverse problems.

## What survives finite precision?

Use $G=z^{-d}H-e$, so $u=\|G\|^2$ and the discrepancy in the impulse is $E=\sum_j\|c_j-e\,1_{j=d}\|^2$. All energy outside the target slot is at most $E$. Write brackets for arithmetic means at the $K$ nodes. Let $x^2=\langle\|G\|^2\rangle$, $y^2=\langle\|G'/K\|^2\rangle$. The prime here is an angular derivative after removing the reference delay.

For $r<K$, the comb mean of $u$ equals its circle mean, so $E=x^2$. Also $\operatorname{Re}(e^\dagger c_d)=1-x^2/2$, giving an outside-energy bound $x^2-x^4/4$ for $x\le\sqrt2$. It is attained with an orthogonal extra tap if another slot is available.

For $r<2K$, the only harmonics of $u$ surviving the discrete mean are $0,\pm K$. In the mean of $u+u''/K^2$ the latter two cancel exactly. Thus

$$
E=x^2+2y^2+2\operatorname{Re}\langle G^\dagger G''/K^2\rangle .
$$

For exact values $x=0$, the slope errors alone give the **exact** $E=2y^2$. For small nonzero $x$, apply discrete Parseval to $G''/K^2$. Group its coefficients by exponent modulo $K$. Each residue consists of a subset of exponents $K(t+j)$ with $0\le t<1$ and $j=-2,-1,0,1$. Cauchy–Schwarz gives the squared norm of each grouped sum at most the coefficient energy in that group times $\sum_{j=-2}^1(t+j)^4\le18$, by convexity and the endpoint values. Summing gives $\langle\|G''/K^2\|^2\rangle\le18E$. Solve the quadratic inequality in $\sqrt E$ to obtain

$$
\boxed{E\le(\sqrt{18}\,x+\sqrt{19x^2+2y^2})^2.}
$$

This conservative inequality needs a certified support cap and all-frequency conservation. At $K=d=4$, $D=11$, and $x,y\le10^{-3}$ the bound is $7.789\times10^{-5}$ rounded upward. At $D=12$ a second harmonic of the sampling grid can survive and the exact counterexample applies.

No finite tolerance proves exact first support in the interior of the allowed time range. For example, let $H=(\sqrt{1-a^2}\,z^d,a)^t$ with $d>0$. As $a\to0$ the finite set of derivative discrepancies tends to zero but the early slot persists for every $0<|a|<1$. Likewise, zero net amplitude from exactly cancelling paths cannot certify the absence of those paths. The object reconstructed is the field at a surface.
