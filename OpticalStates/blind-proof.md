# 41V · Two continuous traces miss exactly one real coordinate

[Explanation](blind.md) · [Literature and protocol](blind-protocol.md) · [Checks](blind-check.md)

## Space and receiver

Use $x=2\tau k>0$ and $s=(t-t_0)/(2\tau)$ as in [41U](twogates-proof.md). The scale and origin are known. Write $\psi_j(x)=\sqrt{x} e^{-x/2}x^j$, $0\le j\le2$. For a mixed wave use the kernel $\psi(x)^T C\psi(y)$ with $C=C^\dagger\ge0$ and $\mathrm{tr}(GC)=1$, $G_{ij}=(i+j+1)!$. In a real orthonormal Laguerre basis with expansion columns $B$ this means $C=B\rho B^T$, $B^T G B=I$. Purity and trace distance below refer to $\rho$ in orthonormal coordinates. A normalized state has eight independent real parameters.

The two densities are $\psi^T C\psi$ and $v^T C\bar v$ with $v_j=\Gamma(\nu+j)(1/2+is)^{-\nu-j}/\sqrt{2\pi}$ and $\nu=3/2$. These are single-copy measurements on separate, identically prepared ensembles. Their integrals are both one.

## Five plus one real readings

The spectrum divided by $xe^{-x}$ has the five coefficients $\sum_{i+j=r}C_{ij}$. Five disjoint consecutive bins of positive width spanning the half-line determine them. A nonzero difference polynomial integrating to zero against the positive weight on each bin would have at least five distinct roots and degree at most four. Hence the only undetermined real direction is

$$
 M=\begin{pmatrix}0&0&1\\0&-2&0\\1&0&0\end{pmatrix}.
$$

This is the polynomial $(x-y)^2$ in the kernel. Its time signal, putting $d=1/4+s^2$, is

$$
 v^T M\bar v=\frac{3}{8}\frac{1/4-4s^2}{d^{7/2}}
 =\frac{3}{8}\frac{d}{ds}\frac{s}{(1/4+s^2)^{5/2}} .
$$

It integrates to zero on the line. In $[-a,a]$ the coefficient is $3a/[4(1/4+a^2)^{5/2}]$. It is positive for all finite $a>0$, maximal at $a=1/4$. This maximizes the absolute response to this direction alone. A statistical optimum would also depend on counting noise. The imaginary directions are odd in time and vanish in this window. Thus these bins recover $\mathrm{Re}\,\rho$ linearly.

For a pure state $u=r+ij$, with $r,j$ real vectors, $\mathrm{Re}(uu^\dagger)=rr^T+jj^T$. Any other two-column factor differs by an orthogonal transformation in the two columns, by the singular value decomposition including completion on a zero singular space. Rotation gives a common phase and reflection adds conjugation, the [known conjugate retrieval reduction](blind-protocol.md). Both keep the [41Q cost](oneangle-proof.md). This avoids factoring roots. No definition of a mixed-state cost is needed here.

## Two more readings and a missing direction

Let $K_{ij}=e_i e_j^T-e_j e_i^T$. For the three matrices $iK_{01},iK_{02},iK_{12}$ the time signals, after division by $-2|v_0|^2$, are respectively

$$
 \frac{\nu s}{d},\qquad\frac{\nu(\nu+1)s}{d^2},\qquad
 \frac{\nu^2(\nu+1)s}{d^2}.
$$

Consequently $i(\nu K_{02}-K_{12})$ is invisible. The two independent odd shapes are separated by the differences of mirror bins inside and outside the central window. On the positive half-line the ratio of the shapes is proportional to $1/d$, strictly decreasing. Its weighted averages over $(0,a)$ and $(a,\infty)$ differ. The four time bins therefore exhaust all additional information of the full trace. Counting normalization, the combined rank is eight on the nine-dimensional real space of Hermitian matrices. The two normalizations supply only one constraint.

## Maximal ambiguity with an explicit matched receiver

Include the common factor $\sqrt{x}e^{-x/2}$ in each of the following shapes,

$$
 U=\frac{x^2-(20/3)(x-3/2)}{\sqrt{20}},\qquad
 V=\frac{x-3/2}{3/2}.
$$

Indeed $x^2$ and $x-3/2$ have squared norms 120 and $9/4$ and inner product 15, so $U,V$ are orthonormal. Put $f_\pm=(U\pm iV)/\sqrt2$. The difference of the two pure projectors is proportional in monomial coordinates to $i(\nu K_{02}-K_{12})$. They agree in both histograms and are orthogonal. The trace distance $\frac12\|\rho_+-\rho_-\|_1=1$ attains the maximal possible value by the triangle inequality. Their equal mixture has purity $1/2$, yet exactly the same readings.

Project onto $(U+e^{i\delta}V)/\sqrt2$. Its two probabilities are $(1\pm\sin\delta)/2$. A single $\delta=\pi/2$ probability separates the entire one-dimensional kernel because it separates the two projectors. This completes linear tomography. Every real analyzer fails. With normalization known, the five spectrum bins contribute four independent fractions, the four clock bins contribute three more and the added projection contributes one. These eight suffice and a smaller linear rank cannot distinguish all mixtures since the maximally mixed state admits small perturbations in every traceless direction.

The construction uses a fixed width, calibrated origin, known modal support, and identical preparation between settings. Additional modes, unknown response and coherent access across several copies change the problem.
