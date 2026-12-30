# 44A · Sharp slopes from one positive contrast kernel

[Reader guide](commonrate.md) · [Literature](commonrate-protocol.md) · [Verification](commonrate-check.md)

## The common geometry assumption

On the sphere of two-mode settings let $K(n,t)=2P(n,t)-1$ be continuous, symmetric and of unit diagonal. Require the matrix $[K(n_i,n_j)]$ to be positive semidefinite for **every finite list**. Equivalently $K(n,t)=u(n)\cdot u(t)$ for a common family of unit vectors in a real Hilbert space. Construct it using finite formal combinations of settings with this bilinear form, quotient by its nullspace and complete. Continuity in norm follows from $|u(n)-u(t)|^2=2(1-K(n,t))$. Compactness of the parameter sphere gives a separable closed span. This is stronger than allowing only the local checks in [43Y](threepoints-proof.md). We do not infer this consistency from classical positivity of rates.

With $x=n\cdot t$, set $k(x)=\int K(Rn,Rt)dR$ for uniform rotations and $p(x)=(1+k(x))/2$. An average of positive kernels is positive. [Schoenberg's spherical expansion](commonrate-protocol.md) gives

$$
 k(x)=\sum_{l\ge0} w_l P_l(x),\qquad w_l\ge0,\quad\sum_l w_l=1 .
$$

Here $P_l$ is the Legendre polynomial normalized at one. Equivalently $w_l$ is the squared norm of the degree-$l$ part of $u$ in normalized spherical area. Expand componentwise and average over rotations, using the spherical addition theorem and Parseval. The series converges uniformly since $|P_l|\le1$. Conversely every such mixture is attainable as a kernel by taking orthogonal sums of normalized harmonic feature vectors with amplitudes $\sqrt{w_l}$. No physical availability of all those features is assumed. The optional condition $P(n,-t)=1-P(n,t)$ makes $u(-t)=-u(t)$, leaving only odd degrees. An antipodal matched rate of zero suffices by the same unit-norm argument.

## Exact comparison

Let $b=-1/2$ and $\delta=p(b)-1/4$. By the [trine gap](threepoints-proof.md), $P_l(b)>b$ for every $l\ne1$. Thus $2\delta=\sum_{l\ne1}w_l(P_l(b)-b)\ge0$. If $\delta>0$, the ratio

$$
 \frac{p(x)-(1+x)/2}{\delta}
 =\sum_{l\ne1}\frac{w_l(P_l(b)-b)}{2\delta}
 \frac{P_l(x)-x}{P_l(b)-b}
$$

is a convex average of known slopes. At $x=2/5$ the resulting sharp inequalities are

$$
 0.7-\frac{304}{125}\delta\ \le p(2/5)\le\ 0.7+\frac25\delta
$$

and, for the odd kernel,

$$
 0.7-\frac{91711553536}{55712890625}\delta
 \ \le p(2/5)\le\
 0.7-\frac{4928}{15625}\delta .
$$

The first pair uses degrees 4 and 0 respectively. The second uses 13 and 5. The inequalities hold globally. Each endpoint is attained by the mixture of degree one and its indicated degree $j$ with $w_j=2\delta/(P_j(b)-b)$ so long as this weight does not exceed one. Both extremal constructions are available through $\delta=0.10546875$ in the unrestricted case and through approximately $0.16709787$ in the odd case. A larger $\delta$ need not have both endpoints attainable.

At $\delta=0$ only degree one remains. This also follows if the odd kernel attains 70% at the target because its upper slope is strictly negative. The original, possibly anisotropic, feature map then has only degree one. Continuity gives $u(n)=Mn$ everywhere and unit norm gives $M^TM=I$. Consequently $P(n,t)=(1+n\cdot t)/2$ **before** averaging. An upper bound by itself is not a prediction of saturation. With no reversal premise, even the constant kernel one is allowed.

## Certificate covering every degree

For rational $x$ use $P_0=1$, $P_1=x$ and $(l+1)P_{l+1}=(2l+1)xP_l-lP_{l-1}$. The following finite test uses exact fractions, with results in [the certificate](commonrate-exact.csv) and implementation in [values and envelope](commonrate.py).

~~~text
For each x in {2/5, 1/5, -3/5}
    Evaluate the recurrence at x and -1/2 through degree 100.
    Exclude degree 1. For the reversal test exclude even degrees too.
    Take the least and greatest ratios of the two rational differences.
    Check the four corner ratios for the entire remaining tail.
~~~

For all listed arguments the sine of the polar angle is at least $4/5$. The [Bernstein bound, Lemma 2.1](https://arxiv.org/pdf/1803.00336#page=2), gives $|P_l|^2<2/(\pi(4/5)(l+1/2))<(9/100)^2$ at $l\ge101$. Each tail ratio therefore lies between the corner values $(u-x)/(v+1/2)$ with $u,v=\pm9/100$, since the denominator stays positive. For $2/5$ these span $[-49/41,-31/59]$, strictly between the finite extreme slopes in both problems. This proves the infinite claim, independently of the numerical optimization. The other targets in the certificate illustrate why a low cutoff alone would be unsafe.

## Cost of an imperfect common geometry

Suppose the two mean probabilities are each within $\eta$ of an exact common model in the indicated class, independent of the measurement error allowance. If the actual edge excess is at most $d$, the target error about 0.7 is at most $R(d+\eta)+\eta$, with $R$ the larger absolute slope. This is conditional on existence of a single approximating model. Small negative eigenvalues on an inspected grid alone cannot justify such a uniform premise. An artificial continuous bump near $x=2/5$ can evade all measurements outside its support as in [43Z](seventyrate-proof.md).
