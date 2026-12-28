# 27M · A sharp three-axis inequality with angle and readout errors

[Reader first](three.md) · [Priority check](three-protocol.md) · [Numerical and experimental comparison](three-test.md)

## Ideal geometry

A tagged system carries an arbitrary real vector $z\in\mathbb R^2$ before the independent, uniform choice of one of three axes. Write $v(\theta)=(\cos\theta,\sin\theta)$ and $x_j=z\cdot v(2\pi j/3)$, $j=0,1,2$. This is a claim about potential linear responses, with no simultaneous readout required. Since $\sum v=0$ we have $\sum x_j=0$. Conversely any such triple is realized by solving the first two projection equations. This is exactly the constant-sum coupling problem in [Wang and Wang, Definition 2.1](three-protocol.md#priority-check).

For any $s>0$ score one reading by

$$
h_s(x)=(1-||x|-s|/s)_+.
$$

If a score vanishes, the sum is at most two. Otherwise choose signs $\sigma_j=\mathrm{sgn}(x_j)$. Then $\sum |x_j-s\sigma_j|\ge s|\sum\sigma_j|\ge s$. Hence the score sum is at most two, attained by $(s,-s/2,-s/2)$. Arbitrary mixing and a previous tag preserve this cap. No bound on $|z|$ is needed. The two-setting construction in [27L](shadow-proof.md#attempts-to-break-it) proves minimality whenever the quantum score exceeds $2/3$.

With known nonuniform setting probabilities, the same loss of a unit costs at least the smallest probability $p_{\min}$. The sharp cap becomes $1-p_{\min}$ by putting the zero reading there and opposite peaks on the other two axes. Dependence between $z$ and the next choice requires a bound on their conditional probabilities or another assumption.

## Sharp stability bound

Suppose each angle changes by at most $d$ radians and each signed reading by at most $\epsilon$. Allow the three potential errors to depend on $z$. It suffices to bound each possible triple since for independent choice one may couple the three conditional error laws arbitrarily. On $0\le d\le0.01$ and $0\le\epsilon/s\le0.02$ the sharp upper bound on the mean is

$$
C(s,\epsilon,d)=\frac{5-(1-\epsilon/s)\left[1+\cos d/\cos(\pi/3-d)\right]}{3}.
$$

For the proof let the gaps opposite the three axes be $\alpha,\beta,\gamma$ in cyclic order. They sum to $2\pi$ and each is between $\pi/2$ and $\pi$. The vector of positive weights $\lambda=(\sin\alpha,\sin\beta,\sin\gamma)$ satisfies $\sum\lambda_j x_j=0$ for the actual projections. This follows by expansion of the two-dimensional determinants of the direction vectors. Put $\Lambda=\sum\lambda_j$ and $M=\max\lambda_j$. Every signed sum of the three weights has magnitude at least $\Lambda-2M>0$. For observed values $y_j$ with all three scores positive,

$$
M\sum |y_j-s\,\mathrm{sgn}(y_j)|
\ge s(\Lambda-2M)-\epsilon\Lambda.
$$

This follows from the weighted sign sum and $|\sum\lambda_jy_j|\le\epsilon\Lambda$. A zero score already gives the required cap.

Relabel so $\alpha$ is the smallest gap and $M=\sin\alpha$. Write $\alpha=2\pi/3-2u$, $0\le u\le d$. The errors of the two axes bounding this gap differ by $2u$, so their midpoint error is at most $d-u$ in magnitude. Comparing it with the remaining angle gives $|\beta-\gamma|/2\le 2d-u$. Therefore

$$
\frac{\Lambda}{M}
=1+\frac{\cos((\beta-\gamma)/2)}{\cos(\alpha/2)}
\ge 1+\frac{\cos(2d-u)}{\cos(\pi/3-u)}
\ge 1+\frac{\cos d}{\cos(\pi/3-d)} .
$$

The last ratio before minimization decreases with $u$ by logarithmic differentiation. Substitution proves the formula.

Use angular errors $(d,d,-d)$. Enforce $x_1=x_2=-s+\epsilon$ by solving the corresponding two linear equations, indexing axes from zero. This forces $x_0=(\Lambda/M-1)(s-\epsilon)$, with the smallest possible ratio. Give all three readings error $-\epsilon$. Then $y_1=y_2=-s$ and $s\le y_0\le 2s$ in the stated regime, so every inequality is tight. Common rotation alone preserves the ideal angular relation. This analysis covers relative misalignment as well.

## Quantum mean and verification of the small excess

Use the [quadrature density of 27L](shadow-proof.md#statements-and-domains) with $R=|X|$, survival $\eta$ and $\varphi$ the standard normal density. The tail probability and partial first moment follow by integration by parts,

$$
P(r)=\operatorname{erfc}(r/\sqrt2)+2\eta r\varphi(r),\qquad
M(r)=2(1+\eta+\eta r^2)\varphi(r).
$$

Here $M(r)=E[R\mathbf 1_{R>r}]$ is unrelated to the angular weight above. Set $H(r)=M(r)-rP(r)$. The tent is a sum of three hinges, hence

$$
F(s,\eta)=E h_s(X)=\frac{H(0)-2H(s)+H(2s)}s,\qquad
s^2\partial_s F=2M(s)-M(0)-M(2s).
$$

For $0<\eta<1$ the derivative of the right-hand numerator is $4s[2p_\eta(2s)-p_\eta(s)]$. The ratio $p_\eta(2s)/p_\eta(s)$ starts at one and tends to zero. Its log derivative in $y=s^2$ is

$$
\frac{3\eta(1-\eta)}{(1-\eta+4\eta y)(1-\eta+\eta y)}-\frac32 ,
$$

strictly decreasing. Thus the ratio crosses one half exactly once. The numerator starts at zero, rises and then falls to $-M(0)$. Its sole positive root maximizes the tent mean. At the prespecified $\eta=0.95$ this is $s=1.8086899142703$ to displayed precision. Hold this width fixed. The mean is affine in survival and exceeds $2/3$ for $\eta>0.94992233\ldots$.

**Certifying the sign.** At the rational $s=1.80868991427$, the excess is strictly between 0.00002096146 and 0.00002096148. The [exact integer and fraction check](three.py) uses

$$
H(r)+r=\sqrt{2/\pi}\left[(1+\eta)e^{-r^2/2}+r\int_0^r e^{-v^2/2}\,dv\right].
$$

Truncate the exponential Taylor sums after degrees 61 and 62 in $v^2/2$. Taylor remainders have opposite fixed signs on the whole nonnegative axis, so integration preserves the bounds. Bound the square root by squaring rational endpoints against the alternating arctangent expansion of $\pi=16\arctan(1/5)-4\arctan(1/239)$. The linear terms cancel in $F$. Since the optimum is at least this good, a floating-point error cannot explain the ideal violation. The larger lossless excess already follows from the same fixed width and positive slope.

## Broken alternatives

For the [27L score](shadow-proof.md#the-ruler-score), the triple $(0.72,0.72,-1.44)$ scores three full points at its 95% settings. Its bound for a continuous random angle is invalid on three axes.

Repeat the triangle every $2s$ instead. This equals one minus the distance to the nearest odd multiple of $s$, divided by $s$. The nearest three odd multiples have nonzero sum of magnitude at least $s$, proving the same ideal cap. With $z=((4k+1)s,0)$ and the last two axes at angles $\pm\arccos[-(2k+1)/(4k+1)]$, all readings are odd multiples. The angle errors tend to zero as $k$ grows. Thus **any** positive angular tolerance allows a perfect classical score if radii are unrestricted. The single tent avoids these distant peaks.
