# Sharp source energy and the exact price of vacuum

[Reader](solelight.md) · [Checks](solelight-check.md) · [Literature and protocol](solelight-protocol.md)

The input is a degenerate $d$-level system, $d\ge2$, a nondegenerate energy store at level $L$, and $m$ bosonic modes of frequency $\omega$ in the vacuum. Energy steps are $\hbar\omega$. The input system ends in a fixed blank. There are no other systems in the encoder. The receiver can apply any channel to the light, without the store. We ask for quantum recovery. A classical record is treated separately.

### Decomposition and exact answer

Energy conservation gives the isometry

$$
|\psi\rangle\longmapsto\sum_{n=0}^L |L-n\rangle_B A_n|\psi\rangle,\qquad
A_n:\mathbb C^d\to\mathcal H_n,\quad \sum_n P_n=I,\quad P_n=A_n^\dagger A_n ,
$$

with the common blank suppressed. The optical $n$-photon subspace has dimension $r_n=\binom{n+m-1}{n}$. Conversely every such isometry extends to a unitary within the initial total-energy subspace by completing bases. Existence requires $\sum_{n=0}^L r_n\ge d$. Tracing out the battery makes the light block diagonal in $n$, even if the receiver can use a clock.

The [quantum correction condition](solelight-protocol.md) reduces to $P_n=p_n I$, since different photon sectors are orthogonal. Equivalently, perfect recovery requires all battery probabilities to be independent of the input. Conversely one can read the sector without resolving the logical state and invert the isometry $A_n/\sqrt{p_n}$ there. Each occupied sector therefore needs $r_n\ge d$. The vacuum has dimension one. One mode alone has dimension one at every number. With sufficient battery energy the cheapest sector is

$$
n_*=\min\{n:r_n\ge d\}.
$$

Equality in the mean cost $\hbar E[n]\ge\hbar n_*$ forces this number on every run. This uses a definite quantized spectrum, equal frequencies and a minimization premise. For a qubit and two modes $n_*=1$. For four logical levels in two modes $n_*=3$, while four modes need only one photon. The mode count is a physical resource. There is no inference from alphabet size to a universal step. In particular a handle reporting a classical history need not preserve superpositions of histories.

If the final battery must additionally be pure, only one sector can occur for a sharp initial energy, since its reduced state is diagonal. Without this extra premise it can be mixed and still reveal no logical information. A classical binary label can be communicated by vacuum or a pulse with different battery readings, so the battery then has a copy. Imposing identical battery statistics even for classical alternatives would exclude that particular strategy.

### Approximate recovery

Let $p=\operatorname{tr}P_0/d$ be the vacuum probability on the maximally mixed input. Let $F$ be the overlap of a decoded output and untouched reference with their initial maximally entangled state. Use the squared fidelity convention. For this encoder the optimal value is

$$
F_{\max}=\frac1{d^2}\sum_n(\operatorname{tr}\sqrt{P_n})^2.
$$

This is the rectangular, directly flagged version of [Gregoratti and Werner, Proposition 4](solelight-protocol.md). To check it, in a sector write $A=\sum_i s_i|u_i\rangle\langle v_i|$. Decoder Kraus operators $R_k$ contribute $\sum_k|\operatorname{tr}(R_k A)|^2/d^2$. For each $i$ the vector of components $\langle v_i|R_k|u_i\rangle$ has norm at most one by trace preservation. The triangle inequality gives the claimed upper bound. Undoing the partial isometry on its image, then completing the channel on the unused complement, attains it. Conditioning on number is a complete channel since the input to the decoder is already block diagonal.

For positive $P$, $g(P)=(\operatorname{tr}\sqrt P)^2=\inf_{\rho>0,\operatorname{tr}\rho=1}\operatorname{tr}(P\rho^{-1})$ by Hilbert-Schmidt Cauchy and taking $\rho$ proportional to $\sqrt P$ with a limit on the kernel. Hence $\sum_{n>0}g(P_n)\le g(I-P_0)$ by using the same trial $\rho$. Rank at most one and $P_0\le I$ imply $0\le dp\le1$. Therefore

$$
F\le \frac{dp+(d-1+\sqrt{1-dp})^2}{d^2}
=\frac{1+(d-1)^2+2(d-1)\sqrt{1-dp}}{d^2}.
$$

Achieve it with $A_0=\sqrt{dp}\,\langle 0|$ into vacuum and $A_k=V\sqrt{I-P_0}$ for an isometry into any single accessible $r_k\ge d$. For $d=2$ this gives $F\le(1+\sqrt{1-2p})/2$. In particular for $F\ge1/2$, $p\le2F(1-F)$ and $E[n]\ge1-2F(1-F)$. Equality is possible using two modes and the one-photon sector. No claim of sharpness for every restricted set of sectors.

### Escape with a phase resource

For a single optical mode take a pure store uniform in amplitude on levels $1,\ldots,J$. Map logical zero to vacuum without changing the store and one to one photon with the store lowered by one step. On each occupied initial total energy these are orthogonal outputs and the system ends blank. The two store states now overlap by $(J-1)/J$. At $p=1/2$ the entanglement fidelity is $1-1/(2J)$. A receiver that can access vacuum-to-photon coherence needs a phase reference. The store is changed, and it retains some information about the alternatives. This example breaks the sharp-energy hypothesis and makes no claim of exact recovery at finite $J$.
