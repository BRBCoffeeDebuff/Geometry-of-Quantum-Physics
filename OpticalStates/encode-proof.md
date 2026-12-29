# 39N · Exact recovery, instability and optimal continuous memory

[Reader](encode.md) · [Screen](encode-protocol.md) · [Finite certificate](encode-bounds.md) · [Controls](encode-check.md)

## 1. A precisely stated change of task

Use real square-integrable waveforms and the action units of [39L](ending-proof.md). Define $X=\{f\in L^2(0,1):\int f=0\}$ with the real $L^2$ inner product. The past $f(a)$ at age $a$ is the measured field at time $-a$. Its norm is at most one. The return $w(x)$ at time $x$ is also in $X$. Allow all of $X$ at the output. Both intervals have unit duration. The previous positive box is **outside** this zero-area past class. One could subtract a known reference and process variations.

Minimize
$$
J_f(w)=\mathcal A(f\ \mathrm{followed\ by}\ w)+\lambda\|w\|^2,\qquad \lambda>0.
$$
In physical units the energy price has units of time. We use $\lambda=1/8$ in units of the interval duration. A fixed penalty differs from adjusting the multiplier individually to enforce a fixed energy limit as in [39M](afford-proof.md).

Let $P$ remove the mean and define operators on $X$ by
$$
H w=P\left[-\frac1\pi\int_0^1\log|x-z|\,w(z)\,dz\right],\qquad
C f=P\left[-\frac1\pi\int_0^1\log(x+a) f(a)\,da\right].
$$
Both kernels are square integrable. $H$ is self-adjoint and positive by the zero-area Fourier norm. $A=H+\lambda I\ge\lambda I$ is invertible. The logarithmic quadratic from [39L](ending-proof.md) gives by completion of the square
$$
w_f=-A^{-1}Cf,\qquad
J_f(w)-J_f(w_f)=\|A^{1/2}(w-w_f)\|^2 .
$$
The finite-energy optimum is unique. Define $T=-A^{-1/2}C$. The output $A^{1/2}w_f=Tf$ measures errors in the norm appropriate to the cost.

## 2. Why the exact return knows the whole past

If $Cf=0$ the cross potential before removing the mean is constant on $(0,1)$. Its derivative gives $\int_0^1 f(a)/(x+a)\,da=0$ for $0<x<1$. This Stieltjes transform is real analytic for all $x>0$, hence vanishes there. For $x>1$, expanding in $a/x$ shows that every polynomial moment of $f$ is zero. Polynomials are dense in $L^2(0,1)$, so $f=0$. This proves injectivity of $C,T$ and $f\mapsto w_f$. The energy penalty is known and common to the inputs. Equating optima under unknown, input-dependent penalties is a different inverse problem.

On the other hand $C$ is compact and the bounded factors preserve compactness. An orthonormal sequence of pasts goes weakly to zero, so its returns converge in norm to zero. No continuous inverse at the origin exists even on the image of the closed unit ball. These are familiar properties of analytic continuation and smoothing. The log potential and its **derivative** have different stability, as noted in the [prior work](encode-protocol.md).

**A quantitative example.** Let $P_m$ be the Legendre polynomial with $P_m(1)=1$. For $m\ge1$ take
$$
f_m(a)=\sqrt{2(2m+1)}P_m(4a-3)\mathbf1_{[1/2,1]}(a).
$$
Its norm is one and moments of degree below $m$ vanish. Expand $\log(x+a)$ about $a=3/4$. The expansion parameter $(a-3/4)/(x+3/4)$ has modulus at most $1/3$ on the support. After degree $m-1$ the remainder has magnitude at most $3\cdot3^{-m}/(2m)$. Cauchy–Schwarz on the half-length support and the norm of the resolvent give
$$
\|w_{f_m}\|\le\frac{3\,3^{-m}}{2\sqrt2\,\pi m\lambda}.
$$
At $m=10$ and the primary price this is below $4.575\times10^{-6}$. Either sign of the input is then consistent with a measured zero return within that absolute noise radius. Any estimator must make a past error at least one on one of the two data-generating possibilities. This is a worst-case noise statement, independent of a discretization.

## 3. Best possible control from a finite memory

The system must transmit all information needed for the return through an encoder into $\mathbb R^k$ continuous in input norm. An arbitrary decoder may use those numbers, fixed functions and a clock. It has no copy of the past, additional variable state or access to the source. This is a deterministic worst-case problem. The radius is one, and the performance metric is excess $J$.

If $\sigma_1\ge\sigma_2\ge\ldots$ are the singular values of $T$, the smallest possible worst-case excess is
$$
\boxed{\sigma_{k+1}^2.}
$$
For the upper bound retain the $k$ inner products with the leading right singular functions. Sum their corresponding scaled left singular functions and apply $A^{-1/2}$. The rest has squared norm at most $\sigma_{k+1}^2$. For the lower bound restrict the encoder to the unit sphere of the first $k+1$ right singular functions. By Borsuk–Ulam an antipodal pair has the same stored numbers. Its two targets are $\pm Tf$ with norm at least $\sigma_{k+1}$. A single decoded output misses at least one by that distance. This is the [standard width argument](encode-protocol.md). Only the encoder must be continuous for this lower bound.

All singular values are positive since the compact operator is injective on an infinite-dimensional space. Exact performance therefore needs more than any fixed finite number of continuous readings. With discontinuous encodings and unbounded precision, a single real can carry an entire countable sequence of real basis coefficients by interleaving their canonical binary digits at disjoint positions, after a bounded injective rescaling. Such a model has no useful stability to reading errors. A finite-dimensional physical oscillator may also carry more information than an output lamp reveals. Count its actual state at the cut.

The calculation predicts the best waveform for an imposed task and the number of coordinates sufficient to reach a given cost. It leaves open whether any optical source realizes these maps. It does not turn a hypothetical boundary into a detector.
