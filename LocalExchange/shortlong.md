# 84I · Short and long phase checks

[Index](README.md) · [Prior work and test design](shortlong-protocol.md) · [Program](shortlong.py) · [Data](shortlong-data.csv) · [Perturbations](shortlong-checks.csv) · [Signs](shortlong-signs.csv) · [Precision](shortlong-trials.csv) · [Replay](README.md#replay)

**A short ruler catches a kink. A long ruler catches a bow.** A dial reading repeats every full turn. A kink can fool every long check by moving the answer one whole turn. A gentle bow can fit every short check within the meter error. Together the checks constrain all the tones, with no extra penalty for using more of them.

![A single wrong phase and a gradual bend on a 65-tone grid pass opposite families of tests.](shortlong.png)

This gives a finite version of [the moving ruler](bendtest.md). It comes with a real loss of information. On isolated frequencies we can determine the phase only up to an independent sign on each line.

## Instrument and claim

Use the same real gate, reciprocal line, quadrature launches and signed transfers as [84F](returnlines.md). Take $x_j=1+2j/N$, $0\le j\le N$, even $N\ge4$. Here $N$ counts frequency intervals, unrelated to the original action variable. Allow any nonzero values $H_j$ with conjugation at negative frequencies. No interpolation is assumed. Set $D_j=2\arg H_j$ modulo $2\pi$.

* At every interior $j$ test the argument of $Q_{j+k,j}/Q_{j,j-k}$ for $k=1$ and for $k=\min(j,N-j)$. Here $Q$ uses the actual tones at the indicated indices. Each comparison uses a common gate harmonic. Its predicted argument is $D_{j+k}-2D_j+D_{j-k}$ modulo $2\pi$. Require angular errors from zero at most $\delta<\pi/5$.
* Compare each tone above 1 with tone 1 in both directions. Require $|\log(|Q_{j,0}|/x_j)|\le\eta$. Index 0 is the lowest **positive** tone.
* On physical frequencies $1,2,3$ require the [folded product](returnlines.md) within $\gamma$ radians of $+i$ in direction. Its argument is $2D_0-D_{N/2}$.

There are at most $3N-1$ scalar checks including duplicates. This counts computed residuals, not launches. For **true** residuals within these bounds, there exist one real delay parameter $\tau$, signs $s_j\in\{-1,1\}$ and a positive $c=|H_0|$ such that
$$
 H_j=s_j c\sqrt{x_j}\exp(i(\pi/4+\tau x_j))\exp(u_j+iv_j),
 \quad |u_j|\le\eta/2,\quad |v_j|\le\delta+\gamma/2 .
$$

## Why the turns cannot accumulate

Choose any lifts $f_0,f_1$ of $D_0,D_1$. Continue recursively by making every real second difference equal the principal short reading. This lifts every $D_j$ because the measurements obey the modular difference identity. Hence $|\Delta^2 f_j|\le\delta$ at every interior index, where $\Delta^2$ is the centered second difference.

On the left half put $h_j=f_0+f_{2j}-2f_j$, including $h_0=0$. The endpoint checks give $h_j=r_j+2\pi n_j$, $|r_j|\le\delta$, with integral $n_j$. In particular $n_0=n_1=0$ because $h_1$ is a short check. At every interior point of this half,
$$
 |\Delta^2 h_j|\le 4\delta+2\delta=6\delta .
$$
Indeed a stride-two second difference is the sum of three stride-one second differences with weights $1,2,1$. Also $|\Delta^2 r_j|\le4\delta$. Thus $|2\pi\Delta^2 n_j|\le10\delta<2\pi$. Integer second differences vanish, and both starting values vanish, so every $n_j=0$. Reverse the indices for the right half. This applies [modular differencing](shortlong-protocol.md) to the endpoint comparison itself. The sufficient cutoff is not claimed optimal.

All long differences are now small on the real line. Subtract the chord joining $f_0,f_N$. At a largest absolute discrepancy $M$, the endpoint check gives $2M\le M+\delta$. The chord thus misses by at most $\delta$. As in [84H](bendtest.md), the folded test fixes its intercept to within $\gamma+\delta$ modulo $2\pi$. Halving gives the phase estimate and leaves a sign per line. The magnitude follows from each direct ratio. The proof is an existence bound on the device response, without integrating noisy observations as if exact.

## Broken controls

* Add $\pi$ to the doubled phase at index 1 alone. An endpoint comparison sees that change at the midpoint with weight $-2$ or misses it, since its free endpoint has even index. The fold is unaffected. Short comparisons see $\pi$ next door.
* Add $\pi(2t-4t^2)$ with $t=j/N$. The fold still agrees. Short errors are $8\pi/N^2$, just 0.00614 at $N=64$. An endpoint check at $t=1/4$ gives magnitude $\pi/2$. The largest wrapped endpoint residual at 64 is 3.037.
* Replacing both $H_j$ and the reciprocal line $g_j$ by $s_jH_j,s_jg_j$ preserves every transfer, since the factors $g_jH_j$ and $g_j/H_j$ are unchanged. This includes both input signs. [526,338 entries](shortlong-signs.csv) remain identical in the largest test. A phase oscillation proportional to $\sin(2\pi Nt)$ is also invisible on the grid.
* Removing the folded test leaves a constant rotation free. A sign change of the time orientation passes all unsigned tests.

## Realistic use and replay

Take simultaneous error allowances 0.01 for log ratios and 0.02 for phases. Suppose repeated blocks give independent, centered sub-Gaussian residual errors with proxies 0.02 and 0.04 respectively, plus separately bounded biases 0.003 and 0.006. This requires validated phase readout without slips near the chosen null and a signal floor. Use circular residuals with a branch fixed locally about the prediction. For tolerance $a$, bias bound $b$, proxy $\sigma$ and $M=3N-1$, take
$$
 B=\left\lceil2(\sigma/(a-b))^2\log(2M/0.05)\right\rceil
$$
blocks, using the larger requirement across residual types. A union bound needs no independence between comparisons within one block. At 65 tones [146 full blocks](shortlong-trials.csv) suffice under this noise model. Reject the exact comparator if any observed residual exceeds its allowance. If all pass, add the allowances to the observations before using the theorem. At worst this gives 0.01 log magnitude and 0.06 radians in phase at 95% simultaneous coverage under the stated assumptions. A failed check could also indicate a changed line or a mismatched converter.

[Run the program](README.md#replay) with seed 8409. Direct complex transfers, an independent lift and the proof bounds agree to $10^{-8}$ over five grids, large delays, sign flips and [150 randomized perturbations](shortlong-checks.csv). Counts of simulations are unrelated to the prospective sample size.

**Decision.** Retain this as a finite calibration of the wave model. The same prediction follows from classical coherent conversion. It supplies neither a scale of action nor a rule for selecting one detector. Return to the original multiple-port experiment and ask which pair of meters should share a nearly tied transfer.
