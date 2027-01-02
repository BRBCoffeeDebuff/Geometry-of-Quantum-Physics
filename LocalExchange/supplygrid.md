# 89I · A supply can conceal half steps while conserving energy

[Index](README.md) · [Prior work and test design](supplygrid-protocol.md) · [Program](supplygrid.py) · [Data](supplygrid-data.csv) · [Joint sectors](supplygrid-blocks.csv) · [Optimal weights](supplygrid-profiles.csv) · [Large sizes](supplygrid-trials.csv) · [Launch counts](supplygrid-budget.csv) · [Replay](README.md#replay)

**The missing energy must go somewhere. Does keeping track of the supply cure the misleading phase scan?** It can. With an independent supply that has no coherence between different energies, the scan predicts the probabilities of the two successive energy readings. With a coherent supply the discrepancy can survive even when every transition balances exactly.

In the smallest example below the signal is equally spread over two energies. The supply initially occupies four levels with probabilities $3/16,5/16,5/16,3/16$ and known relative phases. The whole delay curve looks exactly like equal chances of zero or one step. If we first measure signal energy, then run the same converter and read the exit energy, **25 of every 64 changes on average are half steps**. Randomizing the supply phase exposes them.

![Concealment grows with the number of coherent supply levels, with an inverse-square penalty for the best population profiles](supplygrid.png)

A broader reference helps because total energy gives away less about the signal's starting level. A reference with alternating large and small populations still gives away a lot. The governing quantity is how well we could guess the starting level from the **sum** of signal and supply energies.

## What is closed and what is assumed

Use [89H](delaywork.md) with dimensionless signal energies $d-1-k$, $k=0,\ldots,d-1$, and fixed probabilities $p_k>0$ summing to one. Keep the same calibrated conversion $J_*\Omega$ from step to physical energy. The signal is pure. Take an independent pure supply with energies $B_0+j$, $0\le j<N$, probabilities $q_j$ and known relative phases. Allow zero probabilities, count the entire N-position interval, and put q equal to zero outside. The incoming state is their product. Only relative coherence within an equal-total-energy sector matters. Averaging a common time origin would not affect the comparison.

The converter is a fixed isometry S intertwining the total free energy at input and output. There is no hidden work source during conversion. The delay comparison acts on the **signal** frequency before or after S, leaving the supply out of that controlled delay. Both paths retain the outgoing supply coherently. Common evolution may be removed in an interaction picture. A comparator clock, preparation, switching and final measurement still have to be provided. We do not assume the supply is reusable.

Allow enough output levels, including a supply ladder reaching below the initially occupied band by at least $d-1+1/2$ and allowing half-step differences. Set $B_0\ge d$ so all energies can be nonnegative. Output degeneracy is free. **Restricting the whole supply to integer energy differences would forbid the half steps by assumption.** We measure the bandwidth of the initially accessible reference. Reserving extra levels and degeneracy costs physical hardware.

## The sharp comparison

Require the undisturbed complex phase scan to be $\sum_k p_k e^{itk}$ on all delays. With a first energy measurement on the signal, what is the largest probability F of a noninteger signal energy increase on a final measurement? Define
$$
 z_{\ell k}=p_k q_{\ell+k},\qquad t_\ell=\sum_k z_{\ell k},\qquad
 r_{\ell k}=z_{\ell k}/t_\ell\quad(t_\ell>0).
$$
Here $\ell=j-k$ fixes total incoming energy. Skip empty rows. The answer is
$$
 F(p,q)=1-\sum_\ell t_\ell \sum_k r_{\ell k}^2 .
$$
Given the total, $r_{\ell k}$ is the conditional distribution of the signal label. The squared sum is the probability that two independent guesses drawn from it agree. Thus
$$
 F_\infty-F(p,q)=\sum_\ell t_\ell\|r_\ell-p\|_2^2,\qquad
 F_\infty=1-\sum_k p_k^2 .
$$
This is a conditional dispersion identity under the stated product law. The right side is positive for finite support and $d>1$, since an extreme occupied total identifies a single k.

**Proof.** In each total sector the incident vector has squared norm $t_\ell$. Divide it by its norm and call the result $v_\ell$. Its component magnitudes are $\sqrt{r_{\ell k}}$. The full-turn return requires every coherent sector to reach integer signal output energies. Indeed the warning is a sum of nonnegative squared norms, and different totals remain orthogonal even after projecting on output signal energy. The pullback of the fractional output projector in this sector is bounded above by $I-|v_\ell\rangle\langle v_\ell|$. After the first signal measurement, for any such block-diagonal test the input in that sector is the diagonal matrix of the $z_{\ell k}$. Taking traces gives the bound above.

To attain it send $v_\ell$ to a signal frequency $d-1$ and the orthogonal directions to frequency $d-1+1/2$ with separate labels. Give the supply the complementary energies $B_0+\ell$ and $B_0+\ell-1/2$, respectively. This is an isometry in every sector, extendible with spectator modes. The signal gains k or $k+1/2$ in the sequential protocol. Its supply loses the matching amount on each supported transition. The undisturbed output signal has energy $d-1$ with certainty. The entire complex scan follows by moving the final phase onto this state, just as in 89H. The construction uses no discarded outcomes or cross-sector interference.

### Removing assumptions

* **Stationary independent supply.** Tracing out a stationary source after a total-energy-conserving interaction makes the induced signal operation time-translation covariant. More directly, a term connecting two different signal input energies paired with the same supply energy connects different totals. Its trace against an output energy projector vanishes. Consequently the interferometric weights equal the sequential weights for every converter, even with signal coherence. Only a phase reference during the conversion could change this conclusion under independence.
* **Partial phase loss.** For the same converter, replace the supply by a mixture containing a fraction $\lambda$ of its energy-dephased state. Input populations are unchanged. The sequential rate stays F, and the one-turn warning becomes $\lambda F$ in the construction. At $\lambda=.17$ and the four-level optimum it is .06640625. With any strictly positive dephased fraction, demanding *exact* silence again would force zero fractional sequential rate. This discontinuity makes experimental tolerance important.
* **Correlated input.** Use a coherent sum of $|k\rangle_{\rm signal}|j=k\rangle_{\rm supply}$ with weights $p_k$ in squared magnitude. Both marginals are stationary, but there is one joint sector with all the relative phases. The same construction attains $F_\infty$. Independence was essential. Scrambling the two parts together leaves that coherence intact. Scrambling one part alone removes it.

## The finite optimum and the closest prior result

For two equal input weights,
$$
 F=\sum_{j=0}^{N-2}\frac{q_j q_{j+1}}{q_j+q_{j+1}} .
$$
Zero denominators contribute zero. Exactly **twice** this expression is [Zhang and Jennewein's fixed-number information ratio, Eq. (C13)](https://arxiv.org/pdf/2501.16670#page=14) with their fixed total $N-1$. Their physical problem is long-baseline telescopy. Their finite cosine bound, large-size comparison and sine-shaped reference precede this application. See the [protocol](supplygrid-protocol.md).

For N=4 symmetry and concavity allow $q=(u,v,v,u)$ with $u+v=1/2$. Indeed $xy/(x+y)$ is concave as a linear term minus a quadratic divided by a positive linear term. Averaging a profile with its reversal cannot hurt. The objective becomes $4uv+v/2$. Its maximum is $25/64$ at $v=5/16$. The uniform choice achieves $3/8$. The squared-sine reference gives about .38090. It wins asymptotically and need not be the exact finite optimum.

## Sharp large-size penalty without a smoothness assumption

Fix any finite d and strictly positive p. Put $\mu=\sum_k k p_k$ and $C=\sum_k p_k^2(k-\mu)^2$. Then
$$
 \lim_{N\to\infty} N^2\left(F_\infty-\max_q F(p,q)\right)=4\pi^2 C .
$$
The maximum includes arbitrarily rough and sparse distributions in the N-position interval. For binary equal weights this reproduces the leading coefficient $\pi^2$ for $1-2\max F$ in the normalization of [Eq. (15)](https://arxiv.org/pdf/2501.16670#page=4). That comparison uses a smoothness condition in its derivation. We prove the leading limit here, with no claim of a uniform cubic remainder or of uniqueness of a limiting optimizer.

**Lower bound on the penalty.** Let $D=F_\infty-F$, $c_k=p_k(k-\mu)$ and $A_k=p_k(c_k-\sum_i p_i c_i)$. Then $\sum A_k=0$, $\sum kA_k=C$ and $\sum c_k^2=C$. For any real sequence f, complete the square in each row against the vector $f(\ell)c$. This yields
$$
 D\ \ge\ \sum_{j=0}^{N-1}q_j
 \left[2\sum_k A_k f(j-k)-C\sum_k p_k f(j-k)^2\right].
$$
Indeed $t_\ell c\cdot(r_\ell-p)=\sum_k A_k q_{\ell+k}$, also valid with both sides zero for empty rows. The only sampled points are between $1-d$ and $N-1$.

Set $L=N^{4/5}$, $\kappa=\pi/(N+2L)$ and $f(y)=2\kappa\cot(\kappa(y+L))$. For large N the sample interval stays at distance at least $L-d$ from the poles. There $f=O(L^{-1})$, $f'=O(L^{-2})$ and $f''=O(L^{-3})$, uniformly. Taylor expansion of the **test function alone** makes the bracket
$$
 C[-2f'(j)-f(j)^2]+O_{p,d}(L^{-3})=4C\kappa^2+O_{p,d}(L^{-3}).
$$
Total mass is one and $N^2/L^3\to0$. This proves the lower limit for every sequence of competing populations. There was no expansion of a possibly tiny denominator.

**Matching construction.** Use $q_j=2\sin^2(\pi(j+1)/(N+1))/(N+1)$. Write $D_\ell=\sum_k p_k^2(q_{\ell+k}-t_\ell)^2/t_\ell$ for a nonempty row. At $\ell/N\to s$ in the open unit interval, expanding this particular profile $Q(s)=2\sin^2(\pi s)$ gives
$$
 N^3D_\ell\ \longrightarrow\ C\,Q'(s)^2/Q(s)=8\pi^2 C\cos^2(\pi s).
$$
For domination, the square roots of the q's, extended by zero, have adjacent differences $O(N^{-3/2})$ even at the ends. In a row write $m$ for their maximum. Each $|q_{\ell+k}-t_\ell|$ is at most $O_d(m N^{-3/2})$ and $t_\ell\ge(\min p_k)m^2$. Thus $N^3 D_\ell$ is uniformly bounded. Integrating the piecewise constant row functions, with only a bounded number of boundary rows, gives $N^2D\to4\pi^2C$. This completes the proof.

## Checks and proposed apparatus

Run **python3 -B LocalExchange/supplygrid.py** in the [replay environment](README.md#replay). No random samples. A direct QR construction in the joint space checks every nonzero transition for total energy conservation, propagates both orders of the delay and calculates the sequential and scrambled rates separately. Across the retained configurations scan errors stayed below $2\times10^{-15}$. The scalar optimizer minimizes the convex function $V=1-F$, a sum of quadratic-over-linear terms. For positive q, convexity and homogeneity give $V(q)-\min_j(\nabla V)_j$ as an upper bound on suboptimality. Numerical values stayed below $6\times10^{-10}$ after refinement. These are floating-point checks. The N=4 optimum and the large-size limit have separate proofs. The deliberately uneven four-level input and the rough references stress the assumptions.

**One blinded comparison.** Prepare the equal binary input and the optimized four-level supply. Use the specified fixed converter. Independently control whether the supply is phase locked or uniformly randomized relative to the signal before each launch. Compare one complete turn on the signal and read both interferometer ports. Classify as scrambled above $25/128$ warnings per launch. Predictions are 0 and $25/64$. With absolute probability bias at most .02, 49 independent launches give either error below 5% by Hoeffding. This tests the specified pair, conditional on calibration. The other profiles are exploratory calculations.

Calibrate signal levels, relative phase and energy conservation independently. Check the half-step supply states exist, the output labels have no unaccounted energy, the supply has no initial correlations with the signal, and the reference drive cannot compensate the scrambling. Keep all triggers and charge ambiguous readouts against the bias budget. Use separate runs for energy-resolved inputs and outputs. Measuring the supply first on the coherent runs could itself destroy the effect. Failure would challenge this implementation and its phase reference.

**Assessment.** Accounting for the supply restores inference from phase to sequential energy for stationary independent supplies. Conservation by itself leaves a loophole with coherence. The sector geometry states exactly how large it can be. Ordinary quantum projection gives the same prediction. The apparatus assumes a common energy per angular frequency, half-step output channels and a detection rule. None of those follows from a time distance or an encoding on a boundary.
