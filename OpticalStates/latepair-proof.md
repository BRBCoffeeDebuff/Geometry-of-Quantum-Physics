# A quantitative floor for a late binary decision

[Reader](latepair.md) · [Checks](latepair-check.md) · [Literature and protocol](latepair-protocol.md)

Use $B=gd$, $r=L/d\in(0,1]$ and express time in delay units with origin at the central midpoint. A common translation changes no assumption. For a fair sign let $P_\pm=P_{x\pm1/2}$ denote the fixed readout laws, $Q=P_0$, and $e(x)$ the least conditional error from these records. Define $w(x)=(1/2+|x|)^{-2}$ and $f(e)=-\log(4e(1-e))$.

With affinity $A=\int\sqrt{dP_-\,dP_+}$, normalization of the geometric mean gives
$$
D(Q\Vert P_-)+D(Q\Vert P_+)\ge -2\log A\ge f(e(x)).
$$
The first difference is twice the divergence to that normalized law whenever finite. The second follows by Cauchy–Schwarz applied to the difference and sum of square roots, giving $\mathrm{TV}^2\le1-A^2$, and $2e=1-\mathrm{TV}$. This works for general records by taking a common dominating measure. Integrate over the midpoint interval $I=[-r/2,r/2]$. The two sampled pieces of the time axis have disjoint interiors and each inverse squared distance to zero is at least $w(x)$. By [51L, Eq. 2](clocklaw-proof.md),
$$
\int_I w f(e)\,dx\le 2\pi B.
$$
There is no divergence problem at a shared endpoint. For longer intervals apply the argument separately after dividing into equal pieces of length at most one and recentering each. Counting overlapping images as disjoint would be incorrect.

**Three estimates.** Write $h(c)=(1-\sqrt{1-e^{-c}})/2$, the inverse of $f$ on $[0,1/2]$. The uniform mean error is at least
$$
h\left(\frac{\pi B(1+r)^2}{2r}\right),\qquad
\frac1{1+r}h\left(\frac{2\pi B}{W}\right),\qquad W=\int_I w\,dx=\frac{4r}{1+r}.
$$
These follow from convexity using the minimum weight, then weighted Jensen followed by $w\le4$.

For the sharpest consequence of this single budget take $\lambda>0$ and minimize $e+\lambda w f(e)$ pointwise. Differentiation and strict convexity give
$$
E_\lambda(x)=\frac{2z}{1+2z+\sqrt{1+4z^2}},\quad z=\lambda w(x).
$$
Set $\int_I w f(E_\lambda)=2\pi B$. For $B>0$ the left side decreases continuously from infinity to zero, so there is one solution. Integrating the pointwise minimum and using feasibility proves $\bar e\ge r^{-1}\int_I E_\lambda$. Saturation in this relaxation does not imply physically realizable laws. For zero mean the clock is stationary, $\bar e=1/2$. At fixed positive $B$ the relaxed bound vanishes as $r\to0$ since even the feasible constant $h(2\pi B/W)$ tends to zero. One pair can indeed be read exactly at $B=\pi/2$.

At $r=1,B=\pi/2$ the three estimates are approximately 0.00001293, 0.00090061, 0.00166389. A conservative analytic certificate independent of quadrature uses the second, $h(\pi^2/2)/2>0.0009$. All bounds apply to any decoder because the derivation already grants the best possible classical processing.
