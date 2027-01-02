# A quartic difference selects the smoothest mode

[Reader](shortmix.md) · [Sources and claims](shortmix-protocol.md) · [Checks](shortmix-check.md)

## Preparation and reduction

Use the exact [48R mixtures](fullclock-input.csv), balanced collector $Ce_i=(e_i+e_{i+1})/2$, all delay phases zero. Project the observed exit onto a normalized temporal mode $v$ and count both unresolved polarizations there with independent efficiency $\nu$. Unobserved optical inputs are vacuum. Put $T=C^\dagger vv^\dagger C$, $t_i=T_{ii}$. For the number generating functions of the measured output,

$$
G_A(z)-G_B(z)=\frac{\nu^4(z-1)^4}{30} H,\qquad
H=t_2^2[(t_2-t_1-t_3)^2-4t_1t_3].
$$

In detail, apply [48R's signed identity](fullclock-proof.md) to $I+\nu(z-1)T$. Its factors $B-1,X^2,Y^2$ become $\nu(z-1)T_{22},\nu^2(z-1)^2|T_{12}|^2,\nu^2(z-1)^2|T_{23}|^2$. The term $T_{13}$ never enters since no individual polarization in that list occupies both outer input times. Use $|T_{ij}|^2=t_i t_j$ for a single projection. In particular the first three count moments match after every such projection. The coefficient vector $(1,-4,6,-4,1)$ gives absolute differences for a threshold hit, one count and an odd count of $1,4,8$ times $\nu^4|H|/30$. Odd counts achieve the total variation distance. Thus all three objectives select the same shape. Classical coherent input mixtures with conditional Poisson detection give $G(z)=\mathbb E\exp[(z-1)\nu|v^\dagger C\alpha|^2]$ with the squared norm summed over polarizations. The finite-occupation inputs are not in that class.

Put $u=|v_1+v_2|$, $w=|v_3+v_4|$ and $t=|v_2+v_3|^2$. Then

$$256H=t^2[t-(u+w)^2][t-(u-w)^2].$$

## The best two times

At one time alone $H=0$. For times 2 and 3 put $d=2|v_2v_3|\le1$ and relative phase $\phi$. Then $t=1+d\cos\phi$ and $256|H|=t^2(d^2-(t-1)^2)$. At fixed $t$ take $d=1$, giving $t^3(2-t)$, maximized at $t=3/2$. Thus the best phases are $\pm\pi/3$ at equal magnitudes and $|H|=27/4096$.

Check the other supports up to reflection. The pair $(1,4)$ gives zero. For $(1,3)$ put $s=|v_3|^2$. The expression $256|H|$ is $s^2(1-s)|1-5s|\le16/27$. For $(1,2)$ let $a=|v_1|, b=|v_2|$. Then $256|H|\le(a^2b^2+2ab^3)^2\le(1/4+3\sqrt3/8)^2<27/16$. These include degenerate endpoints.

## Arbitrary four-time shape

Let $S=|v_2|^2+|v_3|^2$. Then $0\le t\le2S\le2$, $u+w\le\sqrt{2S}+\sqrt{2-2S}$ and $u+w\ge\sqrt t-\sqrt{2-2S}$. The last inequality uses the triangle inequality on the two inner amplitudes.

* For $H\le0$, bound $256|H|$ by $t^3[(u+w)^2-t]$. On $t\le1$ this is at most $t^3(4-t)\le3$. For $t\ge1$ the upper bound on $u+w$ decreases with $S\ge t/2$. This gives
$$F(t)=t^3[2-t+2\sqrt{t(2-t)}].$$
Equality is available at every such $t$ by setting $v=(r,1,1,r)/\sqrt{2(1+r^2)}$ with $r=\sqrt{2/t-1}$.
* For $H>0$ and $t\le(u-w)^2$ use $u^2,w^2\le2$ and $256H\le t^2(2-t)^2\le1$. If $t\ge(u+w)^2$ then $256H\le t^4$ for $t\le1$. Above one use $u+w\ge\sqrt t-\sqrt{2-t}$, giving $256H\le t^3[t-2+2\sqrt{t(2-t)}]\le F(t)$.

On the equality family $|H|=r(r+2)/[16(1+r^2)^4]$. Its derivative has the sign of $-(3r+1)(r^2+2r-1)$ on $0\le r\le1$. Hence $r=\sqrt2-1$ maximizes it, with $256|H|>3$. This is precisely the normalized image under $C$ of $(1,\sqrt2,1)/2$, the [least-loss input](collectone-proof.md). A sign change or conjugation of the full wave does not alter this observation. The argument concerns the best single-mode count for the specified pair. It gives no rule for selecting an individual detector outcome.
