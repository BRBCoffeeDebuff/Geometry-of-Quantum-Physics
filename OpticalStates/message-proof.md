# 39O · A finite packing and a continuum cover

[Reader](message.md) · [Comparison and closest results](message-protocol.md) · [Integer checker](message_cert.py) · [Instrument and controls](message-check.md)

## Claim

Use [39N, §1](encode-proof.md). Each segment lies in the real zero-integral subspace $X$ of $L^2(0,1)$. Write $f(a)$ for the past at age $a$, $\|f\|_2\le1$, and $w(x)$ for the future at time $x$. Time and energy are normalized by the window length and the input energy cap. Divide action by their product. With $P$ removing the mean, $H$ and $C$ are the mean-removed integral operators with kernels $-\log|x-t|/\pi$ and $-\log(x+a)/\pi$. Let $A=H+I/8$. The optimal reply and excess cost are
$$
w_f=-A^{-1}Cf,\qquad J_f(w)-\min J_f=\|w-w_f\|_A^2,\qquad
\|v\|_A^2=\langle v,Av\rangle .
$$
Choose the message deterministically from the past. It may depend discontinuously on the waveform. The decoder uses only that message and fixed apparatus. No per-input state, feedback or arrival-time information crosses the cut by another route.

Let $M$ be the fewest messages guaranteeing excess at most $10^{-4}$ on every input. Then
$$
18\le M\le32,\qquad \lceil\log_2 M\rceil=5 .
$$
The problem is exactly a covering by balls of radius $0.01$ around the decoded responses in the $A$ norm. A pair of ideal responses more than $0.02$ apart must have different messages. This argument requires no continuity of the encoder. With continuity into a finite discrete alphabet the encoder on this connected input set would be constant.

## 1. What is verified with integers

Use $n=1024$ equal cells, orthonormal basis $\sqrt n\,\mathbf1_j$ and cell projector $Q$. The [six columns](message-rational.csv) divided by $10^9$ give two maps $U,W$ from $\mathbb R^3$ into the past and future step functions respectively. The checker verifies zero column sums, $\|U\|_F<2$ and $\|W\|_F<1/5$. The singular vectors used to suggest these arrays can be discarded.

Write $A_n,C_n$ for the raw cell matrices and $P_n$ for subtraction of the coordinate mean. The [corner rule and rounding analysis](encode-bounds.md) apply also at $n=1024$, since all nonzero distances used are between $1/1024$ and 2, with $|\log d|<7$. The two approximate matrices have Frobenius errors at most $\epsilon=4n^2\,10^{-18}$ each. Hats denote arithmetic with these matrices. The checker uses rational operations after the enclosed logarithm evaluations. The decimals shown in the [summary](message-data.csv) are rounded for display.

## 2. Eighteen different answers are necessary

For each integer pair $(x,y)$ in the [packing](message-pack.csv), take $v=(x/96000,y/15000,0)$ and input $Uv$. The 16 interior examples have $x=10050$ times an odd integer from $-7$ to 7 and $y=\pm10050$. The tips are $(\pm95000,0)$. The largest input norm squared is below 0.986.

For a difference $t$ of two coefficient vectors, linearity gives $w_{Ut}$ as the difference of their ideal replies. Its squared $A$ norm is the gain over silence for input $Ut$. Trying $Wt$ can only lower that gain, so
$$
\|w_{Ut}\|_A^2\ge t^T(-\Gamma-U^T C_n^T W-W^T C_n U)t,\qquad
\Gamma=W^T A_n W .
$$
The checker subtracts $3\epsilon\|t\|^2$ from the computed form. This covers matrix error by the two Frobenius estimates. The minimum over all 153 differences exceeds $0.00040584>4(0.0001)$. Two satisfactory answers for the same message would violate the triangle inequality. This rules out every four-bit controller, including one with arbitrary nonlinear processing.

## 3. Budget the part outside three templates

The best approximation to $w_f$ in the span of $W$ is its $A$-orthogonal projection $Wq$, where
$$
q=-\Gamma^{-1} W^T C f .
$$
Here $C$ acts on the entire past. Orthogonality adds the loss outside this span and the coding loss inside it **in squares**. To bound the former, try the simpler reply $W U^T Qf$, which lies in that span and has norm below one. The checker double-centers $\widehat C+\widehat A WU^T$ with $P_n$. The squared Frobenius norm is below $1.771\,10^{-7}<(0.000425)^2$.

