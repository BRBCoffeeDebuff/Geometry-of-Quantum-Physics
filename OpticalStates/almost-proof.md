# 41C · Stability on the open line

[Reader](almost.md) · [Prior results](almost-protocol.md) · [Checks and comparison](almost-check.md)

## Statement

Use the smooth determinant-one multiplication drives of [41A](onepole-proof.md), with $m\ge2$ finite, a zero-temperature filled reference and charge-conserving free fermion evolution. For the resulting pure state $\Psi$, let $p$ be its probability of differing from the full reference in occupation, $S$ the harmonic cost, $N$ the number of particles above the edge and $\delta=S-p\ge0$. Then $S=\mathbb E N$, $\Pr(N>0)=p$ and $\delta=\mathbb E(N-1)_+$. The number of vacancies equals $N$ in each record.

As $p\to1$ and $\delta\to0$ at fixed $m$, the state has vanishing trace distance from some fully distinct minimum pulse, uniformly over the clock and the mixer. Below we give explicit bounds. The distance is to a family, with its time origin, width and channel directions free. We do not claim closeness of the underlying scattering matrices in uniform norm.

For $m=3$, $1-p,\delta\le10^{-6}$ the distance is less than .009. Every unconditional one-count probability of the [41B readout](wavecount-proof.md) is therefore less than .693. This includes readouts with no common positive frequency cutoff, whenever the probabilities are defined as limits of the regularized ones.

## 1. One dominant crossing

In a circle chart let $K=P_+ U P_-$ and let $\lambda_i$ be its decreasing squared singular values. Occupied positive modes in the eigenbasis of $KK^\dagger$ have independent Bernoulli probabilities $\lambda_i$. This follows from the Slater joint occupied determinants, first on finite sets, then by $\sum\lambda_i=S<\infty$. Therefore
$$
 p-\delta\le \Pr(N=1)=\sum_i\lambda_i\prod_{j\ne i}(1-\lambda_j)
 \le S\exp[-(S-\lambda_1)] .
$$
When $\delta<p$ put
$$
 L=\frac{2\delta}{p-\delta},\qquad \ell=S-\lambda_1\le\log\frac{p+\delta}{p-\delta}\le L .
$$
Use the nontrivial bounds below when $L<p$ and $\sigma=L/(p-L)<1/2$. Otherwise one may keep the trivial probability bound. Write the first singular term of $K$ as $\sqrt{\lambda_1}X\otimes Y$, with the complex conjugation of the right singular vector absorbed into $Y$. The two factors are unit vectors in temporal sequences with $m$ channel components.

Let $\Pi$ average along anti-diagonals of the two temporal indices, separately for each channel pair. It is an orthogonal projection in Hilbert–Schmidt norm. Since $\Pi K=K$, the remainder of squared norm $\ell$ gives
$$
 \|(I-\Pi)(X\otimes Y)\|^2\le\ell/\lambda_1\le\sigma.
$$

## 2. Isolate a scalar pulse

Every constant anti-diagonal is invariant under exchanging the two **temporal** indices, leaving the channel slots fixed. Hence the antisymmetric component of $X\otimes Y$ has squared norm at most $\sigma$. The swap expectation is $\operatorname{Tr}(\rho_X\rho_Y)$ where $\rho_X$ and $\rho_Y$ are the two temporal reduced density matrices obtained by summing over channel indices. This identity follows by expanding the four coefficients. Thus $\operatorname{Tr}(\rho_X\rho_Y)\ge1-2\sigma$, bounding the largest eigenvalue of **each** from below.

Choose independent channel frames in the two factors using singular decompositions. Their first coordinates are $\sqrt{\xi}f,\sqrt{\zeta}g$ with $\xi,\zeta\ge1-2\sigma$ and $f,g$ unit scalar sequences. Write these also as analytic Hardy functions with the sequences as Taylor coefficients. The first channel pair alone has defect
$$
 1-\|\Pi(f\otimes g)\|^2\le d,\qquad d=\frac{\sigma}{(1-2\sigma)^2}.
$$
For $d\ge1/2$ use the trivial bound if necessary. Normalizing disk area by $\pi$, the projected norm squared is
$$
 \sum_{n\ge0}\frac{|\sum_{i+j=n}f_i g_j|^2}{n+1}
 =\int_{\mathbb D}|f g|^2\,dA/\pi .
$$
The same identity with repeated factors gives $\int |g|^4dA/\pi\le1$. Cauchy–Schwarz therefore gives $I=\int |f|^4dA/\pi\ge(1-d)^2$.

## 3. Choose a clock, then improve the estimate

Let $M=\max_z (1-|z|^2)|f(z)|^2$. The maximum exists by approximation in Hardy norm by polynomials and the normalized evaluation inequality. It is the largest squared overlap with a normalized geometric sequence. By [Kulikov, Theorem 3.1](almost-protocol.md), for $0<t<1$ the hyperbolic area with measure $dA/[\pi(1-|z|^2)^2]$ above height $t$ of this weighted square is at most $1/t-1$. Integrating the distribution up to its maximum,
$$
 I\le\int_0^M 2t(1/t-1)dt=1-(1-M)^2 .
