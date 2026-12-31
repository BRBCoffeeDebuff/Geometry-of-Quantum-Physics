# 35R · A finite comparison forcing whole energy and its allocation

[Read first](retap.md) · [Originality screen and fixed tests](retap-protocol.md) · [Verification and error propagation](retap-check.md)

## Which premise connects the two experiments?

One frequency $\omega>0$, energies measured in units $a\omega$ for the action calibration of [35Q](quiet-proof.md). An ideal filter keeping power fraction $s=e^{-2\omega u}$ has probability $s^y=e^{-2u(a\omega y)/a}$ of zero rejected energy given incident energy $y$. Use a common action and the same rule in the devices being compared. Alternatively take this local rule as measured at the specified settings. A single tap permits every real $y\ge0$ in this formula.

Let the first split be lossless. Define $X$ by adding **all** final energy readings and $Y$ by adding the two descended from the tested arm. Require a common distribution of $X$ across experiments and a common joint distribution of $(X,Y)$ as the downstream tap varies. Require $0\le Y\le X$ and condition on $X=x$. In a direct comparison divert fraction $p(1-s)$ to a monitor. In the cascade the first fraction is $p$, then the tap diverts $1-s$ of that branch to the monitor. Use two assumptions.

1. Given $X,Y$, the conditional quiet probability of the last rejection is $s^Y$, independent of the original total once $Y$ is supplied. This tests energy sufficiency across histories. It does not follow from how the filter acts on a fresh source.
2. Given $X=x$, both routes have the same probability of silence at the designated monitor. They deliver the same fraction in wave power. Equality for this particular record is an additional comparison. The direct device has the calibrated response.

Conditioning in the cascade now gives

$$
 \mathbb E[s^Y\mid X=x]=(1-p+ps)^x. \tag{1}
$$

This identity concerns measured distributions. No values are assigned to simultaneous incompatible routes. One may equally start with a source of fixed total. For random $X$ take versions valid almost everywhere, with a common set of full measure for a finite or countable list of settings. Conditioning on precise energy is substantial when only a coarse instrument is available.

## One total, one drawing

For $x=1$, a separately known mean $\mathbb E Y=p$ and any $0<s<1$, strict convexity gives $s^Y\le1-Y+sY$ with equality only for $Y\in\{0,1\}$. Matching (1) forces probabilities $1-p,p$. In fact, for $0<x<1$ and mean $px$, the chord bound gives $\mathbb E s^Y\le1-p+ps^x<(1-p+ps)^x$ by strict concavity of the power. A single interior setting excludes such a total with the mean premise.

There is a still shorter route when both complementary blank responses were calibrated on the first split. At $x=1$ the probabilities $p$ and $1-p$ of the two exclusive events already exhaust the possibilities. At $0<x<1$ they add to more than one. The extra tap is valuable when neither a mean nor both endpoint probabilities are granted, and for larger totals.

## Statement without the mean premise

Choose the weaker first arm so $0<p\le1/2$ and set $q=1/4$. Suppose $0\le X\le N$ almost surely for an integer $N\ge1$. Require (1) only at $s=q^j$, $1\le j\le 2N$. Then

$$
 X\in\{0,\ldots,N\}\quad\text{almost surely},\qquad
 \Pr(Y=i\mid X=n)=\binom ni p^i(1-p)^{n-i}\quad(0\le i\le n).
$$

The converse follows by the binomial theorem. More locally, $2\lceil x\rceil$ settings suffice at any fixed positive $x$. With no upper bound use all positive integer $j$. Zero total needs no test. At $p=0$ or $1$ a deterministic extreme split works for every $x$, so some genuine mixing is necessary. Exchanging arms requires implementing the comparisons on that arm.

For an entire interval of $s$, integer divisibility is an old obstruction. In fact $H(z)=\mathbb E[e^{zY}\mid x]$ is entire by bounded support. Equation (1) implies $(1-p+pe^z)H'=xpe^zH$ identically by analytic continuation. At a simple complex zero of $1-p+pe^z$, the leading power of $H$ must therefore have integer order $x$. This also covers balance. See [the known Bernoulli result](retap-protocol.md#prior-result-and-boundary). The following argument uses only finitely many real probabilities.

### An integer total

Write $Z=q^Y$, so $q^x\le Z\le1$, and $m_j=(1-p+pq^j)^x$. We have $\mathbb E Z^j=m_j$, including $m_0=1$. At $x=n\ge1$ take

