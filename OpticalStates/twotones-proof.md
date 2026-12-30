# A translation in an energy ellipsoid

[Guide](twotones.md) · [Prior work](twotones-protocol.md) · [Checks](twotones-check.md)

## 1. Which marginal was checked?

Use the [47J setup](boxfringe-proof.md) with a **fixed finite** list of oscillator modes $i$ per receiver. Receiver count is $N$, and $G=N/k$ with depth at most $k$ across receivers, allowing arbitrary correlations within one receiver. Put $g_i=\hbar\omega_i/(k_{\rm B}\Theta)>0$ at a common positive temperature. Each path difference is a displacement $\alpha_i$ on every receiver. Rotate each canonical plane so that $\alpha_i=\sqrt{b_i}\ge0$, $[Q_i,P_j]=i\delta_{ij}$. The translation of $Q_i$ is $\sqrt{2b_i}$. This phase choice preserves thermal states and depth. The energy of the wave obtained by subtracting the two fields, in thermal units, is $\sum_i g_i b_i$. It is four times the energy increment per symmetric branch.

Fix a partition of the modes inside a receiver into disjoint sets $A$. In every receiver, *each set separately* has marginal
$$
 \tau_A=Z_A^{-1}e^{-H_A},\qquad H_A=\sum_{i\in A}g_i\hat n_i .
$$
No condition couples distinct sets. Define $E_A=\sum_{i\in A}g_i b_i$ and $E_*=\max_A E_A>0$. Let $V_*$ be the supremum of the modulus of the joint displacement expectation over all allowed initial states. Then for fixed $k$ as $N\to\infty$
$$
 \boxed{\lim\frac{-\log V_*}{\sqrt G}=\pi\sqrt{E_*/2}.} \tag{1}
$$
The same proof allows $\log k=o(\sqrt G)$, $G\to\infty$. Zero displacement gives unit visibility exactly. If the **whole** receiver is Gibbs, there is one set and the coefficient uses total energy. Checking each tone individually gives a maximum instead of a sum. This distinction changes the allowed states. It is unrelated to phase convention.

## 2. Upper bound on the overlap

Fix an active set $A$ and temporarily restrict its input to $H_A\le L$. In the joint position representation this gives exponential concentration in
$$
 \sum_{i\in A} g_i Q_i^2\le 2(1+\delta)^2 L
