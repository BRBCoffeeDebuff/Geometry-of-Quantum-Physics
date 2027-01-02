# 72K · Two preparations with the same gain distribution

[Index](README.md) · [Prior work and test design](matchedgain-protocol.md) · [Program](matchedgain.py) · [Data](matchedgain-data.csv) · [States](matchedgain-states.csv) · [Scan](matchedgain-scan.csv) · [Controls](matchedgain-controls.csv) · [Trials](matchedgain-trials.csv) · [Replay](README.md#replay)

**The best two preparations in the current three-dimensional space almost double the raw difference.** They give 78.27 and 66.39 returns per million in the simulated meter. Any device that responds only to the squared gain v gives them exactly the same rate. Even their full probability densities for v agree, as in the left panel.

A simpler choice gives almost the same answer. Prepare a sum of two waves in one run. In the other, reverse the second wave and add a small middle component a quarter turn out of phase. The last component fills precisely the intensity lost on reversing the wave. A coherent device sensitive to the components can still tell the preparations apart. This is the geometry of amplitudes on a programmed register.

![Two coincident probability densities and the absolute return gap for varied relative amplitudes](matchedgain.png)

## A pair that can be written down immediately

Use the [72J return experiment](undo.md) on the vacuum gain space. Let $x=u_0$, $y=u_1$, $z=u_2$ be the individually normalized constant, linear and quadratic monomials. For log v normal with mean −2 and variance four,
$$
 xz=a y^2,\quad a=\langle x,z\rangle=e^{-8},\qquad
 \langle x,y\rangle=\langle y,z\rangle=b=e^{-2}.
$$
The real return effect T on this span is the vacuum block of $M^2=D^2/4$. It includes the intermediate projection. Write $C=\langle x,Tz\rangle-a\langle y,Ty\rangle$, the earlier signed statistic. For $t>0$ take
$$
 p_t=\frac{x+t z}{\sqrt{1+t^2+2ta}},\qquad
 q_t=\frac{x-t z+2i\sqrt{ta}\,y}{\sqrt{1+t^2+2ta}}.
$$
Pointwise, $|p_t|^2=|q_t|^2$ because $4t xz=4ta y^2$. Both integrate to one. Ordinary quadratic measurement gives
$$
 \Pr(\mathrm{return}|p_t)-\Pr(\mathrm{return}|q_t)=\frac{4t C}{1+t^2+2ta}.
$$
The absolute gap in this family peaks at $t=1$. It is 11.881427 per million in the finite example. One may also use a classical mixture of the two normalized real components of $q_t$ with probabilities given by their squared lengths. For a real T they give the same return rate. No path readout is needed. Coherent preparation of **sums and differences** of the gain inputs remains necessary.

## Exact optimum over all pairs in this span

Let the preparations be arbitrary density matrices in this span. Require their intensities as functions of v to be identical. Every mixed intensity is the corresponding weighted sum of squared moduli. Since T is real, taking the real part of each density matrix in an orthonormal real polynomial basis preserves the intensities, positivity, normalization and rates.

Define the real symmetric traceless operator
$$
 A=\tfrac12(|x\rangle\langle z|+|z\rangle\langle x|)-a|y\rangle\langle y|.
$$
Every difference of the real density matrices under consideration is a multiple of A. Indeed the real symmetric matrices in dimension three have dimension six, and evaluating a quadratic form on the vector of polynomial basis functions has image all real polynomials through degree four, of dimension five. Equality almost everywhere suffices for a measure of infinite support. A is nonzero and in the kernel. This is the one-dimensional freedom of the [binary quartic Gram problem](matchedgain-protocol.md).

Let $c=(1+a)/2$ and $d=(1-a)/2$. The normalized difference direction $x-z$ is an eigenvector of A with eigenvalue $-d$. On the even span of $x+z$ and y, A is c times the projection onto the normalized sum minus a times the projection onto y. Their squared overlap is $b^2/c$. The positive eigenvalue is
$$
 \lambda=\frac{c-a+\sqrt{(c+a)^2-4ab^2}}{2}.
$$
The remaining eigenvalue is negative. If the state difference is $sA$, its expectation on the positive eigenvector is $s\lambda$, of magnitude at most one. Split A into its positive and negative parts. Each has trace $\lambda$, so dividing each by $\lambda$ attains the bound. Hence the exact largest possible binary rate difference in this class is
$$
 |C|/\lambda .
$$
These maximizing states do not depend on T. A pure version exists for any real T. Keep the positive unit eigenvector. For the other state combine the two negative orthonormal eigenvectors with coefficients equal to the square roots of their normalized absolute eigenvalues and relative phase $i$. Taking its real density matrix recovers the desired mixture. The two preparations are orthogonal.

Here $\lambda=.500155455$ and the maximum is 11.881719 per million. The explicit pair at $t=1$ is within .003 percent. Two **real pure** polynomials with the same intensity would coincide up to sign, since their squared difference identity factors in an integral domain. Mixing or a relative phase matters.

## Attempts to break the interpretation

* The equality of intensities holds for each v. Any enlarged-space detector acting separately at each gain, even with arbitrary gain-dependent probabilities, gives zero difference. Direct calculation on a separate five-point gain model gives zero to roundoff. A contrast requires the projection or some other operation that does not act separately at each v.
* If T can be complex, choose two real orthonormal polynomial vectors $e_0,e_1$ and the conjugate pair $(e_0\pm i e_1)/\sqrt2$. A projection onto one of the pair gives difference one despite equal intensities. Our real bound has an essential premise.
* Erasing the off-diagonal entries in the specific Cholesky register changes the computed difference to −.418 per million. Dephasing that register and reading only v are different operations. The dephased states need not retain their common intensity.
* The earlier [72J](undo.md) statistic is a signed return minus a scaled reference. Here there are two unweighted binary arms. The factor 1.99938 compares **raw means**. It does not prove an optimum in precision per unit time, or a tenfold gain in efficiency when comparing two conservative sample size designs.

## Reproduction and possible count test

The code checks the unrestricted packet coefficients by direct integration of the noisy tail against the Gaussian Hermite functions, and computes the finite matrix by Gauss–Hermite integration and orthogonal projection of tilted scale columns. Degree 21, seven packet pairs and 512 nodes give $C=5.94270644$ per million in agreement with the independent [reversal calculation](undo-data.csv). Truncation and quadrature are varied separately. It compares polynomial coefficients directly, diagonalizes A numerically, checks its closed formula, and compares the pure and mixed preparations. [Register coordinates](matchedgain-states.csv) use the upper Cholesky factor of the normalized monomial Gram matrix, with columns ordered by increasing powers. The device still assumes the reversible binary instrument of 72J. Classical coherent light predicts the corresponding intensity fractions. Quantized readout or a separate counting law is required for binary trials.

For independent arms of N records, count all unsuccessful returns including losses as zero. At $N=200,000,000$ reject equal rates when the first exceeds the second by more than 5.8 per million **and** the sum of rates is at most .00024. A failed cap is inconclusive. Allow at most one per million in combined difference bias. The programmed alternative requires the actual sum to be at most .00020. Verify state weights, phase, overlap, false returns, inverse and losses independently. The risks below assume calibration and independent shots.

For a sum of independent signed Bernoulli records the centered summands have absolute bound one. If the rate sum is s, total variance is at most Ns. The one-sided Bernstein bound at deviation t of the mean difference or sum is $\exp[-Nt^2/(2(s+t/3))]$. Under the null up to $s=.00030$, use $t=.0000048$ for a false alarm bound $e^{-7.639}$. Above that rate sum, the chance of passing the cap is below $e^{-1125}$ by the same bound with $t=s-.00024$ and monotonicity of the exponent. For the finite alternative the miss bound is at most $e^{-12.803}+e^{-750}$. These are for one predeclared pair. The t scan is explanatory.

Seed 72011 gave 140 and 120 simulated returns in the smaller two-million runs. At the decision size the counts were 15,908 and 13,419, a difference of 12.445 per million with standard error .850 per million. This is a simulated design, conditional on extremely precise preparation and a controlled projection. The larger question is whether arbitrarily high gain polynomials could make this easier, or the chosen meter itself limits every such comparison.
