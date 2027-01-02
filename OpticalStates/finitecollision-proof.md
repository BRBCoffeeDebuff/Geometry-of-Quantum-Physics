# Five calibrated settings and a finite alternative using straight-through alignment alone

[Reader](finitecollision.md) · [Checks](finitecollision-check.md) · [Literature and protocol](finitecollision-protocol.md)

### A comparison using only measured events

Take the [57V model](tagcollision-proof.md) on four modes, now only for the listed settings. Each run has one A and one B, possibly at the same output. Denote the probability of any collision in setting $L$ by $K_L$. One-tag and ordered pair probabilities referring to unchanged rays agree between the indicated settings. The conclusion will include an error allowance.

Use real orthonormal coordinates $a,b,e,h$ where $a,b$ are the input rays. Put $q=(3-2\sqrt2)^2$, $p=(1-q)/2$ and
$$
 w=\sqrt p\,a+\sqrt q\, b+\sqrt p\,e,\qquad
 x=\frac{a-\sqrt p\,w}{\sqrt{1-p}},\qquad
 y=\frac{\sqrt q\,a-\sqrt p\,b}{\sqrt{p+q}} .
$$
In $w^\perp$, $x\cdot y=1/3$. Write $u=(x+y)/\|x+y\|$, $v=(x-y)/\|x-y\|$ and let $z$ complete them in $w^\perp$. For signs $\sigma=\pm1$ define rays by normalizing the following directions,
$$
 r_\sigma\sim -u+\sqrt2 v+\sigma z,\quad
 s_\sigma\sim u+\sqrt2 v-\sigma z,\quad
 t_\sigma\sim u+\sigma z .
