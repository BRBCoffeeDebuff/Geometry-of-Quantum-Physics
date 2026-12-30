# A joint pure scan from a missing event

[Picture](jointscan.md) · [Closest results](jointscan-protocol.md) · [Numerics and finite test](jointscan-check.md)

## Claim and apparatus

Use $d$ complex coordinates for a finite number of physical modes. Write $d\lambda_d(z)=d^{2d}z/\pi^d$. Let $Q(z)$ be a smooth ($C^\infty$) quiet probability, with values in $[0,1]$ and integral one. Take two **independent** copies and blanks with scan $\exp(-\|z\|^2)$. At the settings below assume product composition, inverse unitary transformation of the reference settings through passive mixers and integration with $d\lambda$ for an ignored output. These are strong physical premises, specified in dimensionless wave coordinates. Below we give a second route from continuity and array tests.

Form modewise sums and differences divided by $\sqrt2$. Tap a power fraction $r$ of every difference mode. Mix the tapped parts with blanks by a fixed isometry $V$ with $L$ rows $v_j^\dagger$, $V^\dagger V=I_d$. A unitary completion implements this network. Require the $v_jv_j^\dagger$ to span the real Hermitian matrices. All main difference and tap tests have zero reference. Assume that the probability $E(r)$ of quiet throughout the main difference outputs and **any** tap response, ignoring the sum outputs, is $o(r)$ as $r\downarrow0$. It suffices to take a sequence of positive settings tending to zero.

Allow a quiet test at $\sqrt2 z$ on the sum outputs. Assume nonnegative joint probabilities, and that ignoring the sum outcomes reproduces $E(r)$ independently of this local setting. Then
$$
 Q(z)=e^{-\|z\|^2}|f(z)|^2,\qquad
 f(z)=\sum_{\mathbf n\ge0} c_{\mathbf n}\frac{z^{\mathbf n}}{\sqrt{\mathbf n!}},
 \qquad \sum_{\mathbf n}|c_{\mathbf n}|^2=1
$$
for an entire function, unique up to one phase. We recover this representation of the scan. Extra inaccessible variables, or measurements outside these rules, are not classified.

## From one null to the matrix of derivatives

Consider the subevent with the sum quiet and **only** tap $j$ responding. Its probability $D_j$ lies between zero and $E(r)$. Ignore output $j$ and subtract the all-quiet event. A reference $u$ in that row propagates back into the difference input as $\sqrt r\,v_j u$ and into blank modes with total squared norm $(1-r\|v_j\|^2)|u|^2$. Hence
$$
 D_j=\int e^{-(1-r\|v_j\|^2)|u|^2}
 Q(z+\sqrt{r/2}\,v_j u)Q(z-\sqrt{r/2}\,v_j u)\,d\lambda_1(u)-Q(z)^2 .
$$
Put $F=e^{\|z\|^2}Q$. The two Gaussian factors cancel the correction in the exponent. Angular averaging kills the $u^2$ and $\bar u^2$ terms, and the Gaussian second moment is one. With $\partial_v=\sum_k v_k\partial_{z_k}$ we get
$$
 \lim_{r\downarrow0}D_j/r=
 e^{-2\|z\|^2}\left(F \bar\partial_{v_j}\partial_{v_j}F-
 |\partial_{v_j}F|^2\right)=0.
$$
The expansion is local. Restrict to $|u|\le r^{-1/8}$ where the Taylor remainder after division by $r$ integrates to zero in the limit. Outside, the original integrand is bounded by $e^{-|u|^2/2}$ for small $r$. This justifies the derivative even at zeros.

Where $F>0$ set $H_{ik}=\partial_{\bar z_i}\partial_{z_k}\log F$. The last equation is $Q^2 v_j^\dagger H v_j=0$. Spanning gives $H=0$. Taking only the sum of the equations gives the trace and loses information.

## Crossing zeros without assuming analyticity

Choose $a$ with $F(a)>0$. Locally $\log F$ is pluriharmonic. In detail, $\partial\log F$ is a closed holomorphic one-form by the vanishing matrix. Integrating in a ball and fixing the real constant gives a local holomorphic $f$ with $F=|f|^2$ and $f(a)>0$. Write its Taylor series as $\sum_n P_n(z-a)$ in homogeneous polynomials.

For every complex unit vector $v$, $F(a+t v)$ is smooth on the plane and its logarithm is harmonic wherever defined. The [planar theorem used in 46C](oneabsent-protocol.md) gives an entire modulus factor $g_v(t)$, chosen positive at zero. It agrees with the local factor on the line since a holomorphic ratio of constant modulus is constant there. For every $R>0$ the circle bound is $|g_v(t)|\le e^{(\|a\|+R)^2/2}$ on $|t|=R$. By Cauchy,
$$
 |P_n(v)|\le e^{(\|a\|+R)^2/2} R^{-n}
$$
uniformly in direction. The series therefore converges locally uniformly on all of $\mathbb C^d$. It agrees with $g_v$ on every line through $a$. This handles all zeros without deleting them or choosing independent phases between components. The same local ratio and analytic continuation give uniqueness. Angular integration on each torus followed by radial integration gives the stated norm by nonnegative summation. In the convention $Q(z)=|\langle\psi|z\rangle|^2$, the ket coefficients are $\bar c_{\mathbf n}$.

