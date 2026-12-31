# A sharp bound for independent discrete phases on a chain

[Reader](freshphase.md) · [Checks](freshphase-check.md) · [Literature and protocol](freshphase-protocol.md)

There are $r+1$ independent uniform ticks $x_i$ in $\mathbb Z_K$, $K$ even and at least four. Put $\delta=2\pi/K$. A real final report $|Y|\le1$ scores

$$
S=E[Y\cos(\delta\sum_i x_i-\phi)].
$$

At link $i$ the outgoing message takes at most $d_i\ge1$ values. At each station only the incoming message, current tick, local randomness and pre-shared randomness independent of every tick are available. Rules can differ arbitrarily. Never drop an outcome. This is a directed chain, with no other signal or returning messages.

Define $a=\lfloor K/d\rfloor$, $b=K-ad$ and

$$
A_K(d)=\frac{(d-b)\sin(\pi a/K)+b\sin(\pi(a+1)/K)}{K\sin(\pi/K)},
\qquad H_K=\frac2{K\sin(\pi/K)}.
$$

**Claim.** For every reference, $|S|\le H_K\prod_{i=1}^r A_K(d_i)$. If every $d_i$ divides $K$, the bound is attained for

$$
\phi=\frac{\pi}{K}\left(\sum_{i=1}^r(K/d_i-1)+K/2-1\right)\pmod{2\pi}.
$$

## Proof

Condition on all random coins. At one incoming label a deterministic rule partitions the $K$ roots of unity into at most $d$ sets. For a set of size $m$, the length of its vector sum is at most $\sin(\pi m/K)/\sin(\pi/K)$. Project on its sum direction. The $m$ largest projections are consecutive up to ties, and a geometric sum gives this length. Empty or full sets have sum zero. By concavity of sine on $[0,\pi]$, shifting one element from a larger size to a smaller one never hurts this bound when the sizes differ by at least two. Thus the sum of lengths divided by $K$ is at most $A_K(d)$, also valid with empty labels. For the final real reader maximize the linear projection at signs $\pm1$. The two signed groups have opposite vector sums, giving at most $H_K$.

More explicitly, for a deterministic station matrix $P_i(x)$ mapping incoming to outgoing labels, the maximum absolute row sum of $F_i=K^{-1}\sum_x e^{i\delta x}P_i(x)$ is bounded by $A_K(d_i)$. The initial row has one input. The terminal Fourier column has sup norm at most $H_K$. Independence factors $E[Y e^{i\delta\sum x_i}]$ into the product of these matrices and the terminal column. Take norms, average back over coins and project on the chosen direction. This step does not assume the same matrix twice.

**Attainment.** Let $L_i=K/d_i$. Start with $s=0$. Replace $t_i=(x_i+s)\bmod K$ by $s=L_i\lfloor t_i/L_i\rfloor$ and send its index. The discarded remainders $u_i=t_i\bmod L_i$ are mutually independent uniforms on $0,\ldots,L_i-1$, since the next fresh tick is uniform even conditional on the past. The final $t_{r+1}$ is uniform and independent of every discarded remainder. The true sum equals $t_{r+1}+\sum u_i\bmod K$. Report $+1$ on the first half of the final dial and $-1$ on the rest. Each remainder contributes its geometric average with magnitude $A_K(d_i)$ and argument $\pi(L_i-1)/K$. The signed final average contributes magnitude $H_K$ at angle $\pi(K/2-1)/K$. The reference aligns the product. This also handles unlike alphabet sizes, with a zero score if any $d_i=1$.

## Where the conclusion changes

* If $d_i\ge K$ throughout, exact modular addition is possible. Reporting the desired cosine matches every wave mean. The sign strategy can improve the one score at its aligned reference. If a link size does not divide $K$, balanced groups can have different center offsets. The row norm is still bounded but the directions need not align. An [exhaustive counterexample](freshphase-check.md) prevents a claim of unconditional sharpness.
* With independent continuous uniform phases each factor is $d\sin(\pi/d)/\pi$ and the terminal factor $2/\pi$. For any measurable arc subset of given measure the same projection argument takes the interval with largest cosine. Equal cells attain the product by the remainder argument, now with continuous remainders. A constant offset aligns any reference. Two labels give exactly [Trojek et al.'s task B](freshphase-protocol.md) after normalization. For equal large $d$ the log loss per link is $\pi^2/(6d^2)+O(d^{-4})$ by the Taylor series. Maintaining any fixed positive fraction below one of the limiting terminal score costs order $\sqrt r$ labels. This scaling concerns independently randomized increments. The [fixed delay](delaypolygon.md) covers a different control range.
* With a wave, the paths end with relative phase $\delta\sum x_i-\phi$. The difference of the squared moduli of $(1\pm e^{i(\delta\sum x_i-\phi)})/2$ is its cosine. Averaging the squared cosine gives $1/2$ because the second harmonic vanishes. This describes normalized field energy and, with the ordinary probability rule, a path qubit. The proof of a memory cost supplies no probability rule or action quantum.
