# Exact memory fraction for all independent equatorial settings

[Reader](trinecut.md) · [Comparison](trinecut-protocol.md) · [Independent checks](trinecut-check.md)

Use the [50A memory model](qubitshare-proof.md), [49C source channel](phaseprice-proof.md), one unknown phase qubit and all ideal equatorial triples. A central decoder knows the three settings only after the cut. The minimum on the maximally mixed input, the minimum worst-case probability and the minimum preset probability of carrying a qubit all equal $15/16$. The [rotated subfamily](allcuts-proof.md) already proves necessity. Below is an explicit attaining construction.

## A uniform lower bound on the scalar part

Write the eight input effects as $E_s=a_s I+b_s\cdot\sigma$ with planar $b_s$ as in [50B](allcuts-proof.md). Then
$$\sum_s (a_s-|b_s|)\ \ge\ \sum_s \frac{a_s^2-|b_s|^2}{2a_s}\ \ge\ \frac1{32}.\tag{1}$$
The first step uses positivity and $a_s\ge1/32$. The second step uses the planarity of the three settings as follows.

For unit analyzer vectors let $x,y,z$ be their scalar products in order $23,31,12$. Set $p=xyz,\ q=x^2+y^2+z^2,\ t=x^2y^2+y^2z^2+z^2x^2$. The Gram determinant gives $q=1+2p$. Put $\epsilon=(s_2s_3,s_3s_1,s_1s_2)$ and define $X=\epsilon\cdot(x,y,z)$ and $Y=\epsilon\cdot(yz,zx,xy)$. Average equally over the four possible $\epsilon$ with product one. By expansion,
$$128a_s=16+8X,\qquad D=128^2(a_s^2-|b_s|^2)=11+56p-4X+8Y.$$
For example $128b_s=10\sum_i s_i n_i+3s_1s_2s_3(xn_1+yn_2+zn_3)$. The vector in parentheses has squared length $q+6p$. These identities also cover repeated or opposite directions.

The product over the four signs is
$$K(u)=\prod_\epsilon (u+X)=(u^2-q)^2+8up-4t.$$
At $u=2$, $K=9+4p+4p^2-4t>0$. Take derivatives of the unconstrained polynomial **before** substituting the Gram identity. The log derivatives $\partial_u/4$ and $(yz\partial_x+zx\partial_y+xy\partial_z)/4$ give
$$E[1/(2+X)]=(6-2p)/K,\quad
E[Y/(2+X)]=(-12p-pq+4t)/K.$$
It follows that
$$32\sum_s\frac{a_s^2-|b_s|^2}{2a_s}=\frac18 E[D/(2+X)]
=1+\frac{6+146p-176p^2+80t}{8K}.$$

By the arithmetic-geometric mean inequality $t\ge3|p|^{4/3}$. For $0\le p\le1$ this is at least $3p^2$, proving positivity of the numerator. For $p<0$ let $u=(-p)^{1/3}$. Then $1-2u^3=q\ge3u^2$, so $u\le1/2$. The numerator is bounded below by
$$6-146u^3+240u^4-176u^6.$$
It decreases to zero on $[0,1/2]$. Its derivative is $-u^2(438-960u+1056u^3)$ and the bracket decreases to 90 there. This proves (1).

## Paying for an earlier measurement

For each effect put $h_s=\min(a_s,2(a_s-|b_s|))$. Then $\sum h_s\ge1/16$. Indeed, if no minimum chooses $a_s$, use (1) doubled. Otherwise the opposite pair $s,-s$ together contribute $2a_s\ge1/16$. This second case matters at the hexagon, where the entire payment comes from two scalar records.

Let $f=1/16$, $H=\sum h_s$, $t_s=\min(1/2,|b_s|/a_s)$ and $n_s=b_s/|b_s|$ (use the zero vector if $b_s=0$). The early branch will simulate
$$A_s=\frac{h_s}{H}(I+t_s n_s\cdot\sigma).$$
These sum to identity by opposite signs. Moreover $fA_s\le E_s$. For $t_s<1/2$ this is proportional subtraction. Otherwise $f h_s/H\le2(a_s-|b_s|)$ controls the small eigenvalue and $f h_s/H\le a_s$ controls the large one. Thus $(E_s-f A_s)/(1-f)$ is a valid measurement on the retained qubit. It is allowed to depend on the entire requested setting triple.

The early measurement has effects $(I+u_k\cdot\sigma)/3$ for three directions $120^\circ$ apart. Save $k$. The later probability of answer $s$ is
$$\frac{h_s}{H}\left(1+2t_s n_s\cdot u_k\right).$$
These probabilities are nonnegative, sum to one by reversal and give $A_s$ because $\sum_k u_k=0$ and $\sum_k u_k u_k^T=3I_2/2$. This is the [known trine radius](trinecut-protocol.md) in action. The overall effects are exactly $E_s$. No estimate by a finite mesh is needed for the theorem.

A single stored qubit with a central decoder suffices because only the final signs are required. This proof does not say that the three separated outputs, the state after a measurement or any temporal waveforms are reproduced.
