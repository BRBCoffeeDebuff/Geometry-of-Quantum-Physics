# 64I · What can two meters hide by saving energy?

[Index](README.md) · [Prior work and test design](sixaxes-protocol.md) · [Program](sixaxes.py) · [Data](sixaxes-data.csv) · [Stocks](sixaxes-stock.csv) · [Controls](sixaxes-trials.csv) · [Replay](README.md#replay)

A half-full meter can spend yesterday's light. Give each of two meters half a unit today, and let the one that saved a half spend one. Tomorrow they switch roles. A random first spender makes **each** short-path result look fair. On the longer path the whole unit reaches the minus port, which can pay it immediately. A blank changes neither account. The stock simply waits.

This applies [30Q's alternation](../Absorption/balance.md) to [64H's two settings](minpower.md) at a short phase of $\pi/2$. Both measured single-launch summaries are always one on lit gates. The inferred minimum supply would be $4/3$, although each lit pulse supplies one. The [two possible histories](sixaxes-stock.csv) use no outside work for the payments after preparation, no exchange and no discarded energy. The local meters can distinguish the short input (a half) from the long input (one or zero). Their initial fills are correlated. A powered implementation would have to meter controls as well. **Simply adding up 64H over launches fails.** Repeated short results alternate, so this example fails the independent-photon sequence test.

## Change what the instrument does

After the pulse is committed, point a polarization analyzer randomly along one of three perpendicular axes on the polarization sphere. Flip a fresh coin to decide which of its beams physically enters meter A. Meter B receives the other. Do this anew on every launch. Do not relabel existing readings in software.

A continuous wave can have a strong imbalance on one axis. It cannot have a full imbalance on all three. A single absorbed quantum can give the full payment to one meter every time. Even if the receiver saves energy for later, the discrepancy it can hide in a **sum** is limited by how much fits inside at the beginning and end.

![Polarization randomization produces narrower block totals for an adaptive classical wave. Larger blocks dilute storage errors.](sixaxes.png)

## The three projections

Use the energy of one nearly monochromatic excitation as unit. In common energy coordinates let the two transverse fields be $u,v$, possibly vectors of unresolved modes. Put
$$
 T=\|u\|^2+\|v\|^2,\qquad
 s=(2\Re\langle u,v\rangle,2\Im\langle u,v\rangle,\|u\|^2-\|v\|^2).
$$
Cauchy–Schwarz gives $|s|^2\le T^2$. Apply the same signed analyzer on every mode. For its fresh direction $a$ uniform over $\pm e_1,\pm e_2,\pm e_3$, the physical incident difference $D=a\cdot s$ has conditional mean zero and conditional second moment $|s|^2/3$. This is the familiar Stokes sphere. The axes are directions of analysis, with the circular axis included. They are not three spatial propagation directions.

The source and stores may depend on the entire past. Condition on all of that and the present field **before** drawing the new direction. Earlier increments drop out of the cross terms. Writing $\mathbb E_0$ for expectation given the block's start, we obtain
$$
 \mathbb E_0\left(\sum_{j=1}^n D_j\right)^2\le
 \tfrac13 \mathbb E_0\sum_{j=1}^n T_j^2 .
$$
The factor is optimal even without adaptive control, by any pure Jones input. More generally the largest eigenvalue of $\mathbb E aa^\top$ replaces $1/3$ for any centered direction law. Trace one makes $1/3$ best possible. A uniform tetrahedron has the same first two moments.

At each meter include incoming energy, the change of its store in $[0,K]$, and every other supply or drain, including flows between launches. For measured block difference $S$, the two stock changes cost at most $2K$ in total. Bound the absolute combined imbalance from other flows and read errors by $\epsilon n$. Include losses, recovery work, background, missed readings, timing errors and any untracked transfer between meters (twice its amount). With $d=2K+\epsilon n$,
$$
 W=\min\{6,(|S|-d)_+^2/n\},\qquad
 \boxed{\mathbb E_0 W\le \mathbb E_0\sum_j T_j^2/(3n).}
$$
Only **net** stock changes telescope. This version needs an allowance for waste, unlike the instantaneous bound. Store capacity concerns energy available to the readout, including hidden reserves. Without a limit on untracked flows the test loses force.

## One experiment and its failure modes

Keep all gates. Take 10,000 consecutive blocks of 256, $K=2$, $\epsilon=.003$, and require the conditional block mean of $T^2$ at most 1.02 from independent calibration. Verify equal signed analyzer probabilities and correct optics or include their error. The wave ceiling is .34. Reject for mean score above .45. Conditional Hoeffding for bounded scores gives false rejection at most $\exp[-2(10000)(.11)^2/36]<.0013$, plus the risk of erroneous calibrations. No reset or independence of blocks is assumed for this bound.

With one quantum of unit energy per launch, a genuine polarization measurement and complete absorption, the signed energy difference is a fair unit step, regardless of the input polarization, after physical randomization. Uniform independent capture $\eta$ adds zeros with probability $1-\eta$. A conventional random indivisible particle has this same unconditional prediction. A release from an uncounted power supply also escapes the test. The alternative calculations assume faithful readings. A loss event on the quantum side suppresses a step. Unobserved losses in a proposed continuous supply must separately respect the stated budget.

| Independent capture | Mean score at 256 | Upper bound on missed rejection |
|---|---:|---:|
| 100% | .59654 | .0000066 |
| 99% | .58929 | .000021 |
| 85% | .48871 | .436 |
| 70% | .38132 | 1 |

Run **python3 -B sixaxes.py**. Convolution and Fourier inversion agree in total absolute error below $10^{-10}$ for the [walk distributions summarized here](sixaxes-data.csv). The held-out 64-launch design misses the threshold even at full capture. In the [simulation](sixaxes-trials.csv) with seed 64009, explicit complex two-port matrices and adaptive polarization give .131 with zero actual storage use. Favoring the input axis 90% of the time gives .527. Revealing the direction in advance lets the source always direct the wave to A.

The most important control keeps the **mean** energy one. Launch three units with probability one third, otherwise launch nothing. A fixed linear polarization gives .596 in simulation, close to the photon example, by raising the second moment to three. This defeats a mean-only substitution in this score. Its total energy record differs from the target. An independent second-moment calibration on hypothetical underlying pulses is a significant weakness. The next task is to use the records themselves to detect bursts.
