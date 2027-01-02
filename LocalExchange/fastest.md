# 60E · The fastest crossing fixes a band

[Index](README.md) · [Prior work and test design](fastest-protocol.md) · [Program](fastest.py) · [Data](fastest-data.csv) · [Controls](fastest-tests.csv) · [Replay](README.md#replay)

A limit on frequency range sets a minimum time to cross an energy threshold with certainty. At that time the whole **coarse** history is fixed. The probabilities of reaching successive energy bands follow the same pattern as counting heads in repeated coin tosses. No literal coins or independent particles need exist.

Zoom in on the last band. The straight path and fork of [60A](fork.md) are both as fast as the rules allow. They even have the same average power. One still pays a fixed amount and the other pays either of two different amounts.

![Fastest crossings and the two distinct final variances](fastest.png)

## A speed limit without a named destination

Keep [60B](reach.md). Let $W>0$ be the difference between the largest and smallest angular frequencies with positive weight in the launch state. For an integer $n\ge1$, suppose the receiver is strictly above $(n-1)\Delta$ with probability one at time $T>0$. Then

$$
WT\ge n\pi .
$$

If equality holds, the occupied frequencies are $\omega_{\min}+kW/n$ with weights $2^{-n}\binom nk$ for $0\le k\le n$. At **every** time $t$, put $s=\sin^2(Wt/(2n))$. With $L=\lceil Q/\Delta\rceil$,

$$
\Pr_t(L=j)=\binom nj s^j(1-s)^{n-j},\qquad 0\le j\le n.
$$

Within each band the conditional energy law, whenever defined, is time independent. The limit is attainable if the physical spectrum is free. It extends the constant in [Song, Proposition 3.2](fastest-protocol.md) for ordinary distance to these assumptions. No claim of first discovery.

### Why the frequencies are forced

The final wave is orthogonal to $H^jv$ for $0\le j<n$ by the cap. Shift and scale frequency as $\theta=(\omega-\omega_{\min})T$. Its probability law $\mu$ satisfies $\int p(\theta)e^{-i\theta}d\mu=0$ for every polynomial of degree below $n$. Assume $WT\le n\pi$. Take the imaginary part using the polynomial in

$$
g(\theta)=\sin\theta\prod_{k=1}^{n-1}(k\pi-\theta).
$$

Every sine sign change is canceled by a factor. Thus $g\ge0$ on $[0,n\pi]$ and its mean vanishes. The support can only be the nodes $0,\pi,\ldots,n\pi$. Fewer than $n+1$ distinct nodes are impossible by interpolation of polynomials of degree below $n$ at up to $n$ nodes. Thus the full width is used. The signed weights $(-1)^k w_k$ annihilate the first $n$ powers of $k$. The nullspace has dimension one by Vandermonde rank, and the $n$th finite difference gives the binomial weights stated above. The argument works for complex couplings with arbitrary degeneracies.

### Why the bands are forced

The spectral measure determines the generator on the orbit up to a unitary fixing the launch. Indeed, inner products of all polynomial vectors are integrals in that measure. Realize it using $n$ identical two-component rotations with generator $(W/2n)\sum_{\ell=1}^n \sigma_x^{(\ell)}$ plus a constant and all components initially down. Each has two equal spectral weights. In the permutation-symmetric subspace the normalized $j$-up vectors are exactly the ordered derivative directions $e_j$ up to phases. Each step adds at most one up component and the coefficient of the newly accessible direction is nonzero. Expanding the product of the rotations gives the binomial law for the index. This is the familiar spin-chain solution and supplies a chain attaining the bound with physical levels $j\Delta$.

At $T$ only $e_n$ is occupied, so it lies in $((n-1)\Delta,n\Delta]$. If $e_k$ is in its own band and all higher directions are in theirs, $He_k$ has no support at or below $(k-2)\Delta$. Subtract the $e_k,e_{k+1}$ terms to obtain the same lower cut on $e_{k-1}$, whose upper cut follows from 60B. Descend to $e_1$, with $e_0$ empty by assumption. These disjoint bands prevent cross terms in every receiver energy probability. The distribution is a binomial mixture of the fixed energy laws of the $e_j$. The time dependence is now determined without specifying any internal basis in a band.

### Where this stops

Asking for exactly $n\Delta$ at this time would force the full ladder by [60C](alignment.md). That request already specifies the amount. For $W=2,n=2$ both 60A contacts attain $T=\pi$ with final energy above one. Their variances are zero and $9/64$. Even among time minimizers, averaging the power cannot decide between them. Zero occupied bandwidth gives stationary evolution. A time-dependent drive, an initial excitation in the receiver or a larger step can evade the premises. $W$ concerns the generator while $\Delta$ describes a separate observable. There is no relation between them here that fixes a unit of action.

## Attempts to break the result

[Controls](fastest-tests.csv) compare direct matrix exponentials, spectral evolution and analytic band probabilities at 81 times for twisted chains through 11 steps, plus the two physical contacts. Errors in state or band probabilities and normalized moments at equality stay below $2\,10^{-15}$. At three steps changing weights, spacing or inserting another occupied frequency gives respectively 98.08%, 89.88% and 99.42% in the target at the candidate time. The last would pass a 99% cutoff. An illegal two-unit link reaches the last port in half the allowed time. The numerical trials illustrate the exact argument. They cannot establish a zero failure probability.

For a preselected two-step device claiming exact optimality, test at $t=T/2$ on 2,000 independent launches. Then $\Pr(Q>\Delta)=1/4$. With combined timing, bandwidth and classification bias independently bounded by 0.01, reject the claimed ideal device if the interval including all missed events lies outside $0.25\pm(0.01+\sqrt{\log(200)/4000})$. This is a conditional two-sided 1% test of that specific model. It gives no universal approximation bound on near-perfect devices. Conventional quantum theory predicts the same distribution and classical arrays the same band intensities.
