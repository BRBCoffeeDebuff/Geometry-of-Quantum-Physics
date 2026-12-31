# 58Z · A one-number check of two identical later probes

[Reader](twosigns.md) · [Checks](twosigns-check.md) · [Literature and protocol](twosigns-protocol.md)

Use signs $S,X,Y=\pm1$ in time order. After $S$ seal a normalized reading $M\in[0,1]$, with no later changes to that file. Define

$$
D=E[(M-1/2)(Y-X)].
$$

If $X,Y$ have equal conditional means given the sealed record and $S$, then $D=0$. This follows for every mixture of two unchanged occupations and identical fresh probe laws, regardless of the earlier calibration or prior. Ordinary diagonal quantum probes give the conditional two-label probabilities by multiplying the likelihoods at each occupation and adding with the conditional diagonal weights. They are symmetric. A calibrated single next sign alone cannot distinguish the two mechanisms by its response given the stated share. Two future signs are the smallest mean-order comparison. Other readings of $M$ itself may already distinguish prepared models.

### Exact effect of advance information

Let $B=\pm1$ be fair and let all three reports be independent with means $cB$ conditional on $B$. In the complete list $M=P(B=1\mid S,Y)$, omitting $X$. In the blurred version take $M=P(B=1\mid S,L)$ where $L=rY+G$, with $G$ independent standard normal. Given $S$ write $p=(1+cS)/2$ and $q=E[Y\mid S]=c^2 S$. Regression of $B$ on the binary $Y$ is affine with slope $a=c/(1+c^2)$, since the conditional covariance is $c(1-c^2)$ and the conditional variance of $Y$ is $1-c^4$. Hence, with $U=E[Y\mid S,L]$,

$$
2(M-p)=a(U-q),\qquad E[X\mid S,L]=c(2M-1).
$$

The second equality follows from independence given $B$. The conditional mean difference $E[Y-X\mid S,L]=(1-ca)(U-q)$ then gives

$$
D=\frac{c}{2(1+c^2)^2}E[\operatorname{Var}(U\mid S)].
$$

For a complete clue $U=Y$ this is $c(1-c^2)/[2(1+c^2)]$. At $c=0.6$ the value is $12/85$. The perfect and blind probe endpoints both give zero. Among these complete-clue examples, differentiating gives the largest score at $c=\sqrt{\sqrt5-2}$. This optimization is descriptive. It was not used to pick the primary test.

### A hidden plan missed by all sign-order comparisons

At $c=0.6$ draw a fair extra bit $h=\pm1$ after $S$. Write $M=p+0.15h$. Conditional on these two bits use

$$
P(X=x,Y=y\mid S,h)=
\frac{1+c(2M-1)(x+y)+(c^2+0.24h)xy}{4}.
$$

Direct substitution gives nonnegative probabilities even at the most extreme $M=0.05,0.95$. They sum to one. Both conditional sign means equal $c(2M-1)$. Every function of $S,M$ times $Y-X$ has zero mean. Averaging $h$ gives exactly the original three-sign law. If a second written amount is needed before $Y$, writing the ordinary posterior given $S,X$ passes the weaker current-share calibration. The earlier hidden bit still predicts the pair product,

$$
E[(M-p)(XY-c^2)]=0.15\cdot0.24=0.036.
$$

Under a fresh endpoint mixture the product expectation is $c^2$ even conditional on the sealed value. In fact a two-bit table is specified by its two means and product. Verifying those **conditional** moments tests the entire two-bit law. Finitely many pooled scalar checks do not generally certify all conditional moments or the future process.

This control also clarifies a limitation of the broader investigation. A cheaper substitute for a full interference experiment can reject particular hidden plans. It does not establish the geometry, the physical path, or the action carried by one registration.
