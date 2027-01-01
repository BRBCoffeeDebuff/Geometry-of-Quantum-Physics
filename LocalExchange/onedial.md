# 72I · One noisy detector with two controls

[Index](README.md) · [Prior work and test design](onedial-protocol.md) · [Program](onedial.py) · [Data](onedial-data.csv) · [Certificate](onedial-certificate.csv) · [Orders](onedial-terms.csv) · [Coefficients](onedial-coeff.csv) · [Scan](onedial-scan.csv) · [Trials](onedial-trials.csv) · [Replay](README.md#replay)

**One noisy detector with two controls is enough for an exact consistency test.** Mix two local wave signals by turning a dial. Ask if the result plus a fixed amount of random noise is above an adjustable threshold. Even if the threshold travels only a short distance, a complete set of such ideal responses can replace the [joint sign meter](twosigns.md). The hardware needs neither a gain estimate nor an increasingly precise threshold.

There are two limits. The test concerns products of the represented effects. Usual counts with separate settings only give their individual averages. And exact information is different from approximate information. Two very weak signals can have opposite signs and almost indistinguishable noisy readings.

![A fixed-noise threshold and the cost of recovering the signs of weak inputs](onedial.png)

## Test and conclusion

Use [72H's pair of commuting packet fields](twosigns.md) $F=(F_1,F_2)$ and P projecting the full Gaussian realization to the polynomial Hilbert space. Write $\Phi$ for the standard normal distribution function. Take a known **fixed** noise width $\sigma>0$, unit directions u dense modulo sign, and for each direction a set of distinct thresholds b with a finite accumulation point. The compressed effects are
$$
 E_{u,b}=P\,\Phi((u\cdot F-b)/\sigma)|_{\mathcal H}.
$$
Use equal field units for b and $\sigma$. On a zero fiber insert the same response to zero. Each effect separately obeys the weak distant field identity by full-space locality. For every ordered pair of settings let T be the vacuum scale block of the ordinary product of the two effects. Require
$$
 \langle vq,Tp\rangle_0=\langle q,T(vp)\rangle_0
$$
for every pair of scalar polynomials.

This condition is equivalent to [70Z's weighted determinacy](sharpcriterion.md). The strongest part is how little of the algebra we tested. The [71B single-bit criterion](onebit.md) can already use an off-center threshold that senses the scale if one assumes the full translated apparatus algebra and its product locality. Here there are **no translations of the apparatus, no products longer than two, and only vacuum scale matrix elements**. The price is a family of calibrated settings. A universal result for four settings does not follow.

### Proof by separating measures

For each bounded operator A on $\mathcal H$ and fixed vectors, a matrix element linear in A is continuous in the weak operator topology. Let a finite linear combination of matrix elements annihilate all the listed effects. The joint spectral measure of the two commuting fields in the enlarged space, tested against those same vectors, defines a finite complex measure $\nu$ on the plane. At each tested direction
$$
 H_u(b)=\int \Phi((u\cdot x-b)/\sigma)\,d\nu(x)
$$
vanishes at all tested thresholds.

This function is entire in b. Along the real line the integrand has magnitude at most one. Moving vertically by a bounded distance adds a bounded amount uniformly in x, by integrating its Gaussian derivative. Thus one can integrate the holomorphic function against any finite measure, even for unbounded signal support. By the identity theorem $H_u$ vanishes everywhere. Its negative derivative is the convolution of the projected measure with the Gaussian density. The Gaussian Fourier transform is nowhere zero. Hence the Fourier transform of $\nu$ vanishes on the whole line through u. Density of directions and continuity give zero on the plane. By uniqueness $\nu=0$.

In particular the same functional annihilates the compression B of the product of signs, including the zero convention in 72H. By separation, B is in the weak operator closure of the linear span of the listed effects. Fix the second factor in the scale identity. The identity is linear and weakly continuous in the first, so holds with B there. Now vary the second in the same way. Thus $B^2$ passes the test. This **successive** argument needs neither a joint product limit nor bounded coefficients for reconstructing B. The result follows by 72H. Conversely, when all weights are determinate the projection removes nothing and every such product commutes with the scale.

A single threshold at zero would make the responses minus one half odd under simultaneous reversal. Their linear span together with constants cannot recover the nonconstant even sign product on a symmetric positive fiber. This breaks the reconstruction proof. It says nothing decisive about what their products alone might force.

## A fixed four-setting witness for one ambiguous model

In the lognormal example with mean one and log variance four put $\sigma=1$. Write
$$
 g(x)=\Phi(x-1)+\Phi(-x-1),\qquad
 D=P[g(F_1)-g(F_2)]|_{\mathcal H}.
$$
Each two-sided tail uses the upper-tail settings at $+1,-1$ and a constant. The constants cancel in D. The two packets have equal vacuum tails at every v. Their difference thus has **zero** vacuum mean independently of v. Nevertheless the vacuum block T of $D^2$ gives
$$
 \Delta=e^8\langle u_0,T u_2\rangle-\langle u_1,T u_1\rangle
 >.01065
$$
in [72G notation](compressedcos.md). Numerically it is .07085983. At least one of the sixteen ordered products in the expansion fails its normalized identity by more than $.01065/16$ in absolute value. This is an existence statement with a single predeclared contrast.

### Calculation

Let $y=(1+v)^{-1/2}$ and let $\phi$ be the standard normal density. On the vacuum the even coefficients of the two-sided tail above order zero are
$$
 c_r(v)=2\phi(y)\frac{\mathrm{He}_{2r-1}(y)}{\sqrt{(2r)!}}
             \left(\frac{v}{1+v}\right)^r,\qquad r\ge1 .
$$
Integrate the normalized Hermite functions over the two tails after conditioning on the normalized noisy coordinate, just as in [72H](twosigns.md). The scalar terms cancel. The two packets give orthogonal excitations with the same scale projections. For normalized scale monomials $u_i$, let $A_{ri}$ be the column indexed by $k\ge r$ with entries $\langle u_k,c_r u_i\rangle$. Write $G_r$ for the tail Gram matrix $e^{-2(k-l)^2}$ and $\lambda=1-2e^{-2}/(1-e^{-6})$. Then
$$
 \langle u_i,T u_j\rangle=2\sum_{r\ge1} A_{ri}^{*}G_r^{-1}A_{rj},\qquad
 G_r\ge\lambda I .
$$

### An infinite certificate without quadrature

The following details bound all occupations and degrees. Define
$$
 H(k,i)=\frac{e^{-2(k-i)^2+1.5-2(k+i)}}{\sqrt\pi},\qquad
 L(k,i)=\frac{H(k,i)}{\sqrt{1-e^{-8(k-i+1)}}}\quad(k\ge i).
$$
Since $c_1=\pi^{-1/2}v^{-1/2} f(\log v)$ with
$$
 f(l)=(1+e^{-l})^{-3/2}\exp[-1/(2(1+e^l))],
$$
the entry of $A_{1i}$ equals $H(k,i)$ times the mean of f in a Gaussian of variance four and mean $4(k+i)-4$, by completing the square. Thus the column norm from k onward is bounded by L by a geometric sum. The corresponding bound for $A_{2i}$ is $\sqrt3 L/2$, since $|c_2|\le\sqrt3 c_1/2$.

First isolate $u_1$ in the order-one projection. For columns $i=0,2$ their first entries x and y' satisfy
$$
 x\ge X=H(1,0) f(0)/2,\quad
 y'\ge Y=3 H(1,2) f(4)/4.
$$
The first bound uses symmetry and the second Chebyshev at two standard deviations below the tilted mean. Put $R(l)=e^{-2l^2}/\sqrt{1-e^{-4(2l+1)}}$. The remaining basis vectors are $u_k-\langle u_1,u_k\rangle u_1$, $k\ge2$. Their Gram is at least $\lambda I$ by minimizing the original quadratic form over the first coefficient. Hence the residual inner product costs at most a fraction
$$
 d=\frac{(L(2,0)/X+R(1))(L(2,2)/Y+R(1))}{\lambda}<.288
$$
of $xy'$, by Cauchy–Schwarz on these two residual columns. The positive off-diagonal contribution is at least $2e^8 X Y(1-d)$. Subtract at most
$$
 \frac{2L(1,1)^2}{\lambda}
 +\frac{3(e^8 L(2,0)L(2,2)+L(2,1)^2)}{2\lambda}
 +\frac{e^8 R(3)R(1)+R(2)^2}{2\lambda}.
$$
These are the order-one diagonal, both order-two terms and the entire higher tail. For the tail, $\sum_{r\ge1}c_r(v)^2\le1/4$ since a variable in $[0,1]$ has variance at most $1/4$. Jensen with the positive normalized monomial products gives $\sum_{r\ge3}\|A_{ri}\|^2\le R(3-i)^2/4$. The difference of the bounds is .01065242 to eight decimals. This avoids any inference from a finite matrix to an infinite inverse.

Direct integration of the tail functions checks the coefficients. The smoothed column integrals use Gaussian quadrature with log means $4(k+i)-2$. Refining polynomial degree from 20 to 36, pairs from 4 to 10 and nodes from 128 through 512 changes the reported result by less than $10^{-8}$. A positive five-point gain support passes. Identical packets make D zero.

## What the detector can check

Take two inputs $(a,a),(a,-a)$ at positive amplitude a. Their sign products differ by two. For any single noisy reading at unit width the largest rate difference is $2\Phi(a)-1$, attained on the second coordinate at threshold zero. This follows by maximizing a Gaussian interval probability of length at most $2a$. Any linear synthesis reproducing that difference needs sum of absolute coefficients at least $2/(2\Phi(a)-1)$, diverging for weak signals. Exact separation of measures is a poor substitute for a stable laboratory estimate in that limit.

At $a=1$ the conventional rates are .841345 and .158655. The simulated second-channel records at 2,000 independent trials per arm give .8465 and .1605 with seed 72009. Reject equal rates for a difference above .30. Allowing .03 calibrated bias per arm the Hoeffding false alarm and miss bounds are $e^{-115.2}$ and at most $e^{-208.2}$. Measure offset, total noise, polarity and losses independently and retain missed events. For quantum packet preparations with independent Gaussian spread s and detector noise width w replace a by $a/\sqrt{s^2+w^2}$ in the rates. Classical additive noise gives exactly the same formula.

**Decision.** The fixed-noise construction removes the assumed joint binary apparatus. It retains a calibrated larger-space response and a condition on ordinary products after projection. Measuring the four individual rates cannot establish that condition. The conventional optical model remains shorter for those rates, and no new spacetime geometry or quantum of action is established.