$$
 P_x(z)=(1-z)(z-q^x)\prod_{r=1}^{n-1}(z-q^r)^2 .
$$

It is nonnegative on the permitted interval. Its expectation is fixed by moments through $2n$. The binomial distribution has these moments and gives expectation zero. Hence every possible law is supported on the same $n+1$ roots. The moments from zero to $n$ determine their masses by an invertible Vandermonde matrix.

### A noninteger total

Write $k=\lfloor x\rfloor$, so $k<x<k+1$. Use the same polynomial with the product through $k$, of degree $2k+2$. Apply the prescribed moments by linearity. With $P_x(z)=\sum c_jz^j$ and $b=p/(1-p)\le1$,

$$
 \sum_j c_jm_j=(1-p)^x\sum_{\ell=0}^{\infty}
 \binom x\ell b^\ell P_x(q^\ell). \tag{2}
$$

The generalized binomial expansion is absolutely convergent even at $b=1,j=0$, since the absolute coefficients are $O_x(\ell^{-1-x})$ by the gamma ratio or the coefficient recurrence. The first $k+1$ terms vanish. For $\ell\ge k+1$, $q^\ell<q^x$, so the polynomial is strictly negative. The nonzero terms start negative and alternate. To see strict decrease in magnitude put $h=\ell-k\ge1$ and $z=\ell-x$ in $(0,h)$. The ratio of successive magnitudes, after telescoping the double roots, is

$$
 b\,\frac{z}{\ell+1}
 \frac{1-q^{z+1}}{1-q^z}
 \frac{(1-q^{\ell+1})(1-q^\ell)}{(1-q^h)^2}.
$$

The function $z(1-q^{z+1})/(1-q^z)$ is increasing. Indeed $A(z)=(1-q^z)/z=\int_0^{-\log q}e^{-zt}dt$ is log convex by Hölder, so $(z+1)A(z+1)/A(z)$ increases. Replacing $z$ by $h$ bounds the ratio by

$$
 \frac{h}{h+k+1}
 \frac{(1-q^{h+1})(1-q^{h+k})(1-q^{h+k+1})}{(1-q^h)^3}.
$$

For $h=1,k=0$ this is $(1+q)^2/2=25/32$. For $h=1,k\ge1$ it is at most $1/[3(1-q)^3]=64/81$. For $h\ge2$ use $(1-q^h)^3\ge1-3q^h>h/(h+1)$ since $3(h+1)4^{-h}<1$. The sum in (2) is therefore strictly negative. This contradicts positivity of $P_x(Z)$, completing the finite proof.

### Can we use fewer measurements?

Within this sequence and with just the support and moment assumptions, $2n$ is sharp for a known positive integer total $n$. At the $2n+1$ points $z_i=q^{i/2}$ for $i=0,\ldots,2n$, put $d_i=-1/\prod_{j\ne i}(z_i-z_j)$. Then $\sum d_i z_i^r=0$ through $r=2n-1$ by the leading coefficient of Lagrange interpolation. Coefficients are negative precisely at the integers in energy. Add a sufficiently small positive multiple to the binomial law. It stays a probability and develops half-integer readings without changing any of those moments. The [examples](retap-min.csv) use half the maximal multiple. This claim concerns the initial segment of the stated sequence. Other kinds of measurements can cost less.

If the first split's two endpoint masses are also fixed, remove them from the moment equations. For $n\ge2$ the square of the product over $1,\ldots,n-1$ suffices on the remainder, requiring only $2n-2$ settings. Use the same alternating interpolation perturbation on $i=1,\ldots,2n-1$ with positive sign on the first node to prove sharpness there. For $n=1$ no extra settings are needed. These reductions for known integer totals are distinct from excluding unknown fractional totals.

## The scope of the inference

A classical device with $n$ tokens assigned by independent coins satisfies (1). For one occupied input mode and vacuum in the other, a passive quantum splitter maps its creation operator to $\sqrt p\,a^\dagger+e^{i\phi}\sqrt{1-p}\,b^\dagger$. Expansion of its normalized $n$th power gives exactly the same probabilities. The relative phase drops out. This is shorter when the input state, quantum counting and calibrated gain are supplied. Our result derives the same **conditional distribution of energy** for the given measurements. It fixes neither how often the source supplies each total nor what sets $a$, why one result occurs, or which phase a joint interference experiment will see. Two occupied inputs invalidate the single-input calibration in general.
