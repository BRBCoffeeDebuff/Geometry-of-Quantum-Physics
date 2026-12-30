# 44D · Two midpoint intervals and an integrated score

[Explanation](halfturns.md) · [Screen](halfturns-protocol.md) · [Checks](halfturns-check.md)

## A probability interval for an unmeasured pair

For matched binary probabilities write $K=2P-1=\cos d$ with $d\in[0,\pi]$. Assume reciprocal comparisons, perfect self-match, $d(n,-n)=\pi$ and triangle inequalities for $d$. Take any $n,t$ at true separation $0<\theta<\pi$. Place $m=(n+t)/|n+t|$ and $r=(t-n)/|t-n|$. Define

$$
 A=\tfrac12(K(n,m)+K(m,t)),\qquad B=\tfrac12(K(t,r)+K(r,-n)).
$$

Write $p=P(n,t)$ and $D=d(n,t)$. By the triangle property the first two measured angles sum to at least $D$ and the other two to at least $\pi-D$. For angles $a,b$ whose sum is at least $D$,

$$
 \frac{\cos a+\cos b}{2}
 =\cos\frac{a+b}2\cos\frac{a-b}2\le \cos(D/2).
$$

If their sum exceeds $\pi$, the left side is nonpositive. We conclude

$$
 A\le\sqrt p,\quad B\le\sqrt{1-p},\qquad
 (A_+)^2\le p\le1-(B_+)^2 . \tag{1}
$$

This is the arithmetic-mean version of a known three-overlap comparison, here obtained from angular triangles. No constraint on the labels of the intermediate points was needed for (1). The midpoint locations make a rigid law tight. If $A,B$ are separately measured with fresh common rotations of the construction, the same interval holds for the rotational mean using the **mean contrasts** by Jensen. At one fixed orientation both links on each side need calibration. For uniformly randomized orientations either link of the same length has the same distribution. No joint assignment to incompatible trials is needed.

At imperfect antipodal calibration $d(n,-n)\ge\pi-a$ replace $\pi-D$ by $(\pi-D-a)_+$. Then $B\le\sin(\min(\pi/2,D/2+a/2))$, giving $p\le\cos^2((\arcsin B_+-a/2)_+)$. This also holds on averages with a uniform $a$ since the bound on $B$ is concave in $p$. It is constant one up to $p=\sin^2(a/2)$ and then equals $\sqrt{1-p}\cos(a/2)+\sqrt p\sin(a/2)$ with zero joining slope for $0<a<\pi$. The endpoints follow directly. A looser estimate uses $B\le\sqrt{1-p}+a/2$.

## Weighting the four links

Put $w=\cos(\theta/2)$, $v=\sin(\theta/2)$ and $S=wA+vB$. Then

$$
 S\le w\sqrt p+v\sqrt{1-p}=\cos((D-\theta)/2)\le1 .
$$

The linear weights correspond to the supporting line of the disk of nonnegative contrasts. This is the same quadratic constraint appearing in [asymmetric CHSH bounds](halfturns-protocol.md) for a different physical experiment. For any distribution of pairs, the probability error satisfies

$$
 \mathbb E (p-w^2)^2
 \le \mathbb E\sin^2((D-\theta)/2)
 \le 1-(\mathbb E S)_+^2 . \tag{2}
$$

The first inequality is the cosine difference identity and the second uses Jensen on the nonnegative cosine upper bound. Equality of the mean score to one enforces $D=\theta$ almost surely. In particular for fixed $\cos\theta=2/5$ both intermediate contrasts attain their referenced values if the mean score saturates. No measurement at separation $\theta$ enters the computation. **The triangles linking the two sides to $D$ are assumptions about precisely that comparison.** The [bump table](seventyrate-proof.md) violates them.

## A bounded experiment

Choose $n,t$ independently uniformly on $S^2$. Then $w^2=(1+n\cdot t)/2$ is uniform on $[0,1]$, as is $v^2$. Conditional on $\theta$ all pairs of each of the two given link lengths are uniformly oriented. Write $k(x)$ for the mean contrast at cosine $x$. Thus

$$
 \mathbb E S=4\int_0^1 x^2 k(x)\,dx=\frac43(1-2Q),
$$

where $Q$ is the unconditional miss probability under a single-link trial with cosine density $3x^2$ on $[0,1]$ and uniform orientation. Hence $Q\ge1/8$. Under the ordinary qubit law $k(x)=x$ and the bound is attained. From (2), $Q=1/8+\epsilon$ implies an all-pairs mean squared error at most $1-(1-8\epsilon/3)_+^2$. At equality continuity upgrades the conclusion to every pair. Without continuity only the almost-everywhere result follows. A change on one antipodal pair of labels can evade the integrated experiment.

No assumption of an optimal instrument is derived. If triangle consistency is dropped, take the ordinary contrast $x$ and subtract $0.15\max(0,1-|x+0.4|/0.12)$. This leaves the diagonal, opposite calibration and every acute comparison unchanged. For $x=-0.4$ it changes 0.30 to 0.225, below the lower bound from the first two links. This response is a continuous table with no proposed physical realization. It also breaks the independent rule that reversing the analyzer swaps the answers.
