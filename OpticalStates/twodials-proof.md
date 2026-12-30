# Two common bases are necessary and sufficient for this state

[Reader](twodials.md) · [Screen](twodials-protocol.md) · [Frozen scores](twodials-design.md) · [Numerics and calibration](twodials-check.md)

## Ideal records

For a single tested preparation assume a joint law of vectors $(x_i,y_i)$ in the closed unit disk, $i=1,2,3$, independent of the later analyzer choice. Given these instructions the three signs are independent with means $x_i$ along $X$ or $y_i$ along $Y$. The proof requires only $x_i^2+y_i^2\le1$ on these two configurations. Arbitrary pre-existing correlations of the vectors are allowed. No linearity in the preparation setting is assumed.

For ideal valid signs let $M$ be the mean of the three sign expectations, $P$ the average of the three pair expectations, $T$ the triple expectation, with a subscript for the common setting. Equivalently use the same statistics of the conditional means and then average over instructions. The [49C Kraus operators](phaseprice-proof.md) at $t=0$ give

$$M_\phi=\tfrac58\cos\phi,\qquad P_\phi=\tfrac12,\qquad T_\phi=\tfrac9{16}\cos\phi.$$

The first two follow from the full marginals. The product flips all three bits, so only the central term linking the one- and two-excitation states contributes. Its weight is $9/16$ times the equal-angle [49B triple](thirdreader-proof.md). For $XYY$ the product mean is $3/16$. The probability of an ordered sign triple $(a,b,c)$ at a common angle is

$$\tfrac18[1+M_\phi(a+b+c)+P_\phi(ab+ac+bc)+T_\phi abc]$$

by permutation invariance of this state. Neither the witness nor its bound assumes symmetric arrows.

## The short inequality

Pointwise $x_1x_2x_3\le(\sum x_i^2/3)^{3/2}\le\sum x_i^2/3$ and $\sum_{i<j}y_i y_j\le\sum_i y_i^2$. Therefore $T_X+P_Y\le1$. Equality is possible with all arrows along $X$. The target exceeds it by $1/16$. One global setting can always be simulated by drawing its entire sign string from the observed joint law and aligning or reversing the local arrows. This proves minimality in the number of joint configurations for one preparation. It is not a bound for arbitrary response functions or a Bell inequality.

## A stronger family on the same records

For any real $a$,

$$T_X+(2a+a^2)M_X-2aP_X+P_Y\le1+a^2.$$

It is sharp for three identical unit arrows with horizontal coordinate 1, or $a$ if $|a|\le1$. To prove it, upper bound the conditional $Y$ pair statistic by $1-\sum_i x_i^2/3$. Set $u_i=1-x_i\in[0,2]$, $m=\sum_i u_i/3$, $p=\sum_{i<j}u_i u_j/3$, $U=u_1u_2u_3$, $q=1-a$. The remaining slack, after that replacement, expands to

$$D+q^2 m-2qp+U,\qquad D=\tfrac16\sum_{i<j}(u_i-u_j)^2.$$

For $m=0$ this vanishes. For $m>0$ complete the square and use

$$18[m(D+U)-p^2]=\sum_{\rm cyc}(u_1+u_2+u_3-u_i^2)(u_j-u_k)^2.$$

Order $u_1\ge u_2\ge u_3$. The last two coefficients are nonnegative because $u_i^2\le2u_i$ and the sum is at least $2u_2$. The first two coefficients sum to a nonnegative number by the same bound. The second squared difference is at least the first. Thus even a negative first coefficient is covered. Averaging proves the result.

The ideal target excess is $1/16+a/4-3a^2/8$. Its maximum within this unnormalized family occurs at $a=1/3$ and is $5/48$. This choice optimizes the stated gap only. Sample size also depends on the score range and trial distribution.

## Separate axes and the diagonal counterexample

Keep the first receiver on $X$ and measure $XX$ or $YY$ on the other two. The sum of the two weighted expectations in the [design](twodials-design.md) is bounded by zero since the pointwise value is

$$(1+x_1)(x_2 x_3+y_2 y_3-1)\le0.$$

The target excess is $1+9/16+3/16-(1+5/8)=1/8$. This is the standard separable-pair test multiplied by a nonnegative weight from one local outcome. The gain in raw units does not imply a better normalized test.

For common settings at $\phi=\pm\pi/4$, draw a shared unit arrow with $x=\sqrt{3/5}$ with probability $(5/8)/\sqrt{3/5}$ and $x=0$ otherwise. Choose the sign of $y=\pm\sqrt{1-x^2}$ fairly. Then $E x=5/8$ and $E x^3=3/8$. Its projected first, second and third moments are $5/(8\sqrt2),1/2,(3E x-2E x^3)/(2\sqrt2)=9/(16\sqrt2)$ at either setting. Independent biased coins on this arrow give the full target tables. This rotated design fails even at infinite precision.
