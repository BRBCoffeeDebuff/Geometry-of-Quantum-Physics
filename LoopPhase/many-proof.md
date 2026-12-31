# 29P · Which distinctions can survive repeated independent recording?

[Physical picture](many.md) · [Sources and assumptions](many-protocol.md) · [Checks](many.py)

## Setup and a failed extension

Use n orthogonal arrival slots with a uniform prior for the named trials. The graph of tested pairs has distinct endpoints and positive weights $w_e$ summing to one. On separate interleaved trials a balanced probe on pair $e=(u,v)$ has relative phase chosen uniformly among the four quarter turns. Recombine at that phase. The bright minus dark probability $c_e$ includes every launch in the denominator. Require $\sum w_e c_e\ge C$, $0\le C\le1$. Misrouting, vacuum and other outputs score zero contrast. Assume a fixed quantum channel, no hidden preparation tag, and k compatible reports on the rest of the apparatus, with missing reports completed as in [29N](witness-proof.md). Each is a single guess of the named input. All probabilities, overlaps and scores are dimensionless.

Let $p_{ji}$ be reader j's distribution at input i. Assume the joint table factors over j given i. Put

$$
P_j=\frac1n\sum_i p_{ji}(i),\quad P=\frac1k\sum_j P_j,\quad
r_{je}=\sum_a\sqrt{p_{ju}(a)p_{jv}(a)},\quad z_e=\prod_j r_{je}.
$$

Apply [29N §1](witness-proof.md) to the entire tuple of answers. Its square-root overlap factors, giving $c_e\le z_e$ on every edge. Conversely the isometry taking i to the retained i and a tensor product of vectors with entries $\sqrt{p_{ji}(a)}$ achieves all $c_e=z_e$. Thus the optimization needs only the classical tables. If desired, multiply all contrasts by the same factor in $[0,1]$ by sometimes tagging i in an extra unread register. This leaves the reports unchanged.

