# The exact guarantee for one phase throughout a pulse

[Reader](manyalarm.md) · [Screen and protocol](manyalarm-protocol.md) · [Checks](manyalarm-check.md)

## Statement

Retain [48L's one output](pairalarm-proof.md), with one common phase throughout each pulse, chosen independently of the input. The observer specifies a phase distribution $\nu$ and the source may use any finite duration and any state supported on at least $k$ incident photons. Count the full time aperture. For every $k\ge2$ the best uniform lower bound on collecting at least $k$ is

$$
B_k=\frac{2}{4^k}.
$$

This is a maximum over phase laws of an infimum over lengths and preparations. It is **not** the exact optimum at a prescribed finite size. A law attains it precisely if its first $k$ circular moments vanish. The smallest optimal design is the equally weighted regular $(k+1)$-gon, up to rotation. In fact, $k$ or fewer settings have zero uniform guarantee. Arbitrary internal labels with identical optics are allowed. For identical independent efficiency $\eta$ multiply the bound by $\eta^k$.

## Lower bound

It suffices to require $k$ specified factors to reach the counted port, by the positive event inclusion in [48L](pairalarm-proof.md). Use the bilateral time shift $D$ and embed each finite pulse in the full integer axis with zero padding. The wave at that port is produced by $C_\phi=(I+e^{i\phi}D)/2$. For a unit $k$-particle wave $\Psi$, write
$$
C_\phi^{\otimes k}\Psi=2^{-k}\sum_{r=0}^k e^{ir\phi} A_r\Psi,
$$
where $A_r$ sums all ways to delay exactly $r$ factors. If the moments vanish, averaging the norm squared leaves $4^{-k}\sum_r\|A_r\Psi\|^2$. Both $A_0$ and $A_k$ preserve norm. Keeping those two terms suffices. This uses temporal amplitudes with possible entanglement, no assignment of classical particle histories.

## Upper bound

Put one photon in each of $k$ disjoint packets separated by a vacant tick so the outputs also have disjoint supports. In each packet use a sine envelope of $w$ slots, with phase increment $\pi+\theta_l$ per slot. Its transmission is
$$
p_l(\phi)=\tfrac12[1-\gamma\cos(\phi-\theta_l)],\qquad
\gamma=\cos(\pi/(w+1)).
$$
This follows from the adjacent overlap in [48K](collectone-proof.md). The all-collected probability is the product by orthogonality of the output blocks. As $w$ grows the product tends uniformly to
$$
4^{-k}\left|\prod_{l=1}^k (1-e^{i(\phi-\theta_l)})\right|^2 .
$$
The error is at most $k(1-\gamma)/2$ by telescoping. For evenly spaced $\theta_l$ beginning at $\beta$ the polynomial becomes $1-e^{ik(\phi-\beta)}$ by the [known optical identity](manyalarm-protocol.md). Pick $\beta$ to make its mean square at most two. This proves sharpness, and any nonzero $k$th moment would make the bound strictly smaller. For $k$ or fewer known phase settings choose one packet with its zero at each of them instead. The alarm tends to zero at every setting. A guarantee based only on a fixed small set of phases cannot survive all input orders.

## Necessity of all the other moments

If a law is optimal, its $k$th moment vanishes and every common rotation $\beta$ of the regular packet set reaches the same limiting value $B_k$. Change one factor from $1-z$ to $1-e^{i\delta}z$ with $z=e^{i(\phi-\beta)}$. The other factors multiply to $1+z+\cdots+z^{k-1}$. The derivative of the modulus squared at $\delta=0$ is
$$
4\sum_{r=1}^{k-1}\sin(r(\phi-\beta))+2\sin(k(\phi-\beta)).
$$
At a minimum its average must vanish for every $\beta$. Fourier orthogonality forces all the lower moments to vanish. The functions $1,e^{i\phi},\ldots,e^{ik\phi}$ are therefore orthonormal. A discrete design needs at least $k+1$ points, and with equality the weighted evaluation matrix is square unitary. Its rows have equal norms and its distinct phase ratios are nontrivial $(k+1)$th roots of unity. This gives the stated unique minimum design.

## What remains

For the regular packet set at finite $w$, put $r=\gamma/(1+\sqrt{1-\gamma^2})$. Then $p_l=|1-r e^{i(\phi-\theta_l)}|^2/[2(1+r^2)]$. Under any optimal law their mean product equals $(1+r^{2k})/[2(1+r^2)]^k$. This is a finite **upper** example, with no assertion that it is the worst finite input. Success at larger $k$ detects optical number sectors supplied by the model. It gives no origin for that number spectrum.