$$
Each triple is orthonormal after normalization. Also $r_\sigma\perp x$ so $r_\sigma\perp a$, $s_\sigma\perp y$, and $t_+\perp t_-$. This is the [Clifton geometry](finitecollision-protocol.md#follow-up-during-construction) in a conditional space, with the following physical settings. A dot means the remaining orthogonal ray.

| Name | Outputs |
|---|---|
| $C_\sigma$ | $w,r_\sigma,s_\sigma,t_\sigma$ |
| $D_\sigma$ | $w,s_\sigma,y,\cdot$ |
| $E$ | $w,t_+,t_-,\cdot$ |

Write $g_L=\Pr_L(B=w,A\ne w)$, $f_L(v')=\Pr_L(B=w,A=v')$ on other rays in that setting. Define $R_\sigma=\Pr_{C_\sigma}(A=r_\sigma)$, $m_\sigma=E_{D_\sigma}[\text{number of tags at }y]$, $Q=\Pr_E(B=w)$. No intensity law is needed for the next inequality.

Suppose every comparison of $g$, a specified $f$, or double occupancy of $w$ across the relevant shared settings differs by at most $\epsilon$. These are actual one- and two-detector event probabilities. In $D_\sigma$ the event counted by $f(s_\sigma)$ leaves $y$ empty. Thus in $C_\sigma$
$$
 g_{C_\sigma}-f_{C_\sigma}(t_\sigma)
 \le R_\sigma+\Pr_{D_\sigma}(y\ {\rm empty})+\epsilon .
$$
Moving both left terms to $E$ costs at most $2\epsilon$. Summing the two inequalities and using $\sum_\sigma f_E(t_\sigma)\le g_E$ gives
$$
 g_E\le\sum_\sigma[R_\sigma+\Pr_{D_\sigma}(y\ {\rm empty})]+6\epsilon .
$$
Add the chance of a double at $w$ in $E$, bounded by the double at $w$ in $D_+$ plus $\epsilon$. In $D_\sigma$ the probability of an empty $y$ is $1-m_\sigma$ plus its double probability. The two possible doubles at $w$ and $y$ are disjoint. Therefore
$$
 \boxed{Q-\sum_{\sigma=\pm1}(R_\sigma+1-m_\sigma+K_{D_\sigma})\le7\epsilon .}
$$
At calibrated individual tag rates $|\langle a,v'\rangle|^2,|\langle b,v'\rangle|^2$ we have $Q=q$, $R_\sigma=0$, $m_\sigma=1$. Exact consistency forces $\max K_{D_\sigma}\ge q/2=0.0147186257\ldots$. No division by a rare event entered this proof. Linear optimization finds this bound attainable to numerical precision on the five settings. No smaller-set optimality is asserted.

### Removing all but the initial alignment

We give a larger alternative with exact consistency and no one-tag intensity assumption. The [full list](finitecollision-frames.csv) has 223 bases, including straight-through and the real four-mode Hadamard basis whose rows are the four signed combinations in the [generator](finitecollision.py). Assume straight-through alignment with certainty. Denote the largest probability of a collision anywhere by $K$. Each of the four Hadamard rays $w$ has components of magnitude $1/2$. In $w^\perp$ let $x$ be normalized projection of $a$ and $y$ the input-plane ray perpendicular to $w$, choosing signs with $x\cdot y=\sqrt{2/3}$. Only two distinct $y$ rays occur, perpendicular to one another. Write $g=\Pr(B=w,A\ne w)$, independent of the listed completion containing $w$.

The mass $f(r)$ at a ray $r\perp w,x$ is zero when a separate setting containing $a,r$ is included. Indeed A goes to $a$ there with certainty. For $s\perp w,y$, include a setting containing $w,s,y$. As before $f(s)$ is bounded by the probability that $y$ is empty. In the setting $(y,y',e,h)$, with $y'$ the other input-plane ray, neither empty input direction ever gets a tag by alignment. Thus this vacancy probability is exactly the collision probability at $y'$, denoted by $k_{y'}$.

Here is the iteration explicitly. At each step use the current axes $x,y$ at inner product $c>0$. Take $u,v,z$ as above and put $f_0=\sqrt{(1+c)/2}$, $g_0=\sqrt{(1-c)/2}$. For each sign normalize
$$
 r_\sigma\sim -g_0 u+f_0 v+\sigma k z,\qquad
 s_\sigma\sim g_0 u+f_0 v-\sigma m z,\qquad
 t_\sigma\sim\frac{k+m}{2g_0}u+\frac{m-k}{2 f_0}v+\sigma z ,
$$
where $km=c$. They are mutually perpendicular with $r_\sigma\perp x$, $s_\sigma\perp y$. If $c>1/3$ choose $k=m=\sqrt c$. Replace the axes by $t_+,t_-$ with new inner product $(3c-1)/(1+c)$. The parameter $(1+c)/(1-c)$ decreases by exactly one. If $0<c\le1/3$, choose $k=\sqrt c\exp(\xi)$ and $m=\sqrt c\exp(-\xi)$ so the squared norm of the first two components of the unnormalized $t$ is one. This norm squared is
$$
 l+(l+2c/(1+c))\sinh^2\xi,\qquad l=2c/(1-c)\le1 .
$$
Thus the final two rays are orthogonal. Starting at $\sqrt{2/3}$ takes nine steps including this last one.

In a triple setting $w,r,s,t$, $g-f(t)=f(r)+f(s)$. Initially each of the two new deficits is at most $k_{y'}$ by the previous comparisons. Later include settings containing $w,r,x$ and $w,s,y$ to bound the new terms by the preceding two deficits. Thus the largest deficit at most doubles per further step. At the end include $w,t_+,t_-$ in one setting. Their two $f$ values sum to at most $g$, implying $g\le 2^9 k_{y'}$. No hidden common assignment was used. Two Hadamard rays use each $y'$. Summing over $w$ gives
$$
 1-K\le 1-K_{\rm Hadamard}=\sum_w g(w)\le 1024(k_{y_1}+k_{y_2})\le1024 K .
$$
Hence **$K\ge1/1025$**. The program enumerates four chains of 55 bases, the two initial bases and one shared input-plane setting. This proof uses exact alignment and exact comparisons. Its repeated error amplification makes the five-setting design preferable for finite precision.