For completeness, let $r=Aw+Cf$ for the trial reply. The [within-cell bounds](encode-bounds.md) use that the derivative of the log potential is a restricted Hilbert transform of norm at most one. Thus the cell residual from unresolved past has norm at most $\|(I-Q)f\|/(\pi n)$ by duality and cell Poincaré. Combine with the resolved residual by Cauchy–Schwarz to get $\|Qr\|^2\le(0.000425+2\epsilon)^2+1/(\pi n)^2$. The within-cell residual of the two segments has squared norm at most $2/(\pi n)^2$. Using $\|A^{-1}\|\le8$ and $\pi^2>9$ gives
$$
\|w_f-Wq\|_A^2\le\langle r,A^{-1}r\rangle\le
d=8\left[(0.000425+2\epsilon)^2+3/(9n^2)\right]<0.000004.
$$

## 4. Enclose the coefficients in an ellipsoid

Put
$$
L=\operatorname{diag}(0.09635,0.01510,0.00345),\quad
D=\operatorname{diag}(a,b,c)=\operatorname{diag}(0.097,0.01525,0.0038),\quad z=Lq .
$$
We need $0\prec\Gamma\preceq L^2$ and $\|D^{-1}z\|\le1$. The latter follows from
$$
S=W^T C C^* W\preceq \Gamma D^2 L^{-2}\Gamma .
$$
Indeed multiply on the left by $D^{-1}L\Gamma^{-1}$ and on the right by its transpose. This bounds the squared operator norm from the full past to the scaled coordinates by one.

The checker tests positive definiteness by all three leading principal minors. It verifies $\epsilon I\prec\widehat\Gamma\prec L^2-\epsilon I$ and, writing $R=D^2L^{-2}$ and $\widehat S=(P_n\widehat C^T W)^T(P_n\widehat C^T W)$, verifies
$$
\widehat\Gamma R\widehat\Gamma-\widehat S-\frac{W^T W}{9n^2}-\epsilon I\succ0 .
$$
The subtracted covariance term dominates that of $(I-Q)C^*W$ by the same Hilbert transform and Poincaré bound applied to every $Wv$. Resolved and unresolved contributions are orthogonal. To check rounding, $\|C\|<1$ and $\|A\|<2$ follow by integrating the squared kernels. Hence $\|\Gamma\|<0.08$, $\|\widehat\Gamma-\Gamma\|\le0.04\epsilon$ and $\|R\|<2$. Expanding the product changes $\Gamma R\Gamma$ by less than $0.014\epsilon$. The resolved covariance changes by less than $0.081\epsilon$ because the exact factor has norm below $0.2$ and its perturbation is at most $0.2\epsilon$. Thus the single $\epsilon I$ allowance suffices. All matrix claims hold for the exact operators.

## 5. A five-bit cover

A reply at planar point $(s,t)$ is $W L^{-1}(s,t,0)^T$. By $\Gamma\preceq L^2$ the loss within the span is at most the ordinary squared distance from $z$ to $(s,t,0)$. Use both signs of each coordinate and these edges for the eight strips in $|z_1|$, in millionths,

~~~text
0   10000   20200   30800   42100   54300   67800   82900   97000
~~~

For edges $l,h$ in original units put $m=(l+h)/2$ and $u=\sqrt{1-(l/a)^2}$. The spot in the positive quadrant is $(m,p)$, with $p$ rounded to millionths from $(b^2-c^2)u/(2b)$. The checker uses the actual [stored spots](message-book.csv). We have $v=|z_2|\le bu$ and $z_3^2\le c^2(u^2-v^2/b^2)$. The resulting bound on $(v-p)^2+z_3^2$ is convex in $v$. Its maximum is at one of the two endpoints. Equating their values before rounding explains the choice of $p$. The matching strip and signs therefore give a bound on **total** excess
$$
d+(h-m)^2+\max\{p^2+c^2u^2,(bu-p)^2\}.
$$
Rounding $u$ upward by at most $10^{-12}$ with integer square root and maximizing over the [eight strips](message-grid.csv) gives less than $0.000094894$. For the second endpoint the checker verifies $p<b\,u_{\rm upper}$. Enlarging the allowed interval and the bound on $z_3^2$ is conservative. Choosing the nearest planar point can only improve the Euclidean bound. This proves the stated sufficiency for 32 messages. Padding also gives a 64-message solution.

If the measured pair has Euclidean error at most $\delta$, the chosen spot is at most $2\delta$ farther from the true pair than the closest one. This increases the full error norm bound by at most $2\delta$ by the triangle inequality, leaving the other squared components fixed. At $\delta=0.0001$ even $(\sqrt{0.000095}+2\delta)^2<0.0001$. Playback errors would need an additional allowance.
