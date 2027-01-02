# 85I · Three local messages suffice

[Index](README.md) · [Prior work and test design](threemessages-protocol.md) · [Program](threemessages.py) · [Data](threemessages-data.csv) · [Checks](threemessages-checks.csv) · [Trials](threemessages-trials.csv) · [Replay](README.md#replay)

Split a weak reference beam equally among the receivers. At each site mix it with the arriving light on a balanced beam splitter. Count the photons at the two outputs during the same gate.

| Counts | Send |
|---|---:|
| Exactly one on the left and none on the right | $+1$ |
| Exactly one on the right and none on the left | $-1$ |
| Everything else including no light | $0$ |

The observer adds all messages to get $S$ and counts nonzero messages to get $M$. **Choose the coherent wave if $S^2>M$.** For example, three plus signs, one minus sign and sixty zeros give $S^2=M=4$, a tie with no advantage either way. Four plus signs give $16>4$. Every launch counts.

At 64 sites, with 16 background photons in total on average and a reference averaging 17 photons, the rule selects the wave on **37.21%** of coherent trials versus **30.77%** of random-site trials. With only one background photon on average across all sites, a reference averaging one photon in total retains useful contrast even as the array grows. Replacing the zero messages by coin tosses spoils that limit.

![A finite reference scales with total thermal background. Replacing zeros with random signs destroys the dilute limit.](threemessages.png)

## Resource statement

Use the [same one-photon wave and dephased control](occupiedrefs.md), uniform across $n\ge2$ sites, independent thermal loss giving transmission $\eta$ and mean noise $0\le\mu\le L$ per returned mode. Reference and signal are independent. The reference budget $B$ is a bound on total **mean number of photons** available in the gate. Match its relative phases to the known mode, with an arbitrary common phase. Assume ideal number-resolving readout, or identical output loss already folded into the transmission, background and available reference. All operations respect total photon number at each site.

Let $D^*(B)$ be the largest alarm probability difference between coherent and dephased trials achievable with local operations and classical comparison under this restriction. Then

$$
 c_L\eta \min\left(1,\frac{B}{1+n\mu}\right)
 \le D^*(B)\le
 2\eta \min\left(1,\frac{B}{1+n\mu}\right),
 \qquad c_L=\frac{e^{-3}}{4(1+L)^4(2+L)} .
$$

The constant is conservative. The scaling also holds with arbitrary joint effects commuting with every local total. Thus the order of the reference budget needed for nonvanishing contrast at fixed nonzero transmission is **one plus the expected background photon count** for bounded per-mode noise. This concerns contrast between two signal preparations, not loss detection against vacuum or a prescribed near-perfect success rate.

**Upper bound.** The two returned states have a common positive part $(1-\eta/(1+\mu))\rho$ for the thermal blank $\rho$, by [85F](warmfront.md), also valid by taking the vacuum limit. Thus their distance is at most $\eta/(1+\mu)$. They commute with global signal number. Local-total averaging therefore removes any reference coherence between *different global* reference numbers. A globally empty optical reference makes the contrast zero. Nonvacuum probability is at most $\min(1,B)$, giving the bound $\eta\min(1,B)/(1+\mu)$. Combine with $\eta B/(n\mu)$ for $\mu>0$ from [85H](occupiedrefs.md). If $n\mu\le1$ use the first, otherwise use the second together with the absolute cap.

## A local construction

Use coherent states of mean $r=\min(B/n,1)$ at each site. They may all undergo the same random phase change. The optical measurement is [standard weak-field counting](threemessages-protocol.md). Only the signal occupations zero and one can contribute to a sign. In their basis the effects on the signal for the two signs, in aligned coordinates, are

$$
 E_\pm=\frac{e^{-r}}{2}
 \begin{pmatrix}r&\pm\sqrt r\\ \pm\sqrt r&1\end{pmatrix}.
$$

These follow by projecting the reference amplitudes for zero and one photon on the two equal splitter combinations. Both effects vanish on higher occupations and $E_0=I-E_+-E_-$. A site under a blank gives a nonzero sign with probability

$$
 z=\frac{e^{-r}[r(1+\mu)+\mu]}{(1+\mu)^2}.
$$

The signs are conditionally fair. For the thermal channel $\mathcal E$ the $1,0$ matrix element of $\mathcal E(|1\rangle\langle0|)$ is $\sqrt\eta/(1+\mu)^2$. One derivation differentiates the displaced blank for an infinitesimal coherent signal, using $\sqrt\eta[a^\dagger,\rho]$ and the difference of the first two blank weights. Its only contribution to the sign effects is therefore $\pm\sqrt w/2$ where

$$
 w=\frac{\eta r e^{-2r}}{(1+\mu)^4}.
$$

The zero report kills this term. In the coherent input minus the dephased input, only distinct ordered pairs of sites remain. All other sites see blanks. For a vector $x$ of reports let $P_0$ be its blank probability and $P_u,P_d$ its probabilities under the two signals. Thus for $z>0$,

$$
 P_u(x)-P_d(x)=P_0(x)\frac{w}{nz^2}\sum_{i\ne j}x_ix_j
 =P_0(x)\frac{w}{nz^2}(S^2-M).
$$

If $z=0$ the coherent advantage is zero. This explains the optimal rule for these messages. Unrecorded independent relative phase randomization kills the pair terms. The entire single-site marginal stays unchanged, as required by locality.

## Lower bound without a large-array approximation

The optimal contrast dominates the difference for any randomized alarm. Use $(1-\cos(t S))/2$. The blank characteristic function of one symbol is $f=1-z(1-\cos t)$ and $E_0[x_j e^{itx_j}]=iz\sin t$. Evaluating each ordered pair gives the contrast

$$
 \frac{(n-1)w}{2}\sin^2(t) f^{n-2}.
$$

Choose $1-\cos t=1/(1+nz)$ so that $\sin^2t\ge 1/(1+nz)$ and $f^{n-2}\ge(1-1/n)^{n-2}\ge e^{-1}$. With $B'=\min(B,n)$ we have $nz\le B'+n\mu$, $(n-1)r\ge B'/2$ and $r\le1$. This yields at least
$\eta e^{-3}B'/[4(1+L)^4(1+B'+n\mu)]$.
If $B\le n$, the last fraction $B'/(1+B'+n\mu)$ is at least half of $\min(1,B/(1+n\mu))$. Otherwise it is at least $1/(2+L)$. This proves the claim even for references much weaker than one photon per gate.