Conversely in conventional optics two identical pure states are exchange symmetric. Swap is parity of the **total** difference count. With probabilities $p_n$ there, $E(r)=\sum_{n\ge1}p_n r^n\le r^2$ for ideal threshold tests. This direction assumes the count law.

## Alternative regularity premise

Start with continuity instead. Apply [46D](oddtaps-proof.md) to groups of $d$ difference modes, each group receiving $R/m$ of each mode, $R=1/16$. A group responds if any constituent does. For odd $m=2^j-1$ impose the same nonnegative all-group events. With $\phi(k)=\int e^{ik\cdot z}Q(z)d\lambda_d$ and $\nu$ the image of $|\phi(k)|^2 d^{2d}k/(2\pi)^d$ under $x=\|k\|^2/2$, the product Gaussian transform yields
$$
 A(u)=\int (1-u)^{-d}e^{-xu/(1-u)}d\nu,\qquad A(0)=2^d\int Q^2d\lambda_d .
$$
The derivative in 46D has $L_m^{d-1}$ in place of $L_m$ by the [same generating function](https://dlmf.nist.gov/18.12.E13). The recurrence matrix has diagonal $2j+d$ and off-diagonal $\sqrt{(j+1)(j+d)}$, $0\le j<m$ with the last link omitted. Bounding each link by the arithmetic mean gives all roots at most $4m+2d\le5m$ once $m\ge2d$. In the three bounds of 46D use the cutoff $5m$, the Cauchy prefactor $(1/2-R)^{-d}$, and
$$
 B_0=2Re^{5/3}<.663,\qquad B=(1-5/64)(1-R)(1-e^{-64R/(1-R)})>.85 .
$$
Thus $\nu([64m,\infty))\le A(0)(1/2-R)^{-d}(B_0/B)^m$. Fourier inversion again gives an entire extension in the complexified real coordinates. This route adds unbounded arrays, with no number-law assumption.

Here a short alternative to the planar theorem is available. Complexify $F$ to $K(\xi,z)$, where $\xi=\bar z$ on the physical slice. In a neighborhood of $(\bar a,a)$ the mixed equations give $\partial_{\xi_i}\partial_{z_k}\log K=0$ by uniqueness of Taylor coefficients in the real coordinates. Integrate there and continue the entire identity
$$
 K(\xi,z) K(\bar a,a)=K(\xi,a)K(\bar a,z).
$$
Reality on the slice yields Hermitian symmetry, so $f(z)=K(\bar a,z)/\sqrt{K(\bar a,a)}$ suffices.

## How many orientations?

Recovering an arbitrary Hermitian $H$ linearly requires $d^2$ real numbers. They fit one multiport. Take the orbit of a unit vector under cyclic shifts and phase ramps, with each column $v$ scaled by $1/\sqrt d$. Averaging over phases removes off-diagonal terms and summing over shifts gives $I$. Conjugation by these shifts and ramps acts on the $d^2$ Weyl matrices by distinct characters. Fourier inversion of the orbit of the seed projector extracts each such matrix times its coefficient. Choose a seed with all coefficients nonzero. Each forbidden overlap is a proper real algebraic zero set by polarization, and a finite union cannot cover the sphere. This is the [known Weyl construction](jointscan-protocol.md). For $d=2$ use $(1,0)$ and $(1/\sqrt3,\sqrt{2/3}\,e^{2\pi i j/3})$, $j=0,1,2$, each scaled by $1/\sqrt2$.

If the projectors fail to span, take a nonzero Hermitian $M$ orthogonal to them, scaled so $\|M\|<1$. Its trace is zero by completeness of the network. The normalized Gaussian
$$
 Q_M(z)=\det(I-M)e^{-z^\dagger (I-M)z}
$$
lies in $[0,1]$ by the arithmetic and geometric mean inequality. Its $H=M$. Every selected $D_j$ vanishes exactly at every $r<1$ since $v_j^\dagger M v_j=0$. This proves a limitation of the **individual equations**. Other joint constraints may supply additional information. No lower bound on arbitrary apparatus follows.

For separate paths there is a stronger example. Set $d=2$, $M_{12}=M_{21}=b$ real, zero diagonal, $0<b<1$. Conjugating the second coordinate converts $Q_M$ into
$$
 Q_+(z)=(1-b^2)\exp(-\|z\|^2+2b\Re(z_1z_2)).
$$
This comes from $\sqrt{1-b^2}\sum b^n|n,n\rangle$. The reflection preserves number probabilities. With apparatus local to each physical mode including the two copies, the reflected table gives legitimate probabilities by transposing all effects of the second laboratory. Products of positive local effects stay positive under this operation. In particular for the separate difference arms the generating function is $(1-b^2)/(1-b^2xy)$, because identical pair amplitudes factor into the same pair in the sum and difference outputs. The missing slope survives. But sampling $v=(1,-1)/\sqrt2$ gives $D=Q_M(z)^2[(1+rb)^{-1}-1]<0$. A merely real mixing network in general misses imaginary off-diagonal entries. Global reversal of all phases **and** conventions is still possible.