$$
for any fixed $\delta>0$ and large $L$. Indeed the diagonal density is bounded by the diagonal kernel of $e^{t(L-H_A)}$. By [Mehler's formula](https://dlmf.nist.gov/18.18.E28) that kernel is
$$
 C_t\exp[tL-\sum_{i\in A} q_i^2 \tanh(tg_i/2)]
$$
with finite $C_t$ independent of $L$. Take $t>0$ small enough that $2(1+\delta)^2\tanh(tg_i/2)>tg_i$ for every $i\in A$. Integration of the Gaussian tail proves the assertion. Projecting a purification costs exponentially little in overlap.

In coordinates $y_i=\sqrt{g_i}q_i$ with the constant Jacobian absorbed into the wave, the ellipsoid becomes a ball. Along the translation direction its longest chord is $2(1+\delta)\sqrt{2L}$ and one step is $\sqrt{2 E_A}$. Slice by perpendicular coordinates, then by position modulo that step. On each resulting finite chain the normalized adjacent overlap is bounded by the first sine mode as in [47J §1](boxfringe-proof.md). Other systems translate unitarily and cannot increase this bound. Taking $\delta$ small gives asymptotic overlap loss at least $(\pi^2E_A/8-o(1))/L$. Use a maximizing $A$.

For clarity the step from an energy cutoff to a thermal marginal uses the same averaging as [47J §2](boxfringe-proof.md). In one product component write $B_j=\langle e^{\gamma H_A}\rangle$ for receiver $j$, $0<\gamma<1$. Its ensemble mean is $Z_A(1-\gamma)/Z_A(1)$, finite with $Z_A(s)=\operatorname{Tr}e^{-sH_A}$. The cutoff $L=(1+\epsilon)\log B_j/\gamma$ loses probability at most $B_j^{-\epsilon}$ when $B_j$ is large. At bounded $B_j$ use a large fixed cutoff. Thus for any $c<\gamma\pi^2 E_*/8$ the negative log modulus on a group containing $j$ is at least $c/(C+\log B_j)$ for some uniform $C>0$. Average within groups, sum over groups and use Jensen to bound their product by
$$
 \exp[-cG/(C+\log\bar B)]\le e^C\bar B\exp(-2\sqrt{cG}),\qquad
 \bar B=N^{-1}\sum_j B_j .
$$
Averaging over components and taking $c\uparrow\pi^2 E_*/8$ gives the lower bound on the left side of (1).

## 3. Lower bound on the overlap

Put $B=\sum_i b_i$, $a=\pi^2 E_*/8$, choose $L\sim\sqrt{aG}$ and fix $0<\delta<1$. Divide the receivers into $\lceil G\rceil$ groups as evenly filled to size $k$ as possible. In each group of size $s$ take the normalized sum mode with weights $\sqrt{b_i/(s B)}$ for each tone at each receiver. Only this mode is displaced, by squared magnitude $sB$. Put the real even [47J §3 packet](boxfringe-proof.md) on it up through the largest even excitation
$$
 T\le (1-\delta)sB L/E_* ,
$$
and place all orthogonal modes in vacuum. This is a state construction. Mixing different frequencies can require an active drive and a common phase reference. No energy-conserving implementation is presumed. The packet momentum variance is $(1+o(1))\pi^2/(8T)$, so the overlap is at least $1-(1+o(1))a/[(1-\delta)L]$.

Impose $H_A\le L$ for every set of every receiver in the group. For fixed total occupation $t\le T$ the output occupations are multinomial by the creation-operator expansion. For any one receiver and set the energy is a sum of $t$ independent weights, equal to $g_i$ with probability $b_i/(sB)$ for $i\in A$, zero otherwise. Its mean is bounded by $(1-\delta)L$. With $g_{\max}$ the largest weight,
$$
 \Pr(H_A>L)\le
 \exp\!\left[-uL+(1-\delta)L\,\frac{e^{u g_{\max}}-1}{g_{\max}}\right]
$$
by convexity on $[0,g_{\max}]$ and the exponential Markov inequality. Small fixed $u>0$ gives uniform exponential decay. The projections commute with total occupation, so the bound survives superposition. A union bound over $k$ receivers and a fixed number of sets costs $o(L^{-2})$ in probability. The normalized projected state retains the leading overlap loss. Total parity makes each set's characteristic real.

The product of these group states has marginal $\sigma_{jA}$ supported below the corresponding cutoff. Hence with $w=e^{-L}\min_A Z_A^{-1}$ one has $\tau_A\ge w\sigma_{jA}$ at every receiver. Use this group preparation with probability $w$ and otherwise the product over receivers and sets of $(\tau_A-w\sigma_{jA})/(1-w)$. Disjointness of the calibrated sets is essential for this completion. All marginals are exact. Each complementary factor has positive real overlap eventually since the thermal characteristic is positive. Thus
$$
 -\log V_*\le L+O(1)+\frac{\lceil G\rceil a}{(1-\delta)L}(1+o(1)).
$$
Take the large-array limit, then $\delta\downarrow0$. This proves (1).

## 4. Direct comparison and domain

For the independent thermal preparation the standard formula is
$$
 V_{\rm product}=\exp[-(N/2)\sum_i b_i\coth(g_i/2)] .
$$
For fixed difference energy this still depends on the spectrum even with one trusted set. Formula (1) is for the **best** state at each $N$. It is not the behavior of one fixed environment. Ordinary classical Gaussian quadrature noise gives the same characteristic function if its variance and phase coupling are chosen to match, whereas classical equipartition alone gives relative variance $2/g_i$ in these units. The spectral proof used the full oscillator Gibbs operator and quantum translations.

The proof above uses a finite partition function, a finite maximum gap and a fixed number of modes. None of these can be silently assumed for an open radiation field. Pointwise convergence for a fixed list of modes alone does not justify taking the continuum limit before the large-array limit.
