# A finite-set argument for one turn on an entire time interval

[Reader](turntimes.md) · [Checks](turntimes-check.md) · [Literature and protocol](turntimes-protocol.md)

## Setup

Use [55X](twotimes-proof.md) with a real orthogonal group $U(t)$ and a time window $[0,T]$. In the Frobenius norm write

$$
C_s(t)=U(t)J_sU(t)^\top,\quad
d_s(t)=\|C_s(t)-J_s\|_F,\quad
D_s(t)^2=\sum_i\|[U(t)^\top P_i U(t),J_s]\|_F^2 .
$$

The first two quantities need not be directly measured. The last is fitted solely from powers. The block argument of 55X gives $\min_r\|C_s(t)-J_r\|_F\le D_s(t)$, allowing both overall signs on the right-hand target list. Distinct signed turns are at least $g=2\sqrt2$ apart. Since $U$ is a continuous group of isometries, the distance between $C_s(t)$ and $C_s(v)$ is $d_s(t-v)$ and $d_s$ is even. The maximum port modulation for this input convention is at most $d_s(t)/2$.

## An independently specified convention

Suppose $D_s\le\delta$ on a measurable set $E$ of fraction greater than $3/4$, with $4\delta<g$. For any $h\in[0,T/2]$ the sets $E$ and $E+h$ must intersect by comparing their combined length with $T+h$. Thus $d_s(h)$ is either at most $2\delta$ or at least $g-2\delta$. By continuity from zero it stays in the first range. Taking two equal increments proves

$$
\sup_{|t|\le T}d_s(t)\le4\delta,\qquad
\sup_{|t|\le T} M_s(t)\le2\delta.
$$

Here $M_s$ is the largest amplitude of power variation on the input circles, as in 55X. No spectral ceiling appears.

## Even if the reported convention changes

Suppose some sign succeeds at each time in a set of fraction at least $\beta>0$. There are $N=2^{m-1}$ input choices up to overall sign. For one fixed $s$ the successful set $E$ has fraction $\alpha\ge\beta/N$. Put $b=4\delta N/\beta$. If $b<g/2-\delta$, then

$$
\sup_{|t|\le T}d_s(t)\le b,\qquad
\sup_{|t|\le T}M_s(t)\le b/2.
$$

To prove it, suppose the distance reaches some $R$ strictly between $b$ and $g/2-\delta$. If it goes higher it must do this first. Choose a step $\ell>2\delta$ sufficiently close to $2\delta$ so that $R/\ell>2/\alpha$. By continuity pick nonnegative times $t_j\le T$ at distances $j\ell$, $j=0,\ldots,\lfloor R/\ell\rfloor$. The pairwise distances between these orbit points are strictly greater than $2\delta$ by reverse triangle inequality and strictly smaller than $g-2\delta$ by the triangle inequality.

The translated good sets $E+t_j$ must now be disjoint. An intersection would make $t_j-t_k$ a difference of two good times, whose orbit distance is either at most $2\delta$ or at least $g-2\delta$. But more than $2/\alpha$ disjoint translates of measure $\alpha T$ cannot fit in $[0,2T]$. This proves the claim including the zero-error case by taking any sufficiently small positive step. The constant grows quickly with path count. The proof asserts existence. Reserve fresh data to validate a particular fitted sign.

## Removing assumptions

With $G$ the four-path generator from [55X](twotimes-proof.md), choose $U(t)=\exp(\pi n t G/(2T))$. At times $kT/n$ the positive input turn is transported to itself or its negative. Powers see zero error on every digital tick. Half a tick in, an appropriate input gives a full swing. No finite regular grid replaces coverage in time.

A small fixed real frame tilt $R$ around a generator commuting with $J$ gives $U(t)=R U_0(t) R^\top$ and $\sup_t d(t)\le4\|R-I\|_F$ by orthogonality and the triangle inequality. Multiplying the tilted generator by an arbitrary factor leaves this bound intact while scaling any nonzero generator commutator by the same factor. The accompanying example mixes one coordinate of a rotating plane with one from a stationary plane, so neither sign commutes exactly.

Finally set $T=1$, $U(t)=\exp(\tfrac{\pi}{4}\max(1-|t-1/2|/h,0)G)$, $0<h<1/2$. This drive passes exactly on a fraction at least $1-2h$ and has the full half-time contrast from 55X. It is continuous but not a group. Arbitrary externally programmed drives lie outside the theorem.
