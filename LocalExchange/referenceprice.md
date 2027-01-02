# 82U · The price of a finite phase reference

[Index](README.md) · [Prior work and test design](referenceprice-protocol.md) · [Program](referenceprice.py) · [Data](referenceprice-data.csv) · [Sectors](referenceprice-sectors.csv) · [Checks](referenceprice-checks.csv) · [Precision](referenceprice-precision.csv) · [Thresholds](referenceprice-thresholds.csv) · [Asymptotic](referenceprice-asymptotic.csv) · [Trials](referenceprice-trials.csv) · [Replay](README.md#replay)

When we ask a detector to rule out one phase of a light pulse, what supplies the comparison wave? With an unlimited reference, a pulse with half a photon on average permits **zero** wrong exclusions. With reference light averaging 64 photons, even an ideal joint measurement makes **274 errors per million** launches. It still beats the [separate-reading floor](pulsecut.md) of 2,237 per million.

The surprise is where the mistakes come from. An empty signal and reference would certainly give no phase information, but their joint probability here is below $10^{-28}$. Most mistakes come from launches with dozens of photons. Interference reveals relative phase. The number of opportunities to see it fluctuates even with perfectly set powers.

![Optimal wrong-exclusion rate against reference power, and the contribution of individual total photon numbers to the error at reference mean 64](referenceprice.png)

## What changes in the proposed test

Retain two equal halves of a signal of total mean $\mu=0.5$, independent uniform labels and a compulsory excluded label on **every** launch. A joint receiver can coherently recombine the halves in their known pulse mode. It also receives a same-frequency reference of mean $R$. There is no other phase standard. Compare against separate readings with classical communication, which we even allow an ideal phase reference. Giving the comparator that extra capability makes the earlier lower bound conservative. The finite reference contains no independent label information.

Keep the rule of at most one mistake or missing answer in 2,992 trials to reject the separate-reading class. At the stipulated absolute rate uncertainty 0.000020, its largest rejection probability remains below 1%. Here is the probability of rejecting it when the optimized **joint** receiver operates with that same adverse allowance.

| Reference mean | Ideal wrong exclusions per million | Power |
|---:|---:|---:|
| 8 | 5,463 | 0.00013% |
| 32 | 800 | 29.70% |
| 64 | 274 | 77.98% |
| 128 | 79.6 | 96.35% |
| 256 | 17.5 | 99.42% |

The raw crossing is at $R\simeq15.404$, or 15.612 allowing the two biases in opposite directions. **About 205** reference photons on average are needed for 99% power with the unchanged test, over 400 times the signal budget. See [threshold brackets](referenceprice-thresholds.csv) and [binomial risks and simulation](referenceprice-trials.csv). Higher power cannot worsen the optimum because spare reference light can be split off into vacuum and discarded. This justifies bracketing the crossings. The thresholds are calculated design points, without an experiment or fitted records. The prespecified $R=64$ misses the power goal.

Calibrate both mean numbers at the input to the apparatus, their relative phase stability and their joint intensity fluctuations. Test mode matching, phase leakage to other devices, purity, independence, dark responses, number resolution and the actual sector measurements. A common phase randomization before a measurement already invariant under global phase is harmless. Independent randomization removes every relative phase and gives error $1/3$. Weak differential drift and bright reference leakage can invalidate the rate budget. Total-number resolution and arbitrary local control within a number sector are strong assumptions. The [qubit construction](onequbit.md) with ideal phase operations has yet to pay for them.

## Exact reduction

Take $\omega=e^{2\pi i/3}$, $t=R+\mu>0$ and $p=\mu/t$. The joint coherent amplitudes for phase $j$ are $e^{i\alpha}(\sqrt R,\sqrt\mu\,\omega^j)$. Average over the **common** angle $\alpha$. Equivalently, require the measurement effects to commute with total number. As in the [binary reference calculation](referenceprice-protocol.md), different total numbers lose their cross terms. Number $n$ occurs with probability $P_t(n)=e^{-t}t^n/n!$ independent of $j$. The conditional vector is
$$
 |\psi_{jn}\rangle=\sum_{k=0}^n
 \sqrt{\binom nk p^k(1-p)^{n-k}}\ \omega^{jk}|n-k,k\rangle .
$$
In this two-mode basis $k$ counts signal photons. The cyclic overlap and eigenvalues of the Gram matrix divided by three are
$$
 g_n=(1-p+p\omega)^n,\qquad
 q_{n\ell}=\Pr\{\mathrm{Binomial}(n,p)\equiv\ell\pmod 3\}
          =\frac{1+2\Re(g_n\omega^{-\ell})}{3}.
$$
Thus only three residue amplitudes per sector matter, even for large $n$. Resolving number first cannot hurt. Every allowed measurement acts blockwise, and recording the block can only decrease record affinities by Cauchy–Schwarz. Conversely any collection of sector measurements gives an allowed direct sum.

Let $a\ge b\ge c$ be the three sorted square roots of the $q_{n\ell}$ in each sector. The [known orbit exclusion formula](referenceprice-protocol.md) and [82O](sharedtriple.md) give two separate optima
$$
 E(\mu,R)=\frac13\sum_n P_t(n)[a-b-c]_+^2,\qquad
 F(\mu,R)=\sum_n P_t(n)\max\{|g_n|,a^2-bc\}.
$$
Here $E$ is the probability of a wrong exclusion. $F$ is the best mean unsquared pair affinity on complete reports. The measurements may differ. Each sector admits the symmetric optimum for worst pair too. The equality of block weights across inputs is essential in these averages.

For $a>b+c$ a Fourier measurement with the two smaller residue amplitudes given opposite sign to the largest realizes the first formula. For $a\le b+c$ use the three exclusion outputs of 82O. Their columns need only the specified Gram. For a single tailored pair the affinity optimum is $\sum_n P_t(n)|g_n|=\exp(|R+\mu\omega|-t)$. At $(\mu,R)=(0.5,64)$ the separate-pair value is 0.473062, the shared optimum 0.474410 and the best [static passive](passivephase.md) value 0.606531. Even unlimited reference power leaves a distinction between general positive effects and ordinary passive optics.

### Which numbers matter

For $0<p<1$ write
$$
 \rho=|1-p+p\omega|=\sqrt{1-3p(1-p)},\qquad
 n_*=\frac{\log 2}{-\log\rho}.
$$
The exclusion cost is positive exactly for $n<n_*$ by the [circulant criterion](referenceprice-protocol.md) or the factorization in 82O. Thus **the error sum is finite**. At reference mean 64 and signal mean 0.5, $n_*=59.3805$. Every total of 60 or more allows perfect exclusion. The highest error contribution occurs at 50. Near the cutoff the conditional errors are already small.

Exchanging signal and reference maps $k$ to $n-k$, permuting the residues. Both scores are symmetric in the two powers. With matched powers $\rho=1/2$ and only the vacuum contributes to error. Then $E=e^{-2\mu}/3$ and $F=e^{-\mu}$, coinciding in affinity with passive optics. With either input empty the scores are $1/3$ and 1, respectively. At fixed $\mu$ as $R$ grows, $n/t\to1$ in probability and $g_n\to e^{\mu(\omega-1)}$. Bounded continuity recovers the ideal-reference values.

The impossibility of **exact** zero has wider scope. Let an independent reference state have nonnegative integer number, arbitrary degeneracies and a smallest occupied number $m$. In the sector of total number $m$, the signal must be vacuum. Positivity removes cross terms involving reference sectors of zero population. This block has the same state for all phases and contributes at least $e^{-\mu}\Pr_{\rm ref}(m)/3$. The argument also covers any normalizable number distribution on these levels. It does not bound performance uniformly over references or apply to a source correlated with the label through another path.

## Rate at bright reference power

Fix $\mu>t_*=2\log(2)/3$ and put $h=t_*/\mu<1$. There is a sharper result than convergence,
$$
 E(\mu,R)=\Theta_\mu\left(R^{-5/2}
           e^{-R(1-h+h\log h)}\right),\qquad R\longrightarrow\infty .
$$
Expanding $-\log\rho$ gives $n_*=hR+O_\mu(1)$. At $n=n_*$ the limiting triple has strictly positive unequal residue probabilities, those of a Poisson variable of mean $t_*$. In a fixed neighborhood in $n/R$ the factorization
$$
 4\rho^{2n}-1=3[a^2-(b+c)^2][a^2-(b-c)^2]
$$
has the second factor bounded away from zero. Hence just below the cutoff, $a-b-c$ is comparable to $(n_*-n)/R$, with positive constants depending on $\mu$. Further below, the upper bound of this form continues by boundedness.

Take $m=\lceil n_*\rceil-1$. By Stirling's bounds $P_t(m)$ is of order $R^{-1/2}\exp[-R(1-h+h\log h)]$ because $m=hR+O_\mu(1)$. Moving down by $j$ multiplies that mass by at most $(m/t)^j$, geometrically summable even after multiplication by $(1+j)^2$. This gives the upper bound. The term $m-1$ alone has comparable mass and conditional error bounded below by a constant times $R^{-2}$, giving the lower bound even when the last contributing sector is almost exactly at threshold. The constants need not be uniform as $\mu$ approaches $t_*$. The [rate table](referenceprice-asymptotic.csv) shows slow convergence at 0.5. Use the finite sum for the actual design.

## Reproduction and limitations

Run `python3 LocalExchange/referenceprice.py` in the [recorded environment](README.md#replay), seed 82021. Full binomial amplitudes, conditional measurement matrices and a separate Fourier transform of the overlaps check 1,449 sectors. Direct evaluation of the Fourier formula at zero signal fraction gave spurious residue weight of order $10^{-16}$ and error $7.02\times10^{-9}$ after taking square roots. This failed the tolerance. [Keeping exact support](referenceprice-precision.csv) at the endpoints restores [agreement](referenceprice-checks.csv) to better than $10^{-12}$. The separate finite sum uses logarithms for rare events. The full score sums have discarded mass below $1.1\times10^{-14}$, distinct from floating-point error. The [sector table](referenceprice-sectors.csv) for the example covers 0 through 150. Trial uncertainty is confined to the 30,000 sampled experiments per setting.

The boundary between a useful geometric account and a new physical law remains clear. Number conservation and relative phase simplify the prediction to one binomial distribution per total number. This assumes the photon-number law and measurement probabilities. It does not derive either. The next question is whether a receiver with a small coherent memory can realize these sector optima when the eventual number is unknown at its first operation.
