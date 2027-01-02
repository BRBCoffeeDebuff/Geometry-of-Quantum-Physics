# Minimum alphabet at the optimal quantum fraction

[Reader](bitcut.md) · [Checks](bitcut-check.md) · [Screen](bitcut-protocol.md)

## Why a decision on the input cannot help at equality

Let there be at most two classical messages on the early-only branch, with positive input effects $G_1,G_2$ and sum $G$. Even if the instrument decides whether to keep a quantum system based on the input, attaining [50C's mixed-state optimum](trinecut-proof.md) gives $\operatorname{tr}G/2=1/16$.

For any sharp rotated hexagon, only messages supported on one of its six lines may contribute to a directional outcome. This follows from the zero on the opposite input, including when only the equator is tested. Choose a rotation avoiding both messages' possible rank-one lines. Then the entire early output must be assigned to the scalar patterns, whose total effect is $I/16$. On the disk this bounds the early probability by $1/16$ in every direction. Equality on the mixed input forces the **planar projection** of $G$ to be $I/16$. We need no constraint on a possible hidden $Z$ component.

It follows that on the equator the classical effects have opposite Bloch coefficients along one common axis. If both vanish choose any axis. After normalizing by $1/16$, they can be realized by a sharp projection on the chosen axis followed by a stochastic map, by diagonalizing their planar effects. Thus it suffices to rule out the sharp bit.

## A shortfall of one in 256

Take the bit along $X$ and use the [50B setting](allcuts-proof.md) $(X,X,Y)$. For each sign pattern write the target effect as $aI+xX+yY$. The earlier part is $hI+kX$ with $|k|\le h$. Positivity of the residual requires
$$a-h\ge\sqrt{(x-k)^2+y^2}.$$
The best choice for given $h$ clips $x$ to $[-h,h]$. Hence the maximum is
$$h_{\max}=\begin{cases}
a-|y|,& |x|\le a-|y|,\\
(a^2-x^2-y^2)/(2(a-|x|)),& |x|>a-|y|.
\end{cases}$$
In the second case the residual is tight at the closest endpoint. Opposite patterns permit opposite $k$ so there is no gain from a different allocation.

In units of $1/128$, the four same-first-sign patterns have $(a,|x|,|y|)=(24,20,13)$, yielding $h_{\max}=7/8$. The other four have $(8,0,7)$, yielding one. Thus the total early mass cannot exceed $(4\cdot7/8+4)/128=15/256<1/16$. The [50C trine](trinecut-proof.md) reaches $1/16$, so three symbols are necessary and sufficient.

## Changing the accounting

Allow an extra shared random variable $k$ choosing a uniform trine axis $u_k$ and send the binary projection sign $s$ on that axis. On the later end use $s u_k$ as an arrow. For input vector $b$, its mean is $\sum u_k u_k^T b/3=b/2$. This reproduces the factor needed by 50C. The apparently binary procedure uses the index as well as the bit. The theorem counts all side information spanning the cut. It does not lower-bound transmitted bits when shared randomness is a separate free resource.
