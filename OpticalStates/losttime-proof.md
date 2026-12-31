# A sign and a change point on a single delayed port

[Guide](losttime.md) · [Sources](losttime-protocol.md) · [Checks](losttime-check.md)

In the [47X model](earlylate-proof.md) the unknown incident coherent shift is $\sigma a{\bf e}_j$, $a>0$, $\sigma=\pm1$, $j=0,\ldots,M-1$. Take the same preparation for all hypotheses, one shot, one joint decision on the collected output and any retained partner, no access to the other port. Consider a uniform prior or worst conditional success. For each fixed finite $M$, first take the supremum over excitation and windows extending arbitrarily far to **both** sides. Only then let $M$ grow.

## 1 · Exact comparison experiment

The optimal sign success tends to one. For timing alone, or for identifying both labels, the supremal success equals that for a pure $M$-state ensemble with Gram matrix

$$
G_{jk}=g_{|j-k|},\quad
g_0=1,\qquad g_d=e^{-a^2(2d-1)}\quad(d\ge1).
$$

Both labels can be scored on the same trials. This conclusion holds for the uniform and the minimax criteria separately, without claiming the same finite measurement is optimal for both.

**Upper bound.** Give the reader the true sign and remove the common displacement at $j=0$. The remaining shift for label $j$ can be simulated at the unused port by the difference of two staircases. Indeed the incident transfer takes the average of consecutive amplitudes and the unused transfer takes half their difference. For a separation $d\ge1$ the required difference of staircase heights, up to sign and translation, is

$$
a(1,\underbrace{2,\ldots,2}_{d-1},1).
$$

It is square summable even on the entire time axis. Choose the zero-height tails on both ends. Such vectors relative to one reference form a single simultaneous simulation, since their pairwise differences give the same construction for every pair. The squared norm of each pair difference is $a^2(4d-2)$, giving precisely $G$ for real coherent states. By the [47V simulation principle](lostfield-proof.md), no output reader beats a measurement on those auxiliary coherent states. Knowing the sign just reflects their amplitudes. Timing bounds joint success as well.

**Approach the bound.** For any finite window express its rectangular signal matrix $C$ by singular vectors. Every squared singular value $t$ lies below one since the unused-port differences have full row rank. Entangle each relevant incident singular mode separately with one partner at mean excitation $n$ per mode, fixed independently of the sign and location. Apply the [47U decoder](lostdial-proof.md) to each pair. The accessible coherent amplitudes in that basis are the incident shifts multiplied by $\sqrt{t(n+1)/(1+n(1-t))}$. For fixed window as $n\to\infty$ the squared distance for each pair tends to the least squared norm of the finite unused-port imitation, by the singular decomposition of $1-CC^*$. No unknown label is used in selecting modes.

For a same-sign pair the finite imitator is the staircase difference minus its average. With $K$ auxiliary bins covering the copies, the squared norm is $a^2(4d-2-4d^2/K)$. For opposite signs the staircase has a net change of $4a$, with constant ends on both sides. Its minimum squared cost diverges as both ends lengthen, by minimizing the contributions of the two tails alone. Thus the complete Gram matrix tends to $\operatorname{diag}(G,G)$. The ensembles can be represented by columns of their positive matrix square roots. Continuity in finite dimension gives convergence of all fixed measurement probabilities there. Any measurement can be pulled back to the physical span by an isometry. In the limit read the sign block and then use the desired timing measurement in it. This also proves convergence with the worst conditional criterion. No single finite window gives zero sign error by [47X](earlylate-proof.md).

## 2 · Many possible times

Let $c=e^{-a^2}$ and $q=c^2$. The limiting success for both uniform and minimax criteria as $M\to\infty$ is

$$
S(a)=\left(\int_{-\pi}^{\pi}\sqrt{w(\theta)}\,\frac{d\theta}{2\pi}\right)^2,\qquad
w=1+2c\frac{\cos\theta-q}{1-2q\cos\theta+q^2}.
$$

The Fourier coefficients of $w$ are $g_{|j|}$ by geometric series. The minimum is $1-2c/(1+c^2)>0$. Realize the comparison ensemble on the unit circle by $\phi_j=e^{-ij\theta}\sqrt w$ using normalized angular measure. Fourier projection, assigning extra labels arbitrarily, gives at least $S(a)$ to each label.

For an elementary upper bound let $P$ project onto Fourier indices from $-k$ to $M-1+k$. For every target $\phi_j$, $0\le j<M$, the discarded norm is at most the Fourier tail norm $\epsilon_k$ of $\sqrt w$ outside $[-k,k]$. For any effect its probability changes by at most $2\epsilon_k$ on replacing the vector by its projection. Write $A=\int\sqrt w\,d\theta/(2\pi)$. Weighted Cauchy–Schwarz gives $|\phi_j\rangle\langle\phi_j|\le A\,M_{\sqrt w}$ where $M_{\sqrt w}$ denotes multiplication. Sum the projected measurement probabilities and use that the effects sum to at most identity. The uniform average success is at most

$$
\frac1M\operatorname{Tr}(P A M_{\sqrt w}P)+2\epsilon_k
=(1+2k/M)S(a)+2\epsilon_k .
$$

Take $k\to\infty$ with $k/M\to0$. This also upper bounds the minimax value. For comparison with established Gram and Toeplitz limits see [the screen](losttime-protocol.md). The staircase endpoints are why the kernel differs from the geometric correlation of a simple product-state change point.

## 3 · A warning about unequal resources

With total mean incident excitation $n=o(M)$, perfect sign reading is impossible even asymptotically. Give the reader the time $j$ **after** preparation. Write $n_j$ for initial occupation of that bin. Purify and project it onto vacuum before applying either shift. If the projection has positive probability, trace distance from the original pure input to its normalized projection is at most $\sqrt{n_j}$. For $n_j\ge1$ the bound is trivial. At vacuum the shifted collected wave can still interfere with other input bins through the same optics, so use the more favorable **entire incident** field for an upper bound. The shifted product states then have overlap $e^{-2a^2}$. Consequently the uniform average success is at most

$$
(1+\sqrt{1-e^{-4a^2}})/2+\sqrt{n/M},
$$

by contraction, averaging and concavity of square root. This is strictly below one in the sublinear limit. A claim of almost certain sign recognition must state what the clock and preparation supplied.
