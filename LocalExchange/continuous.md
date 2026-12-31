# 60N · Continuous waves choose the same splitter

[Index](README.md) · [Prior work and test design](continuous-protocol.md) · [Program](continuous.py) · [Data](continuous-data.csv) · [Quadrature](continuous-tests.csv) · [Replay](README.md#replay)

A classical laser field with independent Gaussian quadratures and a continuously variable amount of energy passes the same geometric calibration test. It even picks the same unusual 21.13% splitter. This refutes the inference from that optimum to a quantum of energy.

![Continuous Gaussian fields and discrete thermal occupations give the same normalized quadratic error curve](continuous.png)

## The exact comparison

Prepare $m$ independent circular complex Gaussians with $\mathbb E|Z_i|^2=1$. This scale fixes the intensity unit and can be changed arbitrarily. A passive optical network acts by $Z\mapsto UZ$. For direction $u$ let $I_u=|\langle u,Z\rangle|^2$. Each intensity has the continuous exponential density $e^{-x}$ on positive $x$, with mean one. Allow each local meter its own random response conditional on intensity, with finite second moment and independent local noise. Use the same late settings and score in [60M](bases.md), and define the comparator as a common slope in **intensity** with independent offsets. Its value is calibrated separately from the number experiment.

For two directions with $p=|\langle u,v\rangle|^2$ the normalized Laguerre polynomials obey

$$
\mathbb E[L_j(I_u)L_k(I_v)]=\delta_{jk}p^k.
$$

This is the [known bivariate gamma expansion](continuous-protocol.md). A short verification starts with the two-dimensional Gaussian integral

$$
\mathbb E[e^{-aI_u-bI_v}]=[(1+a)(1+b)-pab]^{-1}.
$$

Diagonalize the positive quadratic form in independent complex Gaussian coordinates. Each eigenvalue $\lambda$ contributes $1/(1+\lambda)$ and the determinant gives the displayed formula. Use $a=t/(1-t), b=s/(1-s)$ and the Laguerre generating function $(1-t)^{-1}e^{-tx/(1-t)}$ near zero. The result is $1/(1-pst)$. Comparing coefficients proves the claim, including orthogonality at $p=1$. Completeness follows from uniqueness of the Laplace transform since a square-integrable function orthogonal to all powers has a vanishing analytic transform near zero under the exponential weight.

**What survives unchanged.** Given the initial field, the best early prediction is the setting average of the conditional meter means. Computing the remaining variance uses two independent settings on that same field. Thus the normalized correlation matrices of [60M](bases.md) are identical degree by degree, with exactly the same noise term and best gap. Any limited information about the initial field can only worsen the prediction. Sharp responses proportional to the corresponding polynomial modes attain the worst ratio. In particular the common quadratic $L_2(x)=1-2x+x^2/2$ gives the curve in the figure.

## What is different

For exact affine meters with gain one and matched mean one, a wave intensity falls strictly between zero and one with probability $1-e^{-1}$. An ideal number meter at mean one never does. A continuous reference measurement must be able to resolve that interval without first converting it to a count. For a prospectively calibrated analogue, score only the narrower interval $(0.2,0.8)$ on a single arm. Ideal rates are $e^{-0.2}-e^{-0.8}\simeq0.3694$ versus zero. Allow total absolute classification bias 0.03 measured on known references. With 200 independent launches and the midpoint threshold the wrong-side risk is below $0.0001$ under either stipulated model by Hoeffding. Count missing results adversely. This comparison requires the specified sharp linear laws. A step response to a continuous field defeats the inference.

Even complete thermal **count** statistics on the unconditioned output can coincide. Sample a Poisson count at each classical intensity with conditional mean $\mu I$. Integration over $I$ gives $\Pr(N=n)=\mu^n/(1+\mu)^{n+1}$, the same geometric law as quantum thermal light. The passive outputs remain independent and identically distributed in both cases. This is the standard coherent mixture calculation. A disagreement requires additional information, such as the physical preparation correlated with an early record.

## Checks and a failed control

[Quadrature tests](continuous-tests.csv) integrate actual complex amplitudes with Gauss–Laguerre radii and uniform phases. Two radial nodes accidentally reproduce the quadratic setting gap here yet miss a degree-three correlation by one. Two and three phase nodes also fail the correlation test. With 12 radial and 17 angular nodes errors fall below $3\,10^{-15}$. Direct identity versus Fourier mixing at three and four ports gives $1/3$ and $3/8$. No random trials were simulated. Holding both input moduli fixed and randomizing only their phases breaks the premise. The balanced output then has fourth amplitude moment 1.5 instead of 2, as recorded in the [scan](continuous-data.csv). The common result is a geometric fact about the matched kernels, with no new quantum prediction.
