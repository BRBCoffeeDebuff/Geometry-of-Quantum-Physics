# 69F · When two unreadable records answer a question

[Index](README.md) · [Prior work and test design](relativebits-protocol.md) · [Program](relativebits.py) · [Data](relativebits-data.csv) · [Checks](relativebits-checks.csv) · [Trials](relativebits-trials.csv) · [Replay](README.md#replay)

**A reader can tell that two routes agree and still have no idea what either route was.** Start a supply at a definite energy. Use it to write two binary markers, each raised with probability one quarter. Remove the supply. Alone, each marker is completely silent about its own route. Even with both markers one cannot guess either individual route better than a coin toss. Yet the reader can tell whether the two routes agree with **68.75%** success.

The experiment needs no clock. Look for exactly one excitation between the two markers. If there is one, the two ways to get it cost the source exactly the same amount. Interfering those alternatives reveals whether the route signs matched. On the remaining trials there is no clue. Guess randomly and count them too. If two independent supplies paid the separate bills, the clue disappears.

![A common source preserves information about relationships, with a loss in complete guesses compared with a clocked marker](relativebits.png)

## One experimental comparison

Use two copies of the one-interior-bit, five-pulse version of [69B](routeguess.md), each starting with its ideal state. Keep the route words independent, fair and undisclosed. Use [the equal-shift write](supplyphase.md) on each middle bit, with amplitudes $\sqrt{1-p},(-1)^x\sqrt p$, $p=.25$. One source starts at $2D$ or two start at D each. The visible train states, including both together, agree between these preparations since for any fixed sequence of meter levels the supply states are the same across words. Both cases pay $.5D$ on average and have the same separate marker histograms.

For a common supply the one-excitation alternatives have relative sign $(-1)^{x_1+x_2}$. The symmetric and antisymmetric combinations of 01 and 10 are in the same energy space. A balanced mixer followed by an energy measurement suffices. They determine parity perfectly in that space, which occurs with probability $2p(1-p)$. This gives $1/2+p(1-p)$ overall. For independent known-energy sources each local phase is lost. The best score is $1/2$. A disclosed first route turns the parity measurement into a guess of the second route. That control changes the information available.

On 600 independent pairs favor the common model from 357 correct upward. With independently bounded absolute bias .01, the upper error probabilities from binomial tails are .0000091 and .0000176 respectively. Commit the parity before reading the two routes. Include unknown trials in the bias allowance. Check common spacing, lower level clearance, phase of the mixer, independent route preparation and leaks from the supply. Relative phase drift with mean cosine c changes this fixed score to $1/2+c p(1-p)$. At zero it fakes independence, and an unnoticed sign reversal makes the inference point the wrong way. This tests specified instruments. Correlated common phase noise on otherwise coherent markers produces the same state as the common supply.

## Exactly what survives after n writes

Use $d=2^m$ levels per marker. Each new route word $x_i$ has m independent fair bits. Use all distinct masks $k_j$ and positive probabilities $p_j$ as in [69E](supplyphase.md), with known initial supply level at least $n(d-1)$. Write $\mathbf j=(j_1,\ldots,j_n)$, $s(\mathbf j)=\sum_i j_i$ and $P(\mathbf j)=\prod_i p_{j_i}$. The conditional state after tracing the supply is the sum of unnormalized rank-one blocks
$$
 \rho_{\mathbf x}=\sum_s |v_{\mathbf x,s}\rangle\langle v_{\mathbf x,s}|,\qquad
 |v_{\mathbf x,s}\rangle=\sum_{s(\mathbf j)=s}\sqrt{P(\mathbf j)}
 (-1)^{\sum_i x_i\cdot k_{j_i}}|\mathbf j\rangle .
$$
Equal totals leave exactly the same final supply level. Different totals are orthogonal. The result is also the [standard common phase average](relativebits-protocol.md). No special resource is attributed to a hidden time dimension.

* Average over all words except one. Character orthogonality forces the corresponding level labels in every other position to agree across bra and ket. Equality of total energy forces the last pair to agree too. Thus the conditional state on **all** markers is the same diagonal state for every value of that word. No collective measurement retrieves that single label above $1/d$. Other words must be independently uniform and unknown.
* Average over all words. This same diagonal state has entropy $nH(p)$. For any fixed sequence the nonzero eigenvalues are the probabilities of the total, the n-fold convolution $p^{*n}$. The quantum mutual information in bits is
$$
 \chi_n=nH(p)-H(p^{*n}).
$$
Only $\log_2(1+n(d-1))$ bits at most are lost from the ideal total. This is a bound on information available to measurements. Its attainability as classical information is a separate question.
* For **guessing all words at once**, use the pure group orbit theorem in each sector or the diagonal bound in [69E](supplyphase.md). The diagonal on every level sequence of the effect for the zero guess can be set to $d^{-n}$ by group averaging. Positivity bounds every modulus by this value. Projecting the Fourier measurement onto each energy sector and adding the effects achieves it for every within-sector entry, and commutes with energy. Thus
$$
 P_n=d^{-n}\sum_s\left(\sum_{s(\mathbf j)=s}\sqrt{P(\mathbf j)}\right)^2
 =P_{\rm clock}^n\sum_s(q^{*n}_s)^2 ,
 \quad q_j=\frac{\sqrt{p_j}}{\sum_k\sqrt{p_k}},
 \quad P_{\rm clock}=\frac{(\sum_j\sqrt{p_j})^2}{d}.
$$
Here the clocked comparator is the ideal product of pure tags. Providing a clock after the fixed-energy supply was discarded cannot recreate missing coherences. With independent known-energy supplies $\chi_n=0$ and success is $d^{-n}$.

The last sum is the probability that two independent totals from q agree. For positive p on consecutive levels it is asymptotic to $1/\sqrt{4\pi n\,\mathrm{Var}_q(j)}$. Indeed integrate $|\sum_j q_j e^{ijt}|^{2n}$ over a period with measure $dt/(2\pi)$. Its squared base equals $1-\mathrm{Var}_q(j)t^2+O(t^4)$ near zero and is strictly below one away from zero. Rescale by $\sqrt n$ there and dominate by a Gaussian. Gaps with a larger common divisor require counting the extra peaks. In the fair binary case the exact factor is $\binom{2n}n/4^n$. At 512 markers it is 2.493%, even though $\chi_n$ is 506.45 bits and no individual route is available.

## Checks and limits

Explicitly propagated source amplitudes up to 256 joint labels verify the spectral entropy, hidden single word and a positive dual certificate for the whole guess to $10^{-9}$. Independent convolutions reach 512 uses. The rare excited levels take longer to reach the asymptotic regime. Seed 69006, 50,000 batches of 600 simulated pairs, within five standard errors. Missing trials, drift and biased preparations would require calibration beyond the ideal numerical check. The grouped energy levels are chosen, and an actual irreversible individual click is still unexplained.
