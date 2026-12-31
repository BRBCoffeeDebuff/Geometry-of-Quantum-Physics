# Finite angular bands and a strict price for randomizing photon number

[Reader](paidcurve.md) · [Checks](paidcurve-check.md) · [Literature and protocol](paidcurve-protocol.md)

## Occupied sectors

Use [51E's charged model](softprice-proof.md). Assume uniform phase, label-independent count weights, shifts per photon drawn from $-1,0,1$, a classical output before disclosure and complete global phase averaging. Any input state in a fixed total count $k$ is allowed. A scalar outcome amplitude has angular orders in $[-k,k]$ even with multiplicity and purification. Every choice of these coefficients is available for the **probe**. For order $n$ occupy $|n|$ photons in the appropriate signed path and $k-|n|$ in the reference path, then superpose the resulting orthogonal configurations. Read the Fourier phase within that sector. This measurement commutes with total count and requires no external phase label. Its implementation may require joint controls.

Let $e_k$ be the smallest mass in the wrong semicircle over normalized trigonometric polynomials of degree $k$. This is the least eigenvalue of
$$W_{jl}=\int_{\pi/2}^{3\pi/2}e^{i(l-j)\theta}\frac{d\theta}{2\pi},\qquad -k\le j,l\le k.$$
It is positive by polynomial uniqueness and compactness. It is achievable by the preceding preparation and a nearest-endpoint decoder. A general record could choose a disconnected half-set of correct endpoints. Multiplying its amplitude by $e^{ik\theta}$ leaves probability unchanged and gives an analytic polynomial of degree at most $2k$. **Conditional on [Abreu and Speckbacher, preliminary Theorem 2.1](paidcurve-protocol.md)**, its mass in any such set cannot exceed the optimal semicircle mass times its squared norm. Summing proves optimality over all records at every count. The following low-count argument and interpolation of the semicircle values are independent of that external theorem.

## Two photons without the external theorem

For a single record let $s(\theta)=\pm1$ mark correct and incorrect angles. It satisfies $s(\theta+\pi)=-s(\theta)$. The maximum conditional contrast (success minus error) for this partition is the top eigenvalue of the compression of multiplication by $s$ to orders $-2,\ldots,2$. The even and odd diagonal blocks vanish. Rotate the origin to make $\hat s_1\ge0$ and set $u=\pi\hat s_1/2$, $v=\pi\hat s_3/2$. The block from odd to even orders is $2/\pi$ times the matrix with rows $(u,\bar v),(u,u),(v,u)$. Its squared norm without the scale is
$$F=2u^2+|v|^2+|u^2+2uv|.$$

The analytic function $g(z)=2\sum_{n>0}\hat s_n z^n$ has real part the Poisson integral of $s$, strictly between $-1$ and 1. Hence $\tan(\pi g/4)$ maps the disk to itself and is odd. Its expansion is $uz+(v+u^3/3)z^3+\cdots$. Divide by $z$ by Schwarz's lemma, regard the result as a disk map in $z^2$ and apply Schwarz–Pick at zero. This gives $0\le u\le1$ and $|v+u^3/3|\le1-u^2$, with the constant case covered by continuity.

For fixed $u$, convexity in $v$ allows a boundary maximum. Set $r=1-u^2$, $v=-u^3/3+r e^{i\varphi}$ and $q=u^2-2u^4/3$. As a function of $x=\cos\varphi$ the nonconstant terms are
$$-2u^3rx/3+\sqrt{q^2+4u^2r^2+4urqx}.$$
They are nondecreasing because the square root is at most $q+2ur\le3-2u^2=3q/u^2$ for $u>0$, as differentiation shows. The second inequality follows from $(1-u^2)(3-2u)+2u^4/3\ge0$. Thus
$$F\le2u^2+(1+u-u^2-u^3/3)^2\le22/9.$$
The difference from $22/9$ is $(1-u^2)(u^4+6u^3+4u^2-18u+13)/9$. The quartic is positive up to $2/3$ by the constant and linear terms alone, and above that point $6u^3>1$ while $4u^2-18u+13\ge-1$. The semicircle $s=\operatorname{sgn}\cos\theta$ attains $u=1,v=-1/3$. Therefore
$$e_2=\tfrac12-\frac{\sqrt{22}}{3\pi}.$$
The other independent values are $e_0=1/2$ and $e_1=1/2-\sqrt2/\pi$ by 51E.

## Why neighboring counts are enough

We prove $e_{k+1}<e_k/2$ for every $k$. Decompose by even and odd reflection in angle. An even competitor has form $P(x)$ for $x=\cos\theta$, an odd one $\sin\theta\,Q(x)$ of polynomial degree at most $k-1$ in $Q$. Replacing the latter by $(1+x)Q(x)$ decreases the wrong fraction since the squared ratio $(1+x)/(1-x)$ is at most one on the wrong half and at least one on the right half. Thus an even polynomial suffices.

Every root of an optimizing $P$ has nonpositive real part. Reflecting a root with positive real part across the imaginary axis strictly enlarges its factor on the right and shrinks it on the left. Hence $|P(x)|^2$ is nondecreasing for $x\ge0$. Multiply by $1+x$ to get an admissible degree $k+1$ wave. The unnormalized wrong mass cannot increase. On the correct half the squared norm increases by a factor at least the unweighted conditional mean of $(1+\cos\theta)^2$, namely $3/2+4/\pi$, by nonnegative covariance of increasing functions of $x$. For $k\ge1$, $(1-e_k)(3/2+4/\pi)>2$ already at $e_1$. For $k=0$ check directly. This proves strict halving, hence strict convexity of the piecewise linear interpolation at every integer knot.

Averaging over sectors and using convexity proves that the minimum error at budget $B$ is the line joining $e_{\lfloor B\rfloor}$ and $e_{\lceil B\rceil}$, subject to the external theorem for larger counts. A mixture of just those sectors attains it. Through $B=2$ the first two supporting lines are already nonpositive at all larger integers. Nonnegativity of errors there suffices, so this range needs no external concentration theorem. Strict halving also yields a simple preparation-based exponential upper bound, with no implication of zero error at a finite mean.
