# Smoothness from selected odd arrays at a fixed tapped fraction

[Picture](oddtaps.md) · [Prior results and plan](oddtaps-protocol.md) · [Numerical comparison](oddtaps-check.md)

## Premises and claim

Let $0\le Q\le1$ be a continuous, normalized quiet scan on one complex mode, with measure $d\lambda=d^2z/\pi$. In particular $Q$ is integrable and square integrable. Use the same unitary mixing, independent copies and integration over ignored outputs as in [46C](oneabsent-proof.md). The two copies enter a balanced mixer. Ignore the sum port. In the difference beam call $A(r)$ the probability that the part with power fraction $1-r$ is quiet when fraction $r$ is ignored. We need the following relation at the specified settings only,
$$
 A(r)=\frac1r\iint e^{-(1-r)|z-w|^2/(2r)}Q(z)Q(w)\,d\lambda(z)d\lambda(w),\qquad
 A(0)=2\int Q^2\,d\lambda\le1.
$$
This is the diagonal case of [36K Eq. (1)](parity-proof.md). Inverse mixing inserts the difference $(z-w)/\sqrt2$. Combining that beam with a blank and integrating over the tap gives the Gaussian factor and the Jacobian $1/r$. Equivalently integrate the joint main-silence formula of 46C over $a=\sqrt2 z$ in the sum port. Its Jacobian **two** at $r=0$ is essential.

Let $R=1/16$, $m=3,7,15,31,\ldots,2^j-1,\ldots$ for $j\ge2$ and $h=R/m$. Assume only the following sign at each of these orders,
$$
 D_m=\sum_{i=0}^m(-1)^{m-i}{m\choose i} A(ih)\ge0.
$$
A sufficient apparatus premise is that all the ignored subsets of $i$ taps in this setting have probability $A(ih)$ of quiet throughout their complement, including the main arm. Inclusion–exclusion gives exactly the chance of quiet main and **all** taps firing. This is a demanding consistency rule, particularly in the presence of dark counts. A full physical joint table entails other inequalities. Only these scalar signs enter the proof. We do not assume a probability generating function for $A$.

**Conclusion.** $Q$ is the restriction of an entire function in the complexified two real coordinates. In particular the smoothness hypothesis of 46C can be replaced by these consistency tests. They do not imply a pure state without the missing-slope hypothesis. Thermal light is a counterexample.

## The spectral integral

Write $\phi(k)=\int e^{ik\cdot z}Q(z)d\lambda(z)$ using real two-coordinate vectors. Let $\nu$ be the pushforward of $|\phi(k)|^2d^2k/(2\pi)$ under $x=|k|^2/2$. Gaussian transformation and Plancherel give
$$
 A(u)=\int f_x(u)d\nu(x),\qquad
 f_x(u)=\frac{\exp[-xu/(1-u)]}{1-u},\quad
 \nu([0,\infty))=A(0).
$$
At $u=0$ this uses the square-integrable limit. The **positive** spectral measure follows from independent identical inputs. For the calibrated blank, $\phi=e^{-|k|^2/4}$ and the integral is 1 at every setting.

Put $K_m(x)=\Delta_h^m f_x(0)$, with the same forward difference as $D_m$. We bound the positive contribution from $x\le4m$ and show that all $x\ge64m$ contribute with the opposite sign and a known minimum magnitude.

## Three bounds

1. At real $0\le u\le R$, Taylor expansion at $u$ by the [Laguerre generating formula](https://dlmf.nist.gov/18.12.E13) gives
$$
 f_x^{(m)}(u)=\frac{m! f_x(u)}{(1-u)^m}L_m\left(\frac{x}{1-u}\right).
$$
The roots of $L_m$ are at most $4m$. Indeed $(-1)^m m! L_m$ is the characteristic polynomial of the tridiagonal matrix with diagonal $2j+1$, $0\le j<m$, and off-diagonal $j+1$ from position $j$ to $j+1$, by the three-term recurrence. The maximum absolute row sum is at most $4m$. For $x\ge4m$ the derivative is nonpositive at odd $m$. The same is true of $K_m(x)$, which is the integral of this derivative at $u=t_1+\cdots+t_m$ over $[0,h]^m$. For even $m$ the high-frequency sign would be positive.

2. At $x\ge64m$, multiplying out the root factors gives
$$
 -f_x^{(m)}(u)\ \ge\ [(1-4/64)x]^m e^{-xu/(1-R)}.
$$
Indeed each factor $x/(1-u)-\xi_j$ is at least $(1-4/64)x$ and all discarded powers of $(1-u)^{-1}$ are at least one. Integrating this product over the cube gives $-K_m(x)\ge B^m$ where
$$
 B=(1-4/64)(1-R)\left(1-e^{-64R/(1-R)}\right)>.866 .
$$

3. At $0\le x\le4m$, on the complex circle $|z-u|=1/2$, $|1-z|\ge1/2-R$ and $\Re(z/(1-z))\ge-1/3$. For the latter, $1/(1-z)$ has minimum real part $1/(1-u+1/2)$ on this circle. Cauchy's derivative bound then yields
$$
 |K_m(x)|\le h^m m!\frac{2^m e^{4m/3}}{1/2-R}
 \le\frac{B_0^m}{1/2-R},\qquad B_0=2R e^{4/3}<.475 .
$$

Combining the signs inside the finite difference integral gives
$$
 \boxed{\nu([64m,\infty))\le \frac{A(0)}{1/2-R}\left(\frac{B_0}{B}\right)^m}.
$$
The constants are sufficient and have not been optimized. Successive tested orders are $m,2m+1$. For $64m\le x<64(2m+1)$ one has $m>(x/64-1)/2$. Thus $\int e^{c x}d\nu(x)<\infty$ for any $0<c<\log(B/B_0)/128$. Cauchy–Schwarz against this Gaussian weight makes $|\phi(k)|e^{d|k|}$ integrable for every finite $d$. Fourier inversion extends $Q$ to an entire function, with termwise differentiation on compact sets. Continuity identifies the original pointwise scan. Without this last regularity it identifies a representative up to null sets.

## Smaller divisions, finite errors and scope

If instead an unbounded sequence of odd orders is available, with arbitrarily small $h$ at each order, the sign yields smoothness even with unbounded gaps between orders. Divide by $h^m$. On $[0,4m]$ the quotient stays bounded at fixed $m$ as $h\downarrow0$. On the upper part its negative is nonnegative. Fatou gives a finite integral there of $-m! L_m(x)$, a polynomial growing as $x^m$. Thus every moment of $\nu$ is finite and Fourier inversion gives all derivatives. This second argument is unnecessary for the fixed total fraction result.

If the assumed sign is only $D_m\ge-\delta_m$, add $\delta_m B^{-m}$ to the boxed bound. Separate errors $\epsilon$ on each $A$ can cost $2^m\epsilon$ in $D_m$. Direct observation of an event avoids such subtraction in a data table, but still requires calibration of the marginal identities. One cannot conclude global smoothness at fixed error. Neither this argument nor the [claim with a complete count law](parity-proof.md) establishes actual detection of quantized action.

For a conventional difference count $n$, the all-tap event has probability $R^n m!\,{n\brace m}/m^n$ for $n\ge m$ and zero otherwise, where the braces count partitions into $m$ nonempty groups. This follows by allocating all $n$ to the taps and counting surjections. It is bounded above by $R^m$. A thermal distribution with mean $\mu>0$ gives $A(r)=1/[1+\mu(1-r)]$, obeying all the signs, with nonzero first derivative at zero. The [missing count](oneabsent.md) is independent information.
