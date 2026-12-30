# A stable lower bound without assuming perfectly dark outputs

[Reader](softloop.md) · [Checks](softloop-check.md) · [Literature and protocol](softloop-protocol.md)

Use [51J's three possible records](hexloop-proof.md). Write $x(t)$ for the vector of square roots of their probabilities, $y(t)=x(t+\pi)$, and $r_i(t)=\min(x_i(t),y_i(t))$. The least error for one pair given the record is $\|r(t)\|^2/2$. Let $e$ upper bound its uniform mean, for example by the actual decoder's error. Let $E$ be the mean squared projective speed. By [51I](raydial-proof.md) it dominates the mean squared speed of $x$.

## Exact-discrimination comparison

Set $a=\max_{i,t}r_i(t)$. Define $u=(x-a)_+$ componentwise and $z=u/\|u\|$ when $a<1/\sqrt3$. Then $\|u\|\ge1-\sqrt3\,a$. Opposite $z$ have disjoint support by construction. This is an auxiliary loop for a proof. No threshold or deletion is applied to the data. Let
$$L=\frac1{2\pi}\int\sum_{i:x_i\le a}|x_i'|^2\,dt.$$
Differentiating the positive part keeps only active coordinates almost everywhere. Normalization projects to the tangent plane and divides by the norm. Applying 51J to $z$ therefore gives
$$E\ge L+F(a),\qquad F(a)=\tfrac98(1-\sqrt3\,a)_+^2.$$
For $a\ge1/\sqrt3$ this follows trivially without constructing $z$. If every axis has error at most $\epsilon$, then $a\le\sqrt{2\epsilon}$ and $E\ge F(\sqrt{2\epsilon})$.

## Charge the cost of hiding the worst overlap

Choose the coordinate attaining $a$ and write $f=r_i$, periodic with period $\pi$. Over one such period, $\int f^2\le2\pi e$. At almost every angle its derivative is that of the smaller amplitude at one of the two endpoints, which is at most $a$ in value. Hence $\int |f'|^2\le 2\pi L$ by counting each possible contributing endpoint once. Ties have equal derivatives almost everywhere on their coincidence set. The excess of the maximum of $f^2$ above its mean is at most half its total variation, since it is periodic. Thus
$$a^2\le 2e+\int|ff'|\le2e+2\pi\sqrt{e L}.$$
Combining gives the mean-only certificate for $e>0$,
$$E\ \ge\ \min_{a\ge0}\left[F(a)+\frac{(a^2-2e)_+^2}{4\pi^2e}\right].$$
For $0<e<1/6$ the minimizer is the unique zero of the derivative between $\sqrt{2e}$ and $1/\sqrt3$ by strict convexity there. At zero error the limit is $9/8$ since any minimizing $a$ must tend to zero. For $e\ge1/6$ the bound is zero. The method needs no measurement of winding under noise. The weaker version replaces $L$ by $E$ in the overlap estimate and ignores $L$ in the speed inequality. It gives $E\ge F(\sqrt{2e+2\pi\sqrt{eE}})$, with an inferior certification threshold. Neither estimate is claimed sharp.
