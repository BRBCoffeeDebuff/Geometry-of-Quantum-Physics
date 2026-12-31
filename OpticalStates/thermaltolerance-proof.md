# The precision threshold for a sharp thermal fringe

[Explanation](thermaltolerance.md) · [Prior work](thermaltolerance-protocol.md) · [Checks](thermaltolerance-check.md)

## 1. Statement

Retain [47L](openfield-proof.md), with fixed depth cap $k$, $G=N/k$, regular displacement of dimensionless difference energy $0<E<\infty$ and $C=\pi\sqrt{E/2}$. Assume locally regular states. Replace exact local equilibrium by trace distance at most $\epsilon_N\in[0,1]$ on every finite-mode restriction at each receiver. Distance means half the trace norm, equivalently the largest change in a test probability. No maximum excitation, mean energy or independence condition is imposed on the errors. Write $V_\epsilon$ for the new supremal contrast. Two regimes have simple answers.

1. If $-\log\epsilon_N/\sqrt G\to r\in[0,\infty]$, taking $-\log0=+\infty$, then
$$
 \boxed{\frac{-\log V_\epsilon}{\sqrt G}\longrightarrow\min(C,r).} \tag{1}
$$
2. If $\epsilon_N>0$ and $\log(1/\epsilon_N)=o(\sqrt G)$, then $V_\epsilon/\epsilon_N\to1$. This includes a fixed positive error and any power-law improvement.

The exact optimum is feasible. Also $V_\epsilon\ge\epsilon_N$ as a supremum. Mix the independent thermal product with probability $\epsilon_N$ of a shared preparation in which each receiver's signal mode is so broad in position that its real overlap is arbitrarily close to one. Use vacuum on complementary modes for this component. Each local distance is at most the mixing probability. This proves one side of both assertions. The preparation uses no entanglement.

## 2. Why there is no loss of a factor two in the exponent

For (1) only $r>0$ needs proof. Choose any fixed finite packet test from [47L §2](openfield-proof.md) of energy $E_f>0$ with product target $\tau=Z^{-1}e^{-H}$, number Hamiltonian $H$ at the effective gaps. The untested part of the displacement is a unitary spectator. In every product component of a depth decomposition of these finite modes, write $u_j$ for the probability at site $j$ of $H>L$, $L=A\sqrt G$. Choose $0<\gamma<1$. Averaging gives
$$
 \mathbb E u_j\le K_\gamma e^{-\gamma L}+\epsilon_N,\qquad
 K_\gamma=\operatorname{Tr}\tau e^{\gamma H}<\infty .
$$
Call a component bad if any $u_j>G^{-4}$. Its total weight is at most $NG^4(K_\gamma e^{-\gamma L}+\epsilon_N)$.

On each remaining component put $B_j=\langle e^{\gamma\min(H,L)}\rangle_j$. Its unconditional mean is at most $K_\gamma+\epsilon_N e^{\gamma L}$ by the bounded test assumption. Choose $\gamma A<r$, so these means are uniformly bounded for large arrays. For every $c<\gamma\pi^2 E_f/8$ a group's translation modulus $z$ obeys, at each of its member sites,
$$
 -\log z\ge c/(C_0+\log B_j)
$$
for some uniform $C_0$. To verify this use the [energy ellipsoid confinement estimate](twotones-proof.md) at cutoff
$$
 M=\min\{L,\max(M_0,(1+\delta)\log B_j/\gamma)\}.
$$
When $M<L$, the discarded probability is at most $B_j e^{-\gamma M}\le e^{-\gamma M\delta/(1+\delta)}$. For $M=L$ it is at most $G^{-4}$. The corresponding errors in overlap are at most twice their square roots. Both are negligible relative to $1/M$ for sufficiently large $M_0$ and $G$, since $M\le A\sqrt G$. Take a small fixed $\delta$ and enlarge $C_0$ for bounded $M$. The coefficient follows from the sharp confinement loss $(\pi^2 E_f/8-o(1))/M$.

Averaging the site inequalities within groups as in [47J §2](boxfringe-proof.md), then over good components with their original weights, yields
$$
 V_\epsilon\le e^{C_0}(K_\gamma+\epsilon_N e^{\gamma L})e^{-2\sqrt{cG}}
       +NG^4(K_\gamma e^{-\gamma L}+\epsilon_N).
$$
The second term charges entire bad components at their probability. A single square-root projection estimate on the whole ensemble would have lost a factor two. Let $\gamma A\uparrow r$ (arbitrarily large for $r=\infty$), then $c\uparrow\gamma\pi^2 E_f/8$, $\gamma\uparrow1$ and exhaust the spectrum with fixed finite tests. This proves (1). Only bounded spectral tests were used for the upper bound.

## 3. A finite interval witness

Let $Q$ be a local position shifted by $d>0$ under the known unitary. One choice for a field is the normalized signal packet. Let $I$ be a half-open interval of width $W$, $M=\lceil W/d\rceil$. Suppose a uniformly random site lies outside $I$ with probability at most $q$. No thermal law is required. For any $0<t<1$ put $a=\min(1,q/(1-t))$. Then
$$
 \boxed{ V\le a+(1-a)\big(1-t^2/M^2\big)^{G/2}. } \tag{2}
$$

To see it, the function $F(x)=M^{-1}\sum_{l\ge1}\mathbf1_I(x-ld)$ lies in $[0,1]$ and $F(x+d)-F(x)=\mathbf1_I(x)/M$. For one component write $p_j$ for its inside probability. The change of the bounded test $F(Q_j)$ under the group's translation is $p_j/M$. The trace distance between a purification and its translated version is $\sqrt{1-|z|^2}$, with $z$ the group expectation. Thus $|z|\le\sqrt{1-p_j^2/M^2}$. Average the logarithmic bounds over members, sum over groups and use concavity of $\log(1-p^2/M^2)$. The component overlap is at most $(1-\bar p^2/M^2)^{G/2}$, where $\bar p=N^{-1}\sum p_j$. The weight of components with $\bar p<t$ is at most $a$ by Markov. Averaging proves (2).

For the second asymptotic assertion let $h=\log(1/\epsilon_N)+\log G$. Take the window centered on the thermal mean with half-width $2\sigma\sqrt h$ for thermal standard deviation $\sigma$. Its target outside probability is at most $2e^{-2h}=o(\epsilon_N)$. Hence $q\le\epsilon_N+o(\epsilon_N)$ and $M=O(\sqrt h)$. Set $t=\sqrt{h/\sqrt G}\to0$. Then $Gt^2/(2M^2)$ grows at least proportionally to $\sqrt G$, so the power in (2) is $o(\epsilon_N)$. This proves the ratio limit. The charge for unknown tails comes from their total weight even though their variance may be unbounded.

## Scope

At $r=C$ only the leading log cost is determined here. The argument gives no finite-size prefactor at that boundary. A uniform energy cap on the local errors, perfect Gaussianity or independent noise between all receivers can invalidate the saturating example. None is a consequence of the stated local tolerance.