$$
Consequently $q_*=1-M\le c=\sqrt{2d}$. This alone suffices for qualitative stability.

Recenter by a disk automorphism taking zero to a maximizing point, with the square root of its derivative multiplying the composed function. This is unitary on the Hardy boundary by change of angle and preserves $I$ by the area Jacobian. In this chart, after a constant phase, $f=\sqrt M+h$ with $h_0=h_1=0$. The first derivative vanishes by stationarity of the weighted square at zero and $M>0$. Thus $\|h\|_{H^2}^2=q_*$, $\int|h|^2 dA/\pi\le q_*/3$ and $\int |h|^4dA/\pi\le q_*^2$. The constant term of $f^2$ is orthogonal in area norm to its tail. Hence
$$
 I\le M^2+(2\sqrt{M q_*/3}+q_*)^2,\qquad
 1-I\ge q_*\left[\tfrac23(1-c)-4\sqrt{c/3}\right].
$$
Call the bracket $b$. Put $q=\min(c,2d/b)$ for $b>0$, otherwise $q=c$. The full outgoing singular vector $X$ now has squared overlap at least $(1-2\sigma)(1-q)$ with the first positive mode of a channel direction $u$. Only the outgoing temporal coordinate was selected by this argument. Apply the corresponding physical change of chart to the whole state, preserving the frequency split and filling. In the adapted chart the multiplication loop still has determinant one.

The expected number of particles outside this one orbital is at most
$$
 e^2=L+2\sigma+q ,
$$
by summing the subleading eigenvalues and using $\lambda_1\le1$. We may cap $e^2$ at one when bounding the squared norm of a projected **one-pair** vector.

## 4. Locate the hole without differentiating a noisy pulse

Write $A$ for the full one-pair amplitude, with particle index $i\ge0$, hole index $j\ge0$ meaning level $-1-j$, and the two channel slots suppressed. Its squared norm is at least $p-\delta$. Its component with the particle outside $i=0,u$ has norm at most $e$.

The first total-density lowering mode $J_1=\sum_{a,n} c^\dagger_{a,n-1}c_{a,n}$ annihilates the state. This follows from the determinant-one loop symmetry as in [40Z](quiet-proof.md). Test that identity against the vacuum and one-pair vectors. The first test gives $\operatorname{Tr}A_{00}=0$. In the second test, the contribution from the one-pair component is
$$
 A_{i+1,j}-A_{i,j+1}.
$$
The signs follow from the particle and hole commutators. Only the two-pair component can contribute in addition. Its number-reducing operator is the **finite** sum $D=\sum_a c^\dagger_{a,-1}c_{a,0}$. On a two-pair vector $v$,
$$
 \|Dv\|^2\le m\sum_a\|c^\dagger_{a,-1}c_{a,0}v\|^2
 \le m\sum_a\|c_{a,0}v\|^2\le2m\|v\|^2 .
$$
The two-pair probability is at most $\delta$. Testing on finite occupation vectors and then using these bounded projected maps avoids any continuity assumption for an unbounded current on the full Fock space. By the triangle inequality the norm with $j\ge1$ in $A$ is at most $h=e+\sqrt{2m\delta}$.

Rotate a **common** channel frame so that $u$ is the first direction. The amplitude for particle and vacancy both in that direction at $i=j=0$ is minus the trace on the remaining channels. Its squared modulus is at most $(m-1)e^2$ by Cauchy–Schwarz, since those particles are outside $u$. Retaining the other vacancy directions with particle $u$ and $i=j=0$ therefore leaves squared norm at least
$$
 1-B,\qquad B=(1-p)+\delta+m e^2+h^2 .
$$
This retained vector is a single transfer to $u$ from a perpendicular direction. When nonzero its normalization is an exact fully distinct minimum pulse by [41A](onepole-proof.md). Thus the trace distance is at most $\sqrt B$ capped at one. This proves the statement. For fixed finite $m$ the error is $O_m(\sqrt{1-p+\delta})$ near the minimum. We make no claim of a sharp constant.

## 5. Consequence for counting

At the stated three-channel design point use $L<2.001\times10^{-6}$, $\sigma<2.002\times10^{-6}$, $d<2.003\times10^{-6}$, $c<.00201$, $b>.56$, $q<7.16\times10^{-6}$. Hence $e^2<1.32\times10^{-5}$, $h^2<3.71\times10^{-5}$ and $B<.000079$. Every fixed measurement effect changes in probability by at most trace distance. Applying [41B](wavecount-proof.md) gives
$$
 P_1\le \min\left(1,\frac{1+e^{-1}}2+\sqrt B\right)<.693 .
$$
This comparison is uniform over allowed filters and all clock scales. It does not require adding bounds on each of infinitely many soft mode occupations. A different coupling to the charges or an operation conditional on a successful trial changes the observable.
