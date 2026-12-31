# A three-port converse from arbitrarily small gain disturbances

[Reader](faintport.md) · [Checks](faintport-check.md) · [Literature and protocol](faintport-protocol.md)

## Assumptions and claim

Let $v$ be a unit wave in $\mathbb C^m$, $m\ge3$. Allow every preparation. At a selected port with squared amplitude $p$ an instrument reports $y$ from a finite menu of distinct positive squared gains $\lambda_y$ with continuous probabilities $\pi_y(p)$ on $[0,1]$. Multiply that component by $\sqrt{\lambda_y}$ and normalize the wave. Identical instruments use this rule given the whole past, with no hidden memory. At least one report function is nonconstant, and there is a sequence $p_n\downarrow0$, $p_n>0$, where some $\lambda\ne1$ has positive probability. If there is no neutral gain, the latter holds automatically.

Assume that making this operation at one port and ignoring its report leaves all report frequencies at a different port unchanged, for every input. Then, and conversely within these assumptions,
$$
 \pi_y(p)=a_y(1-p+\lambda_y p),\qquad a_y\ge0,\qquad
 \sum_y a_y=\sum_y a_y\lambda_y=1. \tag{1}
$$
These are the ordinary diagonal measurement probabilities. This result concerns a specified family of updates. It does not derive general quantum mechanics or exclude [other forms of measurement](faintport-protocol.md).

## Step 1. The faint inputs allow only powers or constants

Write $w_y=\lambda_y-1$, $D_y(p)=1+w_y p$. An initial reading $q$ at the second port changes to $q/D_y(p)$. The third port lets us choose **every** $q\le1-p$. Each component $f=\pi_z$ therefore satisfies
$$
 f(q)=\sum_y\pi_y(p) f(q/D_y(p)). \tag{2}
$$
For $t=\log q<0$ set $F(t)=f(e^t)$, $u_y(p)=-\log D_y(p)$ and let $m_j(p)=\sum_y\pi_y(p)u_y(p)^j$. Then (2) is a translation average of $F(t+u_y)$ on $t<\log(1-p)$. The shifts are uniformly $O(p)$ for a finite menu. Along the active sequence $m_2>0$, even if active gains become arbitrarily rare.

Fix any smooth compactly supported test function $\phi$ inside $(-\infty,0)$. For small enough $p_n$ the identity holds on its support and every shift stays interior. Multiply by $\phi$, integrate and move the translations onto $\phi$. Taylor's theorem gives
$$
 0=-m_1\int F\phi'+\tfrac12m_2\int F\phi''+O_\phi(p_n m_2).
$$
Indeed the third absolute moment is at most $\max_y |u_y|\,m_2$. This argument needs no derivatives of the response. For one nonconstant $F$ choose $\phi$ with $\int F\phi'\ne0$, possible since otherwise the distributional derivative vanishes. Dividing by $m_2$ shows that $m_1/m_2$ converges to some finite real $c$ on that sequence. The same ratios apply to all labels.

Hence $F''+2cF'=0$ in distributions for every label. Multiply the derivative by $e^{2ct}$ to see it is constant after this multiplication. Thus solutions are constants plus multiples of $e^{-2ct}$, or affine in $t$ at $c=0$. Boundedness at $-\infty$ and nonconstancy of at least one label require $s=-2c>0$. Continuity gives $\pi_y(p)=a_y+b_y p^s$ on the entire closed interval with a common $s$.

## Step 2. The full comparison fixes the exponent

Use a nonconstant component in (2) to cancel the common power of $q$. For $0<p<1$,
$$
 0=\sum_y(a_y+b_y p^s)((1+w_y p)^{-s}-1). \tag{3}
$$
Write $A_j=\sum a_y w_y^j$, $B_j=\sum b_y w_y^j$. If $A_2=0$, all $a_y$ outside neutral gains vanish by positivity. The corresponding $b_y$ are nonnegative. Divide (3) by $p^s$ and expand to second order at zero. The coefficients force $B_1=B_2=0$, leaving only a neutral gain, contrary to activity. Thus $A_2>0$.

Expanding (3) gives
$$
 0=-s p A_1+\tfrac12s(s+1)p^2 A_2-s p^{1+s} B_1+O(p^3+p^{2+s}).
$$
The first term forces $A_1=0$. If $s>1$ the positive quadratic term is impossible. If $0<s<1$, first $B_1=0$ and then the same contradiction follows. Therefore $s=1$.

Now (2) with a nonconstant affine component gives $\sum_y\pi_y(p)/D_y(p)=1$. The first port's mean after the step equals $1-(1-p)\sum_y\pi_y(p)/D_y(p)=p$. Apply the distinct-gain partial fractions argument in [58J](gainlaw-proof.md) to obtain (1). Conversely (1) in (2) verifies the invariance directly.

## From one update to a limiting port

By [58I](fairplane-proof.md) and [58K](quietneighbor-proof.md), every squared component is a bounded martingale and repeated complete rounds converge almost surely to one coordinate. Each round shrinks the expected sum of $\sqrt{p_i(1-p_i)}$ by a factor at most $\sum a_y\sqrt{\lambda_y}<1$. Thus the chance of coordinate $i$ is $|v_i|^2$ in the limit. Positive finite gains cannot eliminate a nonzero component in finite time. The $a_y$ and the menu remain apparatus parameters. The proof assumes random gain reports, not an underlying mechanism for creating them.

## Step 3. How the conclusion can fail

**Only two ports.** Use squared gains $4,1/4$ and any $s>0$. Define
$$
 F_s(p)=\frac{p^s}{p^s+(1-p)^s},\qquad
 \pi_+(p)=\frac{1+(4^s-1)F_s(p)}{1+4^s}.
$$
The other report has the complementary frequency. The physical update multiplies the odds by $\lambda$, so it multiplies the odds of $F_s$ by $\lambda^s$. In that transformed coordinate this is exactly the fair two-gain probe with squared gains $4^s,4^{-s}$. Since $F_s(1-p)=1-F_s(p)$, the other port's report law stays fixed on average. Repeated probes select the first port with probability $F_s(p)$, which can differ from $p$. With three ports the second share need not be $1-p$, breaking the argument. This example concerns the timing and gain comparison alone. Its single-port calibration also differs.

**Silent when faint.** With the extra neutral option choose equal chances of stretching and shrinking with combined probability $\max(0,10p-9)$. Otherwise do nothing. If active, $p>0.9$, and after any gain the other share is at most $(1-p)/(1-3p/4)<0.308$. The other meter is silent before and after. If inactive, the wave stays unchanged. This continuous nonconstant rule passes every comparison and violates (1). A response independent of the state gives another failure if informativeness is removed.

The common amplitude normalization is an assumed operation on the entire state, and the geometric norm has already been chosen. Conditional reweighting can be implemented as inference, whereas a physical wave controller would need a source of work and access to the updated amplitudes. This comparison does not supply a universal action or a spacetime mechanism.
