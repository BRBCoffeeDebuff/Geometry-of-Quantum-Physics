# 44O · A finite lower bound from common rounding

[Reader version](fewaxes.md) · [Prior work and design](fewaxes-protocol.md) · [Checks](fewaxes-check.md)

## Statement and units

Let $X,Y$ be independent uniform directions on the two-sphere, and $Q$ any measurable map into a finite set of unit vectors. The source only receives $A=QX$. The receiver knows the classical record $M$ and $B=QY$. Include all shared randomness in the record, independent of the inputs before encoding. Use the causal assumptions and measurable spaces of [44L](bias-proof.md). Suppose the yes probability is within $\epsilon$ in absolute value of $(1+A\cdot B)/2$ on every pair of occupied cells.

Write $\alpha=E[X\cdot QX]$ and for $0<r<1$ set
$$
 t=\operatorname{artanh}r,\quad h=\sqrt{1-r^2},\qquad
 S=\tfrac12[t+(t-r)/r^2],\qquad Z=\tfrac12[1/h+ht/r].
$$
Then for the **induced prior on the finite inputs**,
$$
 \boxed{ I(A;M)_{\rm bits}\ \ge\ (\alpha^2 S-\ln Z-2t\epsilon)/\ln 2 . }
$$
In particular this also lower bounds the maximum information over input priors. No uniform prior over the labels is implicit. A shared random variable independent of $A$ and a single bit cannot jointly have more than one bit of mutual information with $A$.

## Proof

The bookkeeping directions cost nothing to the simulated device. Since $X\to A\to M$ and $A$ is a function of $X$, we have $I(X;M)=I(A;M)$. Apply the score inequality (1) of [44L](bias-proof.md) to the piecewise constant response on $X,Y$ using [44N](contrastcost-proof.md)'s sphere kernel
$$
 K(u)=2[ru/(1-r^2u^2)+\operatorname{artanh}(ru)].
$$
For uniform $u\in[-1,1]$, integration gives $E|K(u)|=2t$ and $E[u K(u)]/2=S$. The hemisphere potential is $\operatorname{arsinh}(rz/h)$, where $z$ is the polar coordinate. The mean of its exponential is $Z$ by integrating $\sqrt{1+r^2z^2/h^2}$ on $[0,1]$. Thus even arbitrary errors of the stipulated size subtract at most $2t\epsilon$ from the score.

Let $T$ integrate the kernel $K(x\cdot y)$ against uniform probability in $y$, coordinate by coordinate. This is self-adjoint and positive semidefinite. Each power $(x\cdot y)^k$ gives a sum of squares of moments against degree-$k$ monomials, and the series for $K$ converges uniformly with nonnegative coefficients. Write $L(x)=x$. By symmetry $TL=2S L$ and $\|L\|_2=1$. Decompose $Q=\alpha L+W$ with $\langle W,L\rangle=0$. Oddness removes the constant in the ideal response, so the ideal rounded score is
$$
 \tfrac12\langle Q,TQ\rangle=\alpha^2 S+\tfrac12\langle W,TW\rangle\ge\alpha^2 S.
$$
This proves the claim. Reversing all the analyzer vectors alone changes the sign of the entire score. Two different rounding maps lead to a mixed remainder with no general positivity guarantee.

## Explicit angular grid

Take $n\ge 4$, $d=\pi/(2n)$. Row $i=0,\ldots,n-1$ and column $j=0,\ldots,2n-1$ have midpoint angles $((2i+1)d,(2j+1)d)$ and half-width $d$ in each coordinate. Use weight
$$
 [\cos(2id)-\cos(2(i+1)d)]/(4n)
$$
per cell. There are $2n^2$ directions. A receiver with exact label reversal symmetry can use $n^2$ unoriented axes. No such symmetry is required by the bound.

A straight line in the coordinate chart gives spherical distance at most $\sqrt2 d$ because $\sin^2\theta\le1$ in the line element. This gives $\alpha^2\ge\cos^2(\sqrt2 d)$. Equivalently, the convex hull contains the centered ball of radius $\cos(\sqrt2 d)$ by its support function. Independently randomizing the two grid labels to realize those shrunken directions in expectation would reproduce visibility $\cos^2(\sqrt2 d)$ exactly. Those mixtures could induce a different prior.

A sharper deterministic estimate follows from
$$
 x\cdot Qx=\cos(\theta-\theta_i)-\sin\theta\sin\theta_i[1-\cos(\phi-\phi_j)].
$$
In each row the polar deviation $u$ has density proportional to $\sin(\theta_i+u)$ on $[-d,d]$. Its mean cosine is $(d/\sin d+\cos d)/2\ge1-d^2/4$. The longitude is independently uniform in its interval, so the subtracted mean is at most $1-\sin d/d\le d^2/6$. Consequently $\alpha\ge1-5d^2/12>0$ and
$$
 \alpha^2\ge1-\frac{5\pi^2}{24n^2}.
$$
This estimate needs no quadrature. With $n=32$, $r=.999$ and zero error, even using $\pi^2<10$ yields $\alpha^2 S>3.2965$ and $\ln Z<2.4222$. Their difference is greater than $1.261\ln 2$. With $n=8$, $r=.98$ the respective bounds are $1.774$ and $1.0103$, already sufficient to exclude one bit. The function check() in [the code](fewaxes.py) verifies these strict inequalities with rational arithmetic. It bounds exponentials for arguments below eight by summing through degree 60 and bounding the remaining sum by twice term 61.

For each fixed $r$, let $n$ grow first. Then take $r$ to one. Since $S=t-1/2+o(1)$ and $\ln Z=t-\ln4+o(1)$ we recover the continuum bound. The continuum construction of 44L, restricted to any finite input set, provides an upper bound of the same limiting value. Indeed its mean divergence from the uniform reference equals the continuum cost, and subtracting the actual marginal divergence gives mutual information. This argument makes no assertion of equality on any particular finite mesh.
