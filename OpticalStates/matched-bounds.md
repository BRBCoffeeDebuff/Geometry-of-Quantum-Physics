# 39T · How far can an untried pulse improve the result?

[Reader](matched.md) · [Shape theorem](matched-proof.md) · [Method screen](matched-design.md) · [Checker](matched_cert.py) · [Trials](matched-trial.csv)

## 1. A residual that covers the continuum

Restrict to odd weights by [§2](matched-proof.md#2-why-the-optimum-has-equal-and-opposite-halves). Use even slopes $g=h'$ of integral zero. On this closed subspace take compressed operators $A=H+\lambda I$, $C=J^*J$, with $Jg(x)=\int_0^xg(u)\,du$ and $\lambda=1/(4E)$. $H$ is the logarithmic convolution on this interval. Thus $V=\langle g,Hg\rangle$, $D=\langle g,g\rangle$ and $\|h\|^2=\langle g,Cg\rangle$.

The compact positive operator $A^{-1/2}CA^{-1/2}$ has largest eigenvalue $\gamma_E$. Its second eigenvalue is at most $b=1/(8+\pi^2/E)$ by the codimension-one restriction $a_2=0$ in the angular basis and the derivative bound. Take any trial with $a=\langle g,Ag\rangle$ and Rayleigh quotient $r=\|h\|^2/a>b$. The variance of this operator on $A^{1/2}g/\sqrt a$ is at least $(\gamma_E-r)(r-b)$. Indeed the expectation of $(\gamma_E-X)(X-b)$ in its spectral law is nonpositive. The variance is also no larger than the expectation of $(X-l)^2$ at any fixed $l$. Using $A\ge\lambda I$ gives the Temple bound
$$
r\le\gamma_E\le r+\frac{\|Cg-lAg\|^2}{\lambda a(r-b)}.
$$
In the residual subtract the mean of the uncompressed expression. The interval upper bound uses a rational $l\le r$ also in place of $r$ in the gap, retaining an upper estimate for the first $r$. This calculation includes variations away from the trial space. A direct trial expansion of the strong equation for $h$ gave a much bigger residual near the two edges. Working with primitives removes that difficulty.

## 2. Computing exactly with polynomials

Use $\ell_k(x)=P_k(2x-1)$, with $P_k$ the Legendre polynomial. Trials are combinations of $\ell_{2j+1}-\ell_{2j+3}$, $0\le j<n$, with coefficients from the [array](matched-trial.csv) divided by $10^{10}$. They are odd about the midpoint and vanish at the endpoints. Normalize before using as an incident signal. The floating-point generalized eigenvalue calculation chooses coefficients only. Enclosures are independent of its accuracy.

Put $L(x)=\log(x/(1-x))$, $Q_h(x)=\int_0^1[h(y)-h(x)]/(y-x)\,dy$. Integration by parts at both sides of the logarithmic singularity gives
$$
\pi Hg=Q_h-h L,\qquad Cg(x)=\int_x^1 h(y)\,dy
$$
before projection. For free action of an arbitrary zero-area polynomial use its primitive in place of $h$. The first and second log moments of $x^j$ are
$$
\int_0^1 x^j L(x)\,dx=\frac{H_j}{j+1},\qquad
\int_0^1 x^j L(x)^2\,dx=\frac{H_j^2-H_j^{(2)}+\pi^2/3}{j+1}.
$$
Here $H_j^{(k)}=\sum_{i=1}^j i^{-k}$, $H_j=H_j^{(1)}$. Differentiate the beta integral for $x^{j+z}(1-x)^{-z}$ twice at zero, using its product $\pi z\prod_{i=1}^j(1+z/i)/[(j+1)\sin(\pi z)]$. For the squared residual, group terms into a rational and coefficients of $1/\pi,1/\pi^2$. Enclose the last two terms according to their signs with $3.141592653589793238462<\pi<3.141592653589793238464$ from [39M](afford-proof.md). The remaining comparisons use fractions. Files show rounded numbers.

The [bounds](matched-bounds.csv) for $E=10.5$ with twelve terms give
$$
0.15302596<\gamma_{10.5}<0.15302640.
$$
The cubic achieves 0.15219720 or **over 99.45%** of optimum. With one unit the lower guarantee for the same shape is 96.61%. With 100 it is 99.21%. This compares information, proportional to the inverse variance of the calibrated normal reading, across all source shapes and the probe class of 39R.

## 3. Every energy split

Let $\rho(x)=1/\gamma_{1/x}$, where $x$ is reciprocal meter energy. By the shape theorem this is the infimum of $V+xD/4$ over unit odd weights. It is concave, increasing, with every contributing affine slope at least $\pi^2$. At fixed required strength $S$, cost is at least $E+S\rho(1/E)$.

* For $E\le9$, lower-bound $\rho(1/E)$ by $\rho(1/9)+\pi^2(1/E-1/9)$. The resulting cost decreases up to 9 for both targets here.
* Between consecutive meter budgets $9,10.5,12,20,40$, take the chord of the certified lower values of $\rho$ in reciprocal energy. For chord $c+u/E$ the minimum of $E+S(c+u/E)$ occurs at $\sqrt{Su}$ clamped to the interval. The checker rounds square roots down to units of $10^{-15}$ only in the lower expression $Sc+2\sqrt{Su}$.
* For $E\ge40$ use $\rho\ge4$. For upper bounds take the explicit trial at 10.5 and buy the necessary signal strength. No optimization of its power split is needed.

The [resulting bounds](matched-joint.csv) bracket the minimum for $S=10.65$ between **80.0953 and 80.0961**. This is an information target, including arbitrary final measurements on the fixed bank. For a Gaussian reading followed by 32 messages use the [39S converses](replycost-bounds.md) and [construction](replycost-proof.md). $S\le10.62$ fails and $S\ge10.65$ suffices, giving an infimum between **79.8990 and 80.0961** for that actual decision. This inference assumes the response target remains the old one with a separately encoded amplitude. A different final measurement need not have a Gaussian distribution.

At $B=70$, $E=10.5$, the explicit cubic achieves $S=10.653804\ldots$. The ideal timed ramp ceiling gives $S\le10.30836$. Thus even a less-than-optimal **fixed** cubic crosses a known success threshold, while any Gaussian reading of the ramp fails the five-bit task. A Fisher ceiling alone does not imply this last statement for arbitrary quantum decisions.
