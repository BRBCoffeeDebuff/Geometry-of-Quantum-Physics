# A joint source, response and channel bound

[Reader](onecurve.md) · [Checks](onecurve-check.md) · [Literature and protocol](onecurve-protocol.md)

## Scope

Prepare an arbitrary fixed one-mode state, independently randomize its common phase (or use a number mixture), then choose the route independently. Write $p=p_1$ for its one-photon weight. Additional input ports are vacuum. Use [56J's isotropic splitter and product click effects](threereaders-proof.md) in the source route and [56G's balanced split, protected reference, signal channel and recombination](splitbit-proof.md) in the transfer route. Both final marginals and all source readers have the **same fixed** effect $f(N)$ with $0\le f(j)\le1$. No correlated changes with input, path or setting. The final marginals suffice even without independence of the two final bits. Assume a fixed trace-preserving completely positive signal channel, which may lose light or supply it, with no access to the reference or a tag from the source.

Let $F$ be the probability of the symmetric single-excitation state immediately before recombination **for a one-photon input**. This is the Choi overlap of the signal channel with ideal transfer on the vacuum and one-photon subspace, with the bypass basis exchanged. It is neither the average over the actual input mixture nor a probability conditional on a final click. If $e=E[(C-1)^2]<1/10$, then

$$
 p\ge1-7e,\qquad f(1)\ge1-e,\qquad 2f(0)+2f(0)^2\le e ,
$$

$$
 F\ge\max\left(0,\ 1-\frac{1-B+D}{(1-\sqrt3/2)(1-7e)},\
 1-\frac{2(1-B+256D)}{1-7e}\right).
$$

All quantities are dimensionless. Only the coefficient seven in the source inequality is claimed optimal in the small-error regime.

## A single response improves the source bound

Write $e_n$ for the conditional error at number $n$. By [56J](threereaders-proof.md) every $e_n$ with $n\ne1$ is at least $1/10$. Thus $p>0$ and $e_1\le e$. With $h=f(0)$ and $\eta=f(1)$, expansion gives

$$
e_1=1-\eta+(4\eta-2)h+2h^2 .
$$

For $h\ge1/4$ the minimum over $\eta$ occurs at zero, yielding at least $1/2$. For $h<1/4$ the minimum occurs at one, giving $2h+2h^2$. Hence $h<0.05$. Also $\eta>1/2$ since $1-\eta-2h\le e_1$. Consequently $1-\eta\le e_1$ and $\eta>0.9$.

We now show $e_n\ge1/7$ for all $n\ne1$ with this response. Retain $T,m,\ell,\epsilon,S_j,q,u,L=T e_n$ from [56J's triangular sum](threereaders-proof.md). For clarity $N=n+1$, $m=\lceil N/2\rceil$, $\ell=N-m$, $T=N(N+1)/2=m(2m+\epsilon)$, $S_j=\sum_{i<j} f(i)$, $q=S_m$, $u=\min(q,(m-q)/3)$. The vacuum and two-photon floors are $5/8$ and $1/4$. At three, $q=h+\eta>0.9$, so the earlier bound gives $L\ge7-9q+6q^2\ge29/8>10/7$.

For $m\ge3$ keep one term that the estimate in 56J weakened. At $j=2$ its lower estimate $3(u-(m-2))_+$ vanishes since $u\le m/4$. Its actual value is $\min(2-S_2,3S_2)>0.95$ since $0.9<S_2<1.05$. The outer factor three gives a gain greater than 2.85 **before division by $T$**. This absorbs both possible deficits. For $q\le m/4$ the old lower bound was $T/7-27/56$. For larger $q$ the deficit from $T/7$ is at most

$$
\frac{(-18m^2+72m)/7+9/4}{26}<0.39
$$

by taking the worse sign $\epsilon=-1$ and $m\ge3$. This restores the continuous coefficient uniformly over the entire discrete tail.

Thus $e\ge p e_1+(1-p)/7$. In particular $p\ge1-7e$. To approach equality, mix number one with a large number $n$, set $f(1)=1$ and otherwise use the threshold $j>3n/7$. For the large component the fraction of allocations with any index equal to one is $O(1/n)$. The remaining lattice average converges by Riemann integration to [56K's $1/7$](continuousports-proof.md), with threshold boundaries of zero area. The number-one error vanishes. Using a fixed small contaminating weight proves sharpness. At $e=1/10$ itself the old three-photon example permits $p=0$.

## Two ways to bound transfer

Phase averaging gives a convex mixture of input number experiments. For either $\lambda=1$ or $256$, each input component has $1-B_n+\lambda D_n\ge0$. Thus it suffices to lower-bound the number-one deficit and multiply by $p$.

**Equal weights.** On that input the reference has occupation zero or one. In total output number $k\ge2$ the compressed difference effect has zero diagonal and off-diagonal entry

$$
  \sum_{j=0}^k 2^{-k}{k\choose j}\frac{k-2j}{\sqrt{k}}[f(k-j)-f(j)].
$$

Its absolute value is bounded by the [ideal sign response](splitbit-proof.md), the normalized mean absolute displacement of a fair walk. Even terms at $2l$ are smaller than the following odd terms. At $2l+1$ the value is $\sqrt{2l+1}{2l\choose l}/4^l$. The consecutive odd ratio is $\sqrt{(2l+1)(2l+3)}/(2l+2)<1$. The maximum beyond one is therefore $\sqrt3/2$. In number zero the difference vanishes. In number one the target and its orthogonal complement have values $\eta-h$ and $h-\eta$. This yields $B_1-D_1\le F+(\sqrt3/2)(1-F)$ and the first transfer bound.

**Heavy penalty.** In number zero the score $B_1-256D_1$ on that block is $-255h$. In number one the eigenvalues are $\eta-256h\le1$ on the target and $h-256\eta\le0$ on its complement. On each higher block first put $h=0$, leaving $\eta>0.9$. [56I's validated inequality](freeclick-proof.md) gives an upper bound $\eta/2$. Restoring $h$ adds at most $h$ to the bright probability and cannot decrease the dark probability. Hence

$$
1-B+256D\ge p(1-F)(1/2-h).
$$

Finally $p(1-2h)\ge p-p e_1\ge p+(1-p)/7-e\ge1-7e$. This proves the second bound without separately calibrating either vacuum or one-photon response.
