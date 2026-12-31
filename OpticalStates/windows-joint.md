# 38I · Can any joint device give independent reports?

[Reader](windows.md) · [Separate meters](windows-proof.md) · [Protocol and sources](windows-protocol.md) · [Checks](windows-check.md)

A processor with both readings can coordinate two bits. What price must it pay to make them **statistically independent at each coherent input**? With fixed marginal functions the price is a limit on their common calibration. A gift of the actual preparation label, or an additional copy of the state, would change the problem.

## The only candidate

Keep $R,S,\rho,b_i,\lambda_i$ from [the separate-meter proof](windows-proof.md). Suppose any one fixed four-outcome measurement has coherent marginal blank rates $p_i=b_i\sqrt{1-\lambda_i/2}\,\exp(-\lambda_i m_i^2/4)$ on all coherent inputs. It could operate jointly, on the full field with arbitrary auxiliary systems in fixed states. Independence requires the coherent diagonal $p_1p_2$ for its both-blank effect.

Let $x=\sqrt{s_1}X_1$, $y=\sqrt{s_2}X_2$, $c=\rho\sqrt{s_1s_2}$ and $h=\sqrt{1-c^2}>0$. The only possible four effects, written as functions in the joint quadrature representation, are
$$
J_{12}=\frac{b_1 b_2}{h}\exp\left[-\frac{x^2+2cxy+y^2}{2h^2}\right],\quad
B_1-J_{12},\quad B_2-J_{12},\quad I-B_1-B_2+J_{12}, \tag{1}
$$
where $B_1=b_1 e^{-x^2/2}$ and $B_2=b_2 e^{-y^2/2}$. Here $J_{12}$ denotes a joint effect candidate, distinct from the phase rotation.

To check this, start from the desired independent probability. As a function of the mean $m$ its Gaussian covariance matrix is $S^{-1}+I$. The measured quadratures add covariance $R$. The candidate kernel therefore needs covariance
$$
S^{-1}+I-R=S^{-1/2}
\begin{pmatrix}1&-c\\-c&1\end{pmatrix}S^{-1/2}.
$$
This is positive. Convolution with the actual meter noise gives exactly the desired probability, including the prefactor by the determinant ratio. All candidates are bounded, even if some take forbidden values. [Coherent diagonal uniqueness](blank-proof.md) then forces these operators. It suffices to prescribe the probabilities on an open ball about zero by the same power series argument. The joint vacuum density is strictly positive on the plane. Hence operator positivity for the continuous symbols is equivalent to pointwise nonnegativity. Conversely, if all four are nonnegative, measuring the commuting pair and sampling this table implements the device. This is a collective decision after both readings are available.

By completing $(y+cx)^2$, $J_{12}\le B_1$ exactly for $b_2\le h$, and likewise $b_1\le h$. In particular **even one saturated marginal** rules out a product joint law for $c\ne0$ and both $b_i>0$. The remaining inequality $B_1+B_2-J_{12}\le I$ can be stricter. It and the two ceilings are necessary and sufficient for unequal factors too.

## Sharp common factor

Let $b_1=b_2=b$ and $r=|c|$. When $r=0$ every $b\le1$ works. For $0<r<1$ the maximum allowed $b$ is
$$
\boxed{b_* = h\min\left\{1,\,
\left[h(1+r)(1-r)^{(1-r)/(1+r)}\right]^{-(1+r)/(2r)}
\right\}.} \tag{2}
$$

Write $t=b/h\le1$ and take $x,y\ge0$, choosing signs so that $cxy$ is positive, which minimizes $J_{12}$. The left hand side of the last inequality divided by $h$ is
$$
K=t(A+B)-t^2 C,\quad A=e^{-x^2/2},\quad B=e^{-y^2/2},\quad
C=e^{-(x^2+2rxy+y^2)/(2h^2)}.
$$
At infinity its limsup is at most $t$, which is no larger than its value $2t-t^2$ at zero. On the axes away from zero its inward derivative is positive. It remains to examine interior stationary points.

**Every interior stationary point has $x=y$.** Suppose $y>x>0$. Put $u=r y/x$, $v=r x/y$, so $u>v>0$, $uv=r^2$. Differentiating $K$ gives
$$
A/C=t(1+u)/h^2,\qquad B/C=t(1+v)/h^2.
$$
The logarithms on the left are $(y+rx)^2/(2h^2)$ and $(x+ry)^2/(2h^2)$ respectively. Their ratio forces $f_t(u)=f_t(v)$, where
$$
f_t(z)=\frac{(1+z)^2}{z}\log\frac{t(1+z)}{h^2}.
$$
But $f_t(u)-f_t(v)$ is at least $f_1(u)-f_1(v)$ since $(u-v)(1-1/(uv))\log t\ge0$. Using $\log((1+u)/h^2)=\int_0^1 u(1+v)/(h^2+s u(1+v))\,ds$ gives
$$
f_1(u)-f_1(v)=(1+u)(1+v)\int_0^1
\frac{(u-v)h^2(1-s)}{(h^2+s u(1+v))(h^2+s v(1+u))}\,ds>0.
$$
This contradicts stationarity. Interchanging the variables excludes the other ordering.

On the diagonal put $a=e^{-x^2/2}$. Maximize $2ta-t^2a^{2/(1-r)}$ over $0\le a\le1$. The maximum equals
$$
\begin{cases}
2t-t^2,&t\le1-r,\\
t(1+r)\left[t/(1-r)\right]^{-(1-r)/(1+r)},&t>1-r.
\end{cases}
$$
The first branch always passes after multiplication by $h$. The second is increasing in $t$ and gives (2). This proof treats all four probabilities, including the chance of two signals. For the example $r=.151018\ldots$, the individual upper tests alone give $h=.988531\ldots$. That choice assigns the two-signal event a negative value near the worst reading pair. The sharp ceiling is about $.957553$.

Near zero correlation, $b_*=1-r/4+O(r^2)$ by expanding the logs. The natural joint blank excess on vacuum starts only at order $r^2$. Small vacuum correlations can therefore understate the calibration change required for exact independence on a whole family. If the requirement is relaxed to independence on **one** input, the tomography argument fails. One can reproduce two specified numbers with two coins without observing the field at all.
