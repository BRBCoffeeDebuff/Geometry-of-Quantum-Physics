# One sign of the joint penalty makes a classical strategy optimal

[Short guide](separate.md) · [Literature](separate-protocol.md) · [Test](separate-check.md) · [Exact arithmetic](separate_exact.py)

## Inputs and observable

Use the same [wave history](clock-proof.md) in all three settings with calibrated full action $\mu=\mathcal A/a>0$. Assume the state is a coherent pulse. A passive splitter with vacuum in the other input gives a product of coherent states of amplitudes scaled by the splitter coefficients. An independent uniform phase on each arm, without a record available to either receiver or a correlated reference bypassing the controls, then gives a product of Poisson mixtures. Indeed the number amplitude is proportional to $e^{in\phi}$ and uniform integration deletes all off-diagonal entries. Only the occupied waveform is relevant, other fixed modes being absorbed in the apparatus.

Write $f_n=e^{-\mu}\mu^n/n!$ and $h_n=e^{-\mu/2}(\mu/2)^n/n!$. In the two full settings the local number laws are respectively $f$ and a point mass at zero, in opposite orders. At balance the joint law is $h\otimes h$. This reasoning also works if one adds the two phase shifts to an arbitrary fixed incoming phase.

Require one response law at fixed numbers $n,m$ throughout. Let $a_n,b_m$ be the local click probabilities and $c_{nm}$ that of two clicks. The local marginal at each number may not depend on the other number. Local quantum measurements with arbitrary independent-of-setting joint memory satisfy this by summing over remote outcomes. We also allow every abstract nonsignalling binary box on these number labels. The latter is a mathematical enlargement. Nonsignalling of experimental averages alone would not justify its **conditional** premise.

The average full probability and the balanced double rate are
$$
 r=\tfrac12\sum_n f_n(a_n+b_n),\qquad C=\sum_{n,m} h_n h_m c_{nm}.
$$
The average idle rate is $(a_0+b_0)/2$. Leave it free in the optimization.

## Two reductions

1. Probability positivity gives $c_{nm}\ge [a_n+b_m-1]_+$. One common uniform draw $U$ realizes all these lower bounds at once. Click left for $U<a_n$ and right for $U>1-b_m$. This is the [classical countermonotone construction](separate-protocol.md). It preserves all local marginals. Consequently for any $k\ge0$ the supremum of $r-kC$ over all the boxes is the supremum over pairs of deterministic response lists. Indeed the common draw selects such a pair and can only increase the score in expectation. One may not infer that all nonsignalling tables are classical, or reuse the conclusion for mixed signs of coincidence terms.
2. For a fixed right list, put $B=\sum h_m b_m$. The gain from clicking at left number $n$ is $f_n/2-k h_n B$. Since $f_n/h_n=e^{-\mu/2}2^n$, a best response is a threshold. It is enough to consider thresholds between zero and
$$
 J=\max\{0,\lceil\log_2(2k)+\mu/(2\ln 2)\rceil\}
$$
for $k>0$ since $B\le1$. At equality choose to click. Replace first the left, then the right list with such a threshold. Neither replacement decreases the score. No convergence of iterated responses is required. For $k=0$ always click.

Thus for $F_j=\Pr_{\mu}(N\ge j), H_j=\Pr_{\mu/2}(N\ge j)$, including $F_0=H_0=1$, the **exact** limit is
$$
 r-kC\le\max_{0\le i\le j\le J}
 \left[\frac{F_i+F_j}{2}-kH_iH_j\right].
$$
Every term is achievable by reading the number and applying the two thresholds. Symmetrize by a shared swap for equal full rates. At a tie between two maximizers mix them to cover the intervening means. If $C=0$ and $\mu>0$, all $c_{nm}=0$ by full support. Then $a_n+b_m\le1$ for every pair and $r\le1/2$, sharp with one permanently active side. At $\mu=0$ both distributions are point masses and $C\ge[2r-1]_+$ is immediate.

## Worked minimum

At $\mu=3.8$ denote by $L=(r_L,C_L)$ the point for thresholds $(1,4)$ and $R$ that for $(2,3)$. In terms of Poisson tails they are approximately
$$
 L=(.75207219,.10655717),\qquad R=(.81186181,.16776865).
$$
Take $k=(r_R-r_L)/(C_R-C_L)\simeq .97677133$. Here $J=4$. The [15 comparisons](separate-vertices.csv) establish that $L,R$ maximize the score. The [rational checker](separate_exact.py) uses the alternating Taylor enclosures of $e^{-x}$ at orders 32 and 33 for $0\le x\le3.81$. The tail terms are decreasing by those orders. It verifies the tied score algebraically through the definition of the slope, a margin over .002 against each other pair, and
$$
 .15562475 < C_{\min}(.8)< .15562476.
$$
Use probability $(.8-r_L)/(r_R-r_L)\simeq.80160755$ on $R$. All four thresholds exclude vacuum. The averaged half marginal in this construction is about .44249. Adding a constraint of .4 could increase the minimum, never lower it.

## Counterexample with a common phase

If the same turn is applied to both arms, matrix elements with the same **total** number survive. Even local measurements can use that relative coherence. Take a coherent wave with matched phases, with constant splitter phases compensated. The two receivers may use aligned local references independent of the random turn. At a threshold $j\ge1$ replace the accepted vector $|j\rangle$ by
$$
 \sqrt{1-t}|j\rangle+\sigma\sqrt t\,|j-1\rangle
$$
and still accept all higher numbers. Orthogonal inputs are rejected. At mean $m$ the rate at phase $\phi$ is
$$
 T_j(m)+t[p_{j-1}(m)-p_j(m)]
 +2\sigma\sqrt{t(1-t)p_{j-1}(m)p_j(m)}\cos\phi
$$
with $p$ the Poisson mass and $T$ its upper tail. This follows by squaring the two amplitudes. Use $j=2,t=.015,\sigma=+1$ at one side and $j=3,t=.008,\sigma=-1$ at the other. Neither includes vacuum. Each individual average loses the cosine in either experiment. In the joint average the opposite signs subtract half the product of their unsigned cosine coefficients if the phase is common. Independent phases instead give zero cross term.

Mix this modified $R$ with the original $L$ to restore $r=.8$, and symmetrize. The [direct calculation](separate-common.csv) gives $C=.15561402$ for common phase versus .15666019 for independent phases with the same readouts. The first is below the exact independent minimum. These rounded values can be checked directly with the same exponential bounds above and square roots bracketed to $10^{-9}$. This counterexample addresses the sharp bound. It need not violate the weaker experimental line.

## Finite independent turns

For $M$ equally spaced independent turns per arm, only differences divisible by $M$ survive. To bound the trace distance to the continuous mixture for one probe of mean $m$, purify its number amplitudes with environment labels $n\bmod M$ for the discrete average and $n$ for the continuous one. The inner product is $\Pr_m(N<M)$. Trace distance cannot increase on dropping the environment. Hence
$$
 D_M(m)\le\sqrt{2\Pr_m(N\ge M)}.
$$
Here trace distance includes the factor $1/2$. With fixed local quantum measurements and shared memory, the error in $r-C$ is at most $D_M(\mu)+2D_M(\mu/2)$ by the product triangle inequality. This finite approximation uses quantum contractivity. The abstract box result by itself has no rule on coherent superpositions of number labels.