On the uniformly tested cycle, k identical translated readers of affinity $C^{1/k}$ attain $f_n(C^{1/k})$ in the notation of [29O](independent-proof.md). For two readers that solution is optimal. **It fails at three.** Set $n=8,C=1/8$. Their common affinity would be 1/2. The trial value $x=1/2$ in [29M's resolvent](arrival-proof.md) gives

$$
f_8(1/2)\le\frac{3}{32}\sum_{m=0}^7\frac1{1/2+\sin^2(\pi m/8)}
=\frac{97}{112}<\frac78.
$$

Instead give every observer 0 for 0 and 1, and the correct label elsewhere. Exactly one edge retains unit contrast and seven inputs are guessed correctly. Conditional point masses factor even when they agree. The [smaller sizes](many-counter.csv) show this particular competitor loses at 3–6 slots and wins at 7. There is no claim that either competitor is optimal at finite k.

## Forest inequality

For any cycle-free set of edges F, write $d_{je}=\frac12\|p_{ju}-p_{jv}\|_1$. Then

$$
nP_j\le n-|F|+\sum_{e\in F}d_{je}.
$$

Root each tree, including isolated vertices. For a fixed answer a the maximum of $p_{ji}(a)$ within a tree is bounded by its value at the root plus the positive increases across all oriented edges from parents to children. This follows by taking the path to the maximizer. The success sum in that tree is bounded by the sum over a of these maxima. The root contributes one and each edge contributes total variation. A forest has $n-|F|$ roots. This is the tree argument related to [Hunter](many-protocol.md).

Cauchy–Schwarz on the sum and difference of square roots gives $d_{je}\le\sqrt{1-r_{je}^2}$. By concavity of the square root and the arithmetic-geometric mean inequality,

$$
\frac1k\sum_j d_{je}\le\sqrt{1-\frac1k\sum_j r_{je}^2}
\le g_k(z_e),\qquad g_k(z)=\sqrt{1-z^{2/k}}.
$$

In particular a known positive lower bound on $c_e$ suffices on an edge. Unit contrast forces equality of the two corresponding report distributions.

## Fixed graph theorem

For a partition $\pi$ of all slots let $W(\pi)$ be the total weight of edges inside the groups. Define

$$
r=\max_{W(\pi)\ge C}|\pi|,\qquad
H=\max_{|\pi|>r}W(\pi),\qquad
\tau=\frac{C-H}{1-H}.
$$

Use the last two expressions only when $r<n$. Then $H<C$ by finiteness, so $0<\tau\le1$. If $P^*_k$ denotes either the largest mean success or the largest minimum individual success,

$$
\boxed{\frac rn\le P^*_k\le\frac rn+
\left(1-\frac rn\right)g_k(\tau),\qquad
\lim_{k\to\infty}P^*_k=\frac rn.}
$$

For the lower bound choose a maximizing partition and let each observer report one fixed representative of each group. The overlap is one inside and zero across groups. Each observer gets exactly r of n right. For the upper bound keep all edges with $z_e\ge\tau$. If their graph had more than r components, interior weight would be at most H. All edges between components have $z_e<\tau$. Their total weight is positive. Hence $\sum w_e z_e < H+(1-H)\tau=C$, a contradiction. There is a forest of $n-r$ kept edges. Use the two inequalities above and monotonicity of $g_k$ to bound the mean, hence the minimum. Finally $g_k(\tau)\to0$ for fixed $\tau>0$.

At $C=0$ report every time perfectly. At $C=1$ the connected components of the entire graph are the groups for every k. Unmeasured comparisons impose no extra edge requirement. The optimization is over designs for each k. A particular apparatus need not approach the optimum. Copying an already noisy common label permits [29M's single-reader curve](arrival.md) at every k without conditional independence.

On the cycle with $n\ge3$, a partition into $r\ge2$ groups keeps at most $n-r$ edges because its internal edges form a forest. Contiguous groups attain the bound. One group keeps all n. Thus for $C>0$,

$$
s=\min(n-1,\lceil nC\rceil),\quad r=n-s,\quad H=(s-1)/n,
\quad \tau=\frac{nC-s+1}{n-s+1}.
$$

Use the ceiling including exact integers. A lower confidence bound on mean contrast gives a conservative requirement. The step changes in the limit need not occur at finite k. The convergence estimate deteriorates just above thresholds. No continuum limit in n has been taken.

## A sharp first correction on parts of the cycle

Take $n\ge4$, $1\le s\le\lfloor n/2\rfloor$, $0\le\delta=s-nC\le1/4$ and $a=1-\delta/s$. Choose s disjoint neighboring pairs. Each reader distinguishes the two members of each pair with symmetric binary success $(1+g_k(a))/2$ and perfectly names unpaired times. Draw the answers independently given the time. Distinct groups have disjoint supports and each paired edge has $z_e=a$. This gives

$$
P^*_k\ge 1-s/n+(s/n)g_k(a).
$$

For $k\ge3$ put $t=(1-1/(s+1)^2)^{k/2}$. Assume $1-\delta-(n-s)t\ge .67$, eventually true at fixed n and s. If at least $s+1$ edges have $z_e\ge t$, choose that many. They form a forest since $s+1<n$. Its bound gives $P\le1-s/n$ because $g_k(t)=1/(s+1)$. Otherwise the top s products sum to at least $nC-(n-s)t$. Each of these s products is at least $1-\delta-(n-s)t$, since the other $s-1$ are at most one.

On $[.67,1]$ the function $g_k$ is concave. Indeed for $b=2/k$ its second derivative in the interior is

$$
\frac{b z^{b-2}[2(1-b)-(2-b)z^b]}{4(1-z^b)^{3/2}}.
$$

Here $z^b\ge e^{-b/2}\ge1-b/2\ge 2(1-b)/(2-b)$. Continuity includes one. Bounding just the average argument by .67 would be insufficient. Apply Jensen on the s chosen edges and use monotonicity to get

$$
P^*_k\le 1-s/n+(s/n)g_k\big(a-(n-s)t/s\big).
$$

For $\delta>0$ both bounds yield
$\sqrt{k}(P^*_k-1+s/n)\to(s/n)\sqrt{-2\log a}$
by expanding the exponential at fixed a. For $\delta=0$ the excess is exponentially small since $g_k(1-u)\le\sqrt u$ for $k\ge2$. The [finite checks](many-sharp.csv) leave the refined column empty when the stated sufficient conditions fail. Floating-point coincidence at large k is no proof of finite equality.

These are conditional consequences of standard coherent evolution and classical decision theory. No path, energy scale or probability rule was derived from the combinatorics.
