# 44H · A common blank event fixes the phase spacing

[Explanation](sameblank.md) · [Screen](sameblank-protocol.md) · [Tests](sameblank-check.md)

## Statement

Use trials at fixed total $s>0$. For a calibrated wave fraction $p\in[0,1]$ write the measured amounts as $X$ and $s-X$ with $0\le X\le s$. Let $h$ be a real strictly increasing function of action into dimensionless phase response. Subtract $h(0)$ so that $h(0)=0$. It is common to all settings and preparations under comparison. It need not be linear or continuous.

For each total require a function $G=G_s$ with

$$
 P_p(X=0)=G(p),\qquad P_p(X=s)=G(1-p), \tag{1}
$$

$$
 \left| E_p e^{i\phi h(X)}\right|^2
 =G(4p(1-p)\sin^2(\phi/2)),\qquad 0\le\phi\le2\pi. \tag{2}
$$

Equation (1) uses the same blank response for either port at a specified fraction. Equation (2) links a characteristic function to the probability of an empty displaced port after [phase and reversal](equalreturn-proof.md). Treating the direct and reversed port the same at a given wave fraction is a physical premise. Exact blank means zero action. Detector silence without calibration does not imply it.

**First conclusion.** The label $h(s)=n$ is a positive integer and $h(X)$ has the binomial distribution $(n,p)$. Also $G(p)=(1-p)^n$. No regularity in $p$ is required.

**Second conclusion.** If also $E_p X=sp$ at every setting then for a common action $a>0$ all tested totals and readings satisfy $s=na$ and $X=a h(X)$ almost surely. Consequently both the spacing and the assignment probabilities follow. This is a statement about occupied levels. The response between those levels remains unconstrained.

## Proof using the highest harmonic

First $G(0)=1$ by zero phase and $G(1)=0$ by exclusivity at $p=0$. A complete turn in (2) implies $e^{2\pi i h(X)}$ constant almost surely at each setting. Thus all occupied labels at a given setting lie in **one translate** of the integers. The translate could vary. Boundedness by $0$ and $h(s)$ makes the set finite.

At $p=1/2$ the translate drops out of the squared magnitude. A finite sum of cosines of integer multiples of $\phi$ is a polynomial in $\cos\phi=1-2d$, where $d=\sin^2(\phi/2)$. Hence $G(d)$ is a nonconstant polynomial on the full interval. Denote its degree by $m$. There are only finitely many zeros. For all but finitely many $p$ both $G(p)$ and $G(1-p)$ are positive. By (1) both extreme readings occur, so the occupied labels include $0,h(s)$. Their difference $n=h(s)$ is an integer, positive by monotonicity.

Let $z=e^{i\phi}$, $q=1-p$. At those generic interior settings the coefficient of $z^n$ in the squared magnitude is precisely $G(p)G(q)$ since only one pair of readings has that difference. There is no higher harmonic. On the right $d=pq(2-z-z^{-1})$, so the highest positive power is $m$ with coefficient $c_m(-pq)^m$ for leading coefficient $c_m$ of $G$. Thus $m=n$ and the following identity holds as a polynomial in $p$:

$$
 G(p)G(1-p)=(-1)^n c_n [p(1-p)]^n . \tag{3}
$$

Every complex root of $G$ must be 0 or 1. Since $G(0)=1$ all are 1 and $G(p)=(1-p)^n$. In particular the two extremes occur at **every** interior setting. There is no exceptional setting at which the translate can jump.

The probability polynomial $H(z)=E_p z^{h(X)}$ at any interior setting therefore has degree $n$, constant term $q^n$, and
$$
 H(z)H(1/z)=(q+pz)^n(q+p/z)^n .
$$
All roots must be $-q/p$ or $-p/q$. Normalization at one gives $H=(q+pz)^{n-j}(p+qz)^j$ for some $j$. Its constant term forces $j=0$ if $p\ne q$. At balance the factors coincide. The endpoints are fixed by (1). This proves the first conclusion by [standard reciprocal-root reasoning](sameblank-protocol.md).

All labels $0,\ldots,n$ occur. Let $x_j$ be the unique amount with $h(x_j)=j$. The mean condition reads
$$
 \sum_{j=0}^n (x_j-sj/n){n\choose j}p^j(1-p)^{n-j}=0 .
$$
Divide by $(1-p)^n$ and use the polynomial variable $p/(1-p)$. Every coefficient vanishes. In particular $s/n=x_1$. The first nonzero amount $a=x_1$ is shared by every positive preparation because $h$ is the same injective function. This proves the second conclusion. Conversely a binomial law on this common lattice with $h(aj)=j$ satisfies all three tests.

## What fails without each input

* **Mean omitted.** Put probabilities of a three-trial binomial on amounts $0,.6,2.4,3$, with a strictly increasing piecewise-linear $h$ taking labels $0,1,2,3$ there. Port exchange still works. Both blank and return identities hold. At .7 the mean is 2.2008 instead of 2.1. The labels alone are evenly spaced.
* **Injectivity omitted.** Split each interior binomial mass equally at $1\pm.2$ or $2\pm.2$ with $s=3$. Let a nondecreasing response have plateaus mapping both members of each pair to the corresponding integer. Endpoints stay fixed. The correct mean and both equations survive. Fractional readings remain.
* **Common calibration omitted.** Use $s=2$ or $s=3$, both with $n=2$ and $h_s(x)=2x/s$. Each trial family satisfies all the single-source requirements, but the inferred units are 1 and 1.5. One strictly increasing $h$ could not give both totals label 2.
* **Common blank omitted.** The moving-offset and sharp-turn controls in [44G](equalreturn-proof.md) pass a weaker equal-return rule. The former has no blank in the first arm at any interior setting. The latter predicts .36 directly at .64 and zero on reversal. They violate (1) with the measured return function.

The phase rule uses the average of phase factors before squaring, exact zeros and the same response on each preparation. It is a substantive coherence and measurement law. Unit changes $X\mapsto bX,\ h(x)\mapsto h(x/b)$ preserve every comparison. This proof determines a common spacing in measured units given the premises. It neither selects a numerical value nor extends the law to arbitrary untested sources.
