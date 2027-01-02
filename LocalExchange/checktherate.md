# 86M · What a perfect optical movie cannot calibrate

[Index](README.md) · [Prior work and test design](checktherate-protocol.md) · [Program](checktherate.py) · [Data](checktherate-data.csv) · [Coherence matrices](checktherate-trials.csv) · [Synthetic gates](checktherate-records.csv) · [Replay](README.md#replay)

**The optical calibration fails.** Even a perfect movie of the mean intensity and every first-order interference measurement can miss an arbitrarily large increase in the frequency range of the joint quantum state. The optimized [timing test](beststop.md) has a real mathematical gap, but it depends on a strength bound that ordinary spectroscopy of the wave cannot supply.

For a simpler source check, put a beam splitter before the unknown apparatus and keep both counters' reports, including zeros. This is the established autocorrelation approach. It brings its own assumptions about the input and detectors.

![Vacuum mixed with larger pulses reproduces all the mean powers. Conditioning the meter on the other detector's silence adds information](checktherate.png)

## Two preparations that every passive first-order test confuses

Compare one photon in a chosen mode $u$ every time with $m$ photons in that mode with probability $1/m$ and vacuum otherwise. They have identical mean occupation one, zero mean field, zero anomalous second moments and the same ordinary one-particle coherence matrix $uu^\dagger$. Any passive linear apparatus sends the same matrix to $Uuu^\dagger U^\dagger$ in both cases. Including delays or a known independent coherent reference leaves all mean powers identical. So do unequal-time first-order correlations under the same passive evolution, since they apply the corresponding linear maps on the two arguments. This does not include the distribution of individual intensities or higher correlations.

In particular choose a two-mode rotation with centered one-particle frequencies $\pm1$, each with weight one half on the launch. The occupied $m$-particle generator is the sum over particles. Both $+m$ and $-m$ occur with positive weight $2^{-m}$ in that sector. The occupied half bandwidth can be arbitrarily large. This defeats any attempted certification of [86I](fringecost.md) from such first-order optical records alone, even including the exact source mean. Knowing the entire one-particle transfer matrix does not repair it.

## Compare a quiet exit with an ordinary click

Tap a reproducibly prepared single occupied input **before** the unknown dynamics. Verify vacuum in the other port. In the quantum benchmark each photon is recorded at A with probability $a>0$, at B with probability $b>0$, or lost with probability $1-a-b$. The multinomial law follows from the passive transformation of a single occupied creation operator with vacuum auxiliaries. Phase coherence between different total numbers is invisible to these readings.

Let $J,K$ be the counts at A and B. Choose a nonnegative weight $W(J)$ with $W(0)=0$ and $W(1)=1$. Record zero on a miss. With a linear meter $W=J$,

$$
\frac{\mathbb E[J\,\mathbf1_{K=0}\mid n]}{\mathbb E[J\mid n]}
=(1-b)^{n-1}.
$$

Designate one recorded photon at A. All other photons must avoid B. This is the unconditional weighted version of the [zero-photon subtraction](checktherate-protocol.md) identity. Mixing with weights proportional to $n\Pr(n)$ gives a lower bound on the single share of the mean, $f\ge [R-(1-b)]/b$ for the measured ratio $R$. A ratio estimate needs a denominator and tail errors.

For a bounded meter $W=\min(J,L)$, $L\ge2$ integer, the same upper bound $(1-b)^{n-1}$ holds at fixed $n$. Under weighting by $J$, replacing it by $W$ tilts by the nonincreasing function $W/J$. At fixed $J=j$, the conditional quiet probability $(1-b/(1-a))^{n-j}$ increases with $j$. Their covariance is nonpositive. In particular the sharp multiple ceiling is $c=1-b$, attained at $n=2$.

If the meter can report **only a click**, use $W=\mathbf1_{J>0}$. Now the sharp ceiling for $n\ge2$ is

$$
c=1-\frac{2b}{2-a}.
$$

For two photons divide $2a(1-b)-a^2$ by $2a-a^2$. For three or more use the same tilting argument to bound the ratio by $(1-b)^2$, which is at most $c$ because $(2-b)(2-a)\ge2$ when $a+b\le1$.

In all these cases the directly measurable linear score satisfies

$$
\mathbb E[W(J)(\mathbf1_{K=0}-c)]\le a(1-c)\Pr(n=1).
$$

This tests **probability per launch**, including vacuum. With clicks at a balanced lossless splitter, averaging the two normalized orientations gives the probability of a solitary click minus that of a coincidence. This is also the average of the two Eq. (8) orientations in [Sekatski et al.](https://arxiv.org/pdf/2112.11370#page=3). We have no reason to introduce a novel source mechanism to explain this test.

## One calibrated comparison and an important failure

For a prospective click experiment bound $a,b$ independently between 0.39 and 0.41, including path loss, within-gate efficiency and the splitter calibration. Set $c=1-2(0.39)/(2-0.39)$. This is conservative for all allowed parameters. Keep a preselected orientation and 10,000 independent gates. Subtract 0.005 for total upward score bias from dark counts, cross-talk, residual dead time and window errors and $\sqrt{\log(100)/20000}$ for one-sided 1% statistical error. The score has range length one. Reject zero single probability if the remainder is positive. Divide a positive remainder by $0.41(1-c)$ to lower-bound the single probability. Separately bound uncertainty in all calibration claims. Any gates of unknown status must be scored adversely or the test left open.

The [synthetic gate table](checktherate-records.csv), seed 8613, gives a lower bound of 0.5875 for a mixture with true single probability 0.70. Vacuum mixed with pairs gives zero. Sending one photon into **each** input of a balanced splitter produces bunching and no coincidences. The formula then gives an impossible lower bound above one. This is a setup violation. Verify the spare input, spectral and timing acceptance, detector recovery and the common trigger independently. A real experiment needs these checks before interpreting the witness.

The program compares Fock-space rotations followed by loss with direct multinomial probabilities through occupation 22 and checks the complete two-mode coherence matrix up to occupation 17 to $10^{-8}$. Count simulations have sampling uncertainty. The matrix identity has no sampling step.

A counter can still miss rare bright pulses as a source of **mean action**. For instance replace a fraction $\epsilon$ of single launches by pulses of size $m$. A finite gate record differs from the single-only source with probability at most $N\epsilon$ by coupling the $N$ launches. Yet the single share of the mean is $(1-\epsilon)/(1-\epsilon+m\epsilon)$, arbitrarily small. Inferring it requires an independent upper bound on total mean or a tail guarantee. This distinction is essential to the comparison.

**Decision.** For the narrow source question, use the existing two-counter method unless the collective speed bound is independently motivated. The physical origin of single-photon responses remains an open question. Neither linear optical evolution nor a click inequality derives a universal action unit.
