# 59B · Characterizing the ruler by complete reveals

[Reader](fairscale.md) · [Checks](fairscale-check.md) · [Literature and protocol](fairscale-protocol.md)

### A restricted test

Let $g$ be a continuous map from the closed probability simplex to a finite-dimensional Euclidean recording space. Put $b_i=g(e_i)$ and $L(x)=\sum x_i b_i$. A fair posterior goes from $p$ to a finite random $X$ with $EX=p$, then to $e_i$ with conditional probability $X_i$. Every such update is attainable with diagonal probes by [59A](jumpcost-proof.md), ignoring unused paths. Define cost as the expectation of the sum of squared Euclidean increments.

**The staged cost equals the direct cost for every such experiment if and only if $g=L$.** It suffices to test intermediate laws on one chosen $x$ and a single vertex, allowing all starting points on the joining segment.

Indeed the difference, obtained by expanding the direct square, is

$$
2E\langle g(X)-g(p),g(X)-L(X)\rangle .
$$

Give $x$ weight $t$ and $e_i$ weight $1-t$, with $0<t<1$. Only $x$ contributes. Divide by $2t$ and take $t$ to zero. Then $\langle g(x)-b_i,g(x)-L(x)\rangle=0$. Average with weights $x_i$ to get $\|g(x)-L(x)\|^2=0$. Conversely affine recordings are martingales. All cross terms vanish even with any finite sequence and a partial final revelation. The same argument works in a Hilbert space for the finite tests.

If the cost gaps are at most $\epsilon$ at a chosen $t$, and $\|g(tx+(1-t)e_i)-b_i\|\le\omega(t)$ independently, then $d=\|g(x)-L(x)\|$ satisfies $d^2\le \epsilon/(2t)+\omega(t)d$, so $d\le\omega(t)+\sqrt{\epsilon/(2t)}$. Small probabilities amplify measurement error. Finite tests constrain only the tested $x$ without further regularity.

For a strictly increasing scalar binary ruler with endpoints 0 and 1, even one fixed interior input $p$ suffices. Mix each $x\ne p$ with the opposite endpoint to keep mean $p$. The first factor $g(x)-g(p)$ cannot vanish. Continuity covers $p$.

### A hidden bend

For $m$ paths let $c$ be the uniform vector, $v=x-c$ and $a=1.3m\min_i x_i$. Set

$$
g(x)=(c+\cos^2(a)v,\ \sin(a)\cos(a)\|v\|).
$$

Then $L(x)=(x,0)$, and $g(c)=(c,0)$. At $p=c$ the two vectors in the inner product are perpendicular pointwise. On the boundary the bend is zero. Away from both, the distortion is $\|v\|\sin(a)>0$. The balanced tests and all lower-dimensional faces together fail to identify this continuous map. The result concerns **one** inserted report. Sequences with more insertions can probe further priors on their branches.

### From a price to a physical wave

Center each coordinate by subtracting its known initial value. Give independent recording channels equal height calibration and additive action. Place the hint uniformly in the first half of the bins and the final reveal uniformly in the second half, independently of the labels. The direct protocol reveals only in the second half. Each change occurs in any specified bin with probability at most $O(1/n)$. Conditional hazard near a deadline need not be small. Here the [recording lemma](jumpcost-proof.md) still follows directly for these experiments.

For lag $r$, counting windows crossing a jump gives $r$ per jump except for $O(r^2/n)$ expected boundary losses. Windows covering both changes add $O(r^2/n)$ since the chance the times lie within $r$ is $O(r/n)$. Endpoint estimates use the same unconditional probability. The derivative and interior ramp bounds need only bounded increments and bounded total expected squared changes. Thus the expected cost compared above multiplies $H^2\log(n)/\pi$ in the least action. A change forced in the last bin alone has no such guarantee. Finite offsets, the physical number of traces and energy budgets can all differ.

A common shift and rotation of the marks preserve the cost. Equality under insertion alone leaves the distances between marks free, including zero. Pairwise equal distances $d_0$ give $\|L(x)-L(y)\|^2=(d_0^2/2)\sum_i(x_i-y_i)^2$ by expanding and using the zero sum of the differences.
