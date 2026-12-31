# A product law for two resolved items measured in the same basis

[Reader](tagcollision.md) · [Checks](tagcollision-check.md) · [Literature and protocol](tagcollision-protocol.md)

### Conditions

Take two known orthogonal unit input directions $a,b$ in $\mathbb C^n$ with $n\ge4$. Each orthonormal basis of rays is an allowed setting. A joint outcome assigns exactly one destination to each of two identifiable items $A,B$, possibly the same ray. Labels are readable locally, including double occupancy. Assume the straight-through basis containing $a,b$ routes both with certainty, and the law at any one or two specified output rays is invariant to the completion. No hidden assignment across different bases is assumed. The assumptions refer to physical distinguishability maintained through the analyzer.

Write $p_v=|\langle a,v\rangle|^2$, $q_v=|\langle b,v\rangle|^2$. Then for every pair of rays in a common basis, **including coincident rays**,
$$
 \Pr(A=v,B=w)=p_v q_w .
$$

### Proof from conditional frames

Each single-item probability is a nonnegative frame function of weight one. [Gleason's theorem](onecalibration-protocol.md) and a unit value on its own input force the two marginal probabilities to be $p_v,q_v$. The positive operator has trace one and eigenvalue one on that ray.

Fix $v$ and let $h_v=\Pr(A=v,B=v)$. On $v^\perp$ the function $w\mapsto\Pr(A=v,B=w)$ has frame sum $p_v-h_v$. Gleason applies again since $n-1\ge3$. Its positive operator is bounded by the compression of $|b\rangle\langle b|$, since the joint event implies $B=w$. This compression has rank at most one. Consequently for $w\perp v$,
$$
 \Pr(A=v,B=w)=c_v q_w,\qquad c_v=(p_v-h_v)/(1-q_v)
$$
if $q_v<1$. If $q_v=1$ then $p_v=0$. The reversed argument gives the same probability as $d_w p_v$ with $d_w=(q_w-h_w)/(1-p_w)$ when $p_w<1$.

For any $v$ with $p_v>0$ outside the input plane, take $w\perp v,a$ with $q_w>0$. It exists by projecting $b$ onto the orthogonal complement of $\operatorname{span}\{a,v\}$. Thus $p_w=h_w=0$, $d_w=q_w$ and $c_v=p_v$. The same reasoning with items exchanged fixes $d_w=q_w$ for $w$ outside the input plane with $q_w>0$. For $v$ inside that plane with $p_v>0$, choose a perpendicular ray $w$ obtained by adding an empty component to the in-plane perpendicular. Then $q_w>0$ and $w$ lies outside the plane, so $c_v=p_v$ by the same joint event. This also fixes $h_v=p_v q_v$. Vanishing marginals give the remaining cases.

Thus even correlations introduced by a common random source cannot modify these joint records without violating a premise. The probability of a collision is $\sum_v p_v q_v$ in each basis. Mixing just the two input rays at transmissivity $p$ gives $2p(1-p)$. Dimensions above two still matter because the proof uses the other allowed settings.

### Three-mode counterexample

For any three outputs put $p=(a_1,a_2,a_3)$, $q=(b_1,b_2,b_3)$ and
$$
 x=\max(0,b_2-a_3,a_1-b_3),\quad
 C=\begin{pmatrix}
 0&x&a_1-x\\
 1-a_3-b_3-x&0&b_3-a_1+x\\
 a_3-b_2+x&b_2-x&0
 \end{pmatrix}.
$$
Order the rays by a fixed rule independent of detector labels. Since both probability vectors sum to one and $a_i+b_i\le1$, each lower bound defining $x$ is at most each of $a_1,b_2,1-a_3-b_3$. Thus $C$ is nonnegative. Its sums are $p,q$, its diagonal vanishes and the local record at ray $i$ has probabilities $a_i,b_i,1-a_i-b_i$ for A alone, B alone or neither. Two fixed rays leave only one possible completion up to phase. All the starting assumptions except dimension hold. A random permutation of three input identities with the prescribed one-item probabilities is another construction by the usual doubly stochastic decomposition, provided the rule for selecting the coupling is fixed for the unordered basis.

### Scope of the conclusion

The [projection determinant result](onecalibration-proof.md) had no resolvable labels and used a different calibration. For identical amounts, a total of one unit does not say which item arrived. For distinguishable tags in standard quantum mechanics take orthogonal internal states, a common spatial unitary that preserves them and detectors reading the tags. The corresponding two-body amplitude has just one nonzero assignment for fixed tag-resolved outputs. Its squared modulus yields the product rule. For two identical photons prepared in different input modes with matched waveforms and no informative tags, quantum mechanics allows complete bunching at a balanced splitter. Neither the tagged product law nor fermionic exclusion describes that source. Thus the theorem tests a way of transporting distinguishable fixed amounts. It does not force photons or matter in general to obey exclusion.