## Exact values and a failed simplification

Let $F_m=E[(S_m^2-m)_+]$ for $m$ fair signs. Then the contrast of the three-symbol rule is $w E F_M/(nz^2)$ with $M$ binomial of parameters $n,z$. For $m\ge2$ let $h=\lfloor(m+\sqrt m)/2\rfloor+1$. With $p_j$ the binomial mass for $m-2$ fair bits, conditioning on two signs in the ordered-pair sum gives
$F_m=m(m-1)(p_{h-2}-p_{h-1})/2$.
Set $F_0=F_1=0$. For fixed positive $r,\mu$, $F_m/m\to2\phi(1)$ by the central limit theorem and bounded standardized fourth moments, where $\phi$ is the standard normal density. The contrast approaches $2\phi(1)w/z$.

Replacing zero by a fair random sign changes the contrast to $w F_n/n$. When $r=1/n,\mu=1/n$, this vanishes, while the three-symbol rule stays useful. At 8,192 sites the computed contrasts are .0000354 and .12240 respectively. No filtering of unsuccessful gates was needed.

## Checks and experiment

Run **threemessages.py** per the index, seed 8509. The [small-system check](threemessages-checks.csv) constructs the output state using the single-site thermal channel on the matrix units, groups occupations above one, and contracts products of the three effects on every possible report through four sites. This grouping is exact for these effects. It tests common and independent phase changes, zero reference and the reduction to binomial probabilities at $10^{-9}$. [Larger calculations](threemessages-data.csv) use the second-difference formula. [Draws](threemessages-trials.csv) sample active sites and conditional sign counts directly from their probabilities without that formula. For $n=64,\mu=.25,B=17$ and 120,000 launches per arm, the simulated wave and dephased rates were .37138 and .30543 with marginal errors .00140 and .00133. All sampled marginals pass the six-error check.

Use that one 64-site setting for a primary test. Supply equal heralded waves, shuffle relative source phases in one arm, lock a common reference, fix the same timing gate and score every gate. Keep a separate blank control. A pulse laser or thermal light substituted for the heralded photon requires its own count law. Standard quantum optics predicts a .06440 difference here. Use 50,000 independent trials per arm and a two-sided .001 Hoeffding tolerance .01233. Check mode alignment and independently bound total uncertainty in the difference to .01 before use. Include source contamination, bath correlations, splitter imbalance, unequal losses, dark events, unresolved double counts, dead gates and clock drift. For instance an upper bound on the probability any site reports the wrong symbol bounds the alarm error for that arm. Reject the calibrated model only beyond the sum of the tolerances. This is a demanding instrumental error budget across many sites. A larger observed variation in loss or timing makes the comparison inconclusive.

The reference can be split from an ordinary beam. The proof assumes the signal photon, a stable relative phase pattern, calibrated photon counters and later communication. It explains a resource tradeoff within quantum optics. It does not generate the photon or the counters.
