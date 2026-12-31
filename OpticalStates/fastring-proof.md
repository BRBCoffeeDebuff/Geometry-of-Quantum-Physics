# 44V · Minimum group delay, freely placed settings and a chord rule

[First picture](fastring.md) · [Literature screen](fastring-protocol.md) · [Numerics](fastring-check.md)

## Result and domain

Let $N\ge2$, $s_j=e^{it_j}$ distinct. Use the time and phase convention of [44U](twodelays-proof.md). A single input produces a finite complex column $h(z)$ analytic on a neighborhood of the closed unit disk, with $\|h\|\le1$ on the circle. At the chosen frequencies $h(s_j)=u_j$ are orthonormal unit vectors, allowing independent constant phases in different ports. Define
$$
 d_j=\Re[u_j^\dagger s_j h'(s_j)],\qquad T=\sum_j d_j.
$$
A physical group delay is $d_j\tau$ for calibrated step $\tau$. Phase is defined modulo $2\pi$, and we compare frequencies within one period. Rational stable feedback is included. The quantity minimized is a sum of endpoint derivatives of one column, not its maximum path length, total number of components, first-arrival time or energy carried by one event.

1. Allow both the device and settings to vary. Then $T\ge N(N-1)/2$. Equality forces regular spacing up to a rotation and reordering. The entire transfer is the discrete Fourier interpolant, unique for the given complex endpoint vectors.
2. For any **fixed** distinct settings and any positive prices $w_j$, minimize $\sum w_jd_j$. The optimal column is unique and lossless. Its powers for $z$ on the unit circle away from the settings are
$$
 \boxed{p_j(z)=|u_j^\dagger h_*(z)|^2=
 \frac{w_j/|z-s_j|^2}{\sum_k w_k/|z-s_k|^2}.} \tag{1}
$$
Use the limiting values at the settings. The $w_j$ are prices in a design objective, **not** independently derived gains, time probabilities or source populations. Positive prices are essential for the uniqueness argument below.

These are consequences of the boundary Pick relation and spectral factorization. The [precedents](fastring-protocol.md) include minimization of a group-delay trace, equal-step clocks and Shepard interpolation. The formulation here tests a conditional explanation, without claiming historical priority.

## 1. Delays make a Gram matrix

Let $K$ have diagonal $d_j$ and off-diagonal
$$
 K_{ij}=\frac{1-u_i^\dagger u_j}{1-\bar s_i s_j}.
$$
The following argument also permits nonorthogonal unit endpoints. With $z$ uniform on the circle define the vector functions
$$
 Q_j(z)=\frac{(h(z)-u_j,\sqrt{1-\|h(z)\|^2})}{z-s_j}.
$$
Then $K_{ij}=\langle Q_i^\dagger Q_j\rangle$, where brackets denote averaging. For the diagonal, Poisson averaging of $1-\Re[u_j^\dagger h(r s_j)]$, division by $1-r$ and the limit $r\uparrow1$ give $d_j$ as in [44U](twodelays-proof.md). The smooth numerator vanishes at least quadratically at a boundary minimum.

For $i\ne j$ the numerator of the product is $M=1-u_i^\dagger h-h^\dagger u_j+u_i^\dagger u_j$. It vanishes at both nodes. Use
$$
 \frac{1-\bar s_i s_j}{(\bar z-\bar s_i)(z-s_j)}
 =\frac1{1-\bar s_i z}+\frac1{1-\bar z s_j}-1 .
$$
Insert a radial factor $r$ in each denominator on the right, average against $M$ and pass to the limit. The zeros of $M$ dominate both apparent singularities uniformly for $r\ge1/2$. Nonnegative Fourier modes of $h$ give respectively $1-u_i^\dagger h(0)$ and $1-h(0)^\dagger u_j$ for the first two terms. Subtracting the mean of $M$ leaves $1-u_i^\dagger u_j$. This proves the identity, in particular $K\succeq0$. For a lossless network the same entries are inner products of the internal steady states by conservation in [44U](twodelays-proof.md).

## 2. Free settings

Write $s=(s_1,\ldots,s_N)^T$. From now on use orthonormal endpoints unless specified. For $r=\bar s_i s_j\ne1$ each off-diagonal contribution $r/(1-r)$ to $s^\dagger Ks$ has real part $-1/2$. Therefore
$$
 \Delta=T-N(N-1)/2=s^\dagger K s=
 \left\langle\left\|\sum_j s_j Q_j\right\|^2\right\rangle\ge0 . \tag{2}
$$

Equality implies $K s=0$. Divide its $i$th row by $s_i$ and take real and imaginary parts. Then
$$
 d_i=(N-1)/2,\qquad \tfrac12\sum_{j\ne i}\cot((t_j-t_i)/2)=0 .
$$
The second condition is equilibrium for
$$
 V(t)=-\sum_{i<j}\log|e^{it_i}-e^{it_j}|.
$$
Order the unwrapped angles in a single period. On this convex set the Hessian in direction $b$ is
$$
 \sum_{i<j}\frac{(b_i-b_j)^2}{4\sin^2((t_i-t_j)/2)}
 \ \ge\ \frac N4\sum_i (b_i-\bar b)^2 .
$$
Fix their common mean to remove rotation. The regular polygon is critical by pairing opposite differences, so strict convexity proves uniqueness.

There is also a stability bound. Let $t^*$ be the ordered regular angles with the same mean. Strong convexity along the segment gives
$$
 \frac{\|t-t^*\|_2}{\sqrt N}
 \le\frac4{N^{3/2}}\|\nabla V(t)\|_2
 \le\frac4{N^{3/2}}\sqrt{T\Delta}.
$$
Indeed $\nabla V$ is the imaginary part of $(Ks)_i/s_i$ and $K^2\preceq T K$. The angles are in radians. The bound can be loose for crowded settings.

At regular settings $s_j^N=\xi$ use
$$
 h_F(z)=\sum_j \ell_j(z)u_j,\quad
 \ell_j(z)=\frac1N\sum_{k=0}^{N-1}(z/s_j)^k .
$$
Discrete Fourier orthogonality gives unit norm on the circle and coefficient vectors of equal squared norm $1/N$ orthogonal to one another. All delays equal $(N-1)/2$. Since $\sum s_j/(z-s_j)=N\xi/(z^N-\xi)$, (2) gives the exact remainder
$$
 \Delta=N^2\left\langle
 \frac{\|h-h_F\|^2+1-\|h\|^2}{|z^N-\xi|^2}\right\rangle .\tag{3}
$$
This proves attainment and uniqueness and separates missing power from coherent error. The familiar power curve is
$$
 |\ell_j(e^{it})|^2=
 \frac{\sin^2(N(t-t_j)/2)}{N^2\sin^2((t-t_j)/2)}.
$$

## 3. Fixed arbitrary settings and prices

Let $P(z)=\prod_j(z-s_j)$ and $L_j(z)=P(z)/(z-s_j)$. The trigonometric polynomial $\sum_j w_j |L_j|^2$ is strictly positive on the circle. By Fejér–Riesz take its outer spectral factor $R$ of degree at most $N-1$, with no zero in the closed disk. This can also be seen by pairing reciprocal conjugate roots of the Laurent polynomial after clearing denominators, choosing the exterior roots and normalizing at one point. Define
$$
 a_j=R(s_j)/L_j(s_j),\qquad
 h_*(z)=\frac{\sum_j a_j L_j(z)u_j}{R(z)} .
$$
Then $|a_j|^2=w_j$ and polynomial interpolation gives $R=\sum a_jL_j$. Thus the column is analytic, has the correct endpoint **vectors**, and has unit boundary norm by orthogonality. Its powers are exactly (1). The global phase of the factor cancels.

For any competing column write $K_{\rm off}$ for its matrix with diagonal set to zero. This matrix depends only on the prescribed settings. From the Gram identity,
$$
 \sum_j w_j d_j + a^\dagger K_{\rm off}a
 =\left\langle |R/P|^2\big(\|h-h_*\|^2+1-\|h\|^2\big)\right\rangle . \tag{4}
$$
Indeed $\sum a_j Q_j$ has exactly these two parts multiplied by $R/P$. The candidate sets the right side to zero. Hence it is a global minimum and every minimizer agrees with it. Its exact price is $-a^\dagger K_{\rm off}a$. No stationarity approximation or numerical optimization is required. The weight on the circle is $\sum w_j/|z-s_j|^2$. This also explains why a time comparison is especially sensitive to errors near the chosen nodes.

### Can a finite passive circuit attain it?

At the optimum $K a=0$. The null space has dimension exactly one. With $S=\operatorname{diag}(s_i)$, $K-SKS^\dagger=I-ss^\dagger$ by inspection. Any null vector perpendicular to $s$ would give a nonpositive left quadratic form and a strictly positive right one. Thus $K=W^\dagger W$ with $N-1$ rows in $W$. Write $v_i$ for its columns. The two lists
$$
 x_i=(1,s_i v_i),\qquad y_i=(u_i,v_i)
$$
have identical Gram matrices by construction. The $y_i$ are linearly independent, so $x_i$ form a basis of $\mathbb C^N$. The linear map $U:x_i\mapsto y_i$ is an isometry. It can be completed with unused inputs for a lossless mixer. Feed the last $N-1$ outputs back through a delay $z$ on each.

For clarity the internal block $D$ of $U$ has spectral radius strictly below one. If $Db=\lambda b$ for a unit $b$ and $|\lambda|=1$, norm conservation gives $U(0,b)=(0,\lambda b)$. Inner products with $x_i,y_i$ give $(s_i-\bar\lambda)b^\dagger v_i=0$. At most one node can contribute and $Wa=0$ with every $a_i\ne0$ removes that one as well, contradicting full row rank. Thus the feedback equations are regular on the closed disk. Their internal states at the nodes are $v_i$, yielding the specified delays. Uniqueness in (4) identifies the resulting transmission with $h_*$. This realizes the column without prescribing the chord fractions to the mixer.

## 4. What the geometry has and has not supplied

The proof uses fixed linear mixing, one input, a delay step with a fixed time origin, perfect distinguishability of the designated outgoing waves, and a chosen delay objective. Equal spacing is deduced only when settings can vary and prices are equal. The chord is the distance between two phase factors after one time step. Powers are squared projections by definition of normalized field power. The usual quantum one-excitation law assigns the same probabilities. Neither a discrete detector event nor a fixed action scale follows. For nearly colliding frequencies the design can store the wave for a very long time. See [the checks](fastring-check.md) for finite resolution, leakage and a failed phase convention.
