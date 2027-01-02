# 63Z · A single delay permits groups of counts

[Index](README.md) · [Prior work and test design](clusters-protocol.md) · [Program](clusters.py) · [Data](clusters-data.csv) · [Mesh](clusters-steps.csv) · [Trials](clusters-trials.csv) · [Replay](README.md#replay)

Split a pulse, read both counters and add their reports. Repeat with the whole pulse going to one counter. Suppose every entry in the two histograms agrees, however we shape the pulse. Have we discovered that each event makes exactly one report?

**No.** A meter that sometimes gives two reports for one initiating event can pass this test exactly. There is a useful positive result. With the same observer symmetry as in [63V](onepath.md), the entire count distribution must have the statistics of independent groups. The expected number of groups is proportional to wave action. There is a short test of whether every group gives just one report.

![The first three models preserve the count law after splitting, including two with extra reports. A saturating meter changes the one-count probability](clusters.png)

## Scope

Take a fixed-polarization real free pulse represented by its positive field spectrum $f$ in the domain of [63V](onepath.md). Write $\|f\|^2=\int |f|^2d\omega$ for energy and $A(f)=\int |f|^2d\omega/\omega$ for action. Each preparation has a probability law $P_f$ on the nonnegative integers. A count is finite almost surely. No finite mean is assumed.

1. The law is unchanged by time translations and by $f(\omega)\mapsto f(\omega/a)$ for all $a>0$. This is a premise on the calibrated response to the free pulse. A detector with its own [frequency preference](scaled.md) can violate it.
2. For one fixed $\tau>0$, put $m_\pm=(1\pm e^{-i\omega\tau})/2$. Require $P_f=P_{m_+f}*P_{m_-f}$ on every input. One operational implementation uses independent matched meters on the two exits and agreement of the summed histogram with the original. Correlated arms need a separate check. Convolution itself is all the proof uses.
3. On each compact band $K$ away from zero, for $\|f\|,\|g\|\le r_K$ with some $r_K>0$, require
$$
 \|P_f-P_g\|_{\rm TV}\le L_K(\|f\|+\|g\|)\|f-g\|
$$
for finite $L_K$. Total variation here is the largest difference in probability of any event. This assumption concerns only weak pulses but includes all shapes in that band.

Then there are fixed rates $\lambda_k\ge0$ per action with $\lambda=\sum_{k\ge1}\lambda_k<\infty$ such that
$$
 \mathbb E_f z^N=\exp\!\left[A(f)\sum_{k\ge1}\lambda_k(z^k-1)\right],\qquad 0\le z\le1. \tag{1}
$$
Equivalently draw a Poisson number of groups with mean $\lambda A(f)$ and, when $\lambda>0$, give each an independent positive integer size with probabilities $\lambda_k/\lambda$. The zero-rate case is silence. This is a representation of the total record law, without identified arrival times or a claim that such groups are physically present.

## Why the weak-field assumption suffices

The generating function $G_f(z)$ lies in $[0,1]$. At blank it equals its square, hence is one for $0<z\le1$ by positivity, so blank is always quiet. Shrink $r_K$ so the third premise gives $G_f(z)\ge1/2$ for all $z\in[0,1]$ in the ball. There even the probability of zero is positive. The cost $-\log G_f(z)$ obeys the stability estimate with constant $2L_K$ there, since taking the expectation of a score in $[0,1]$ costs at most total variation.

Apply the splitter repeatedly. At depth $n$, each leaf spectrum $f_j$ has energy at most
$$
 \int |f(\omega)|^2 \max(|m_+|^2,|m_-|^2)^n d\omega .
$$
This tends to zero by dominated convergence. The exceptional frequencies where one modulus is one form a countable set, and our inputs have densities. Take one depth deep enough for both $f$ and $g$. The generating functions multiply across leaves, so the original ones are strictly positive even at $z=0$. Their negative logs add. The summed stability error is at most
$$
 2L_K\sum_j(\|f_j\|+\|g_j\|)\|f_j-g_j\|
 \le2L_K(\|f\|+\|g\|)\|f-g\|
$$
by Cauchy–Schwarz and linear conservation of energy in the tree. The same estimate therefore holds at every strength. A literal spectral line could obstruct this step.

For each $z$, [63V](onepath.md) now gives $-\log G_f(z)=c(z)A(f)$. In particular silence has probability $e^{-c(0)A}$. All actions in $[0,\infty)$ are attainable by scaling one wave. Taking a pulse with action $A/n$ and raising its generating function to power $n$ gives the original law. This is infinite divisibility on the nonnegative integers. Apply [Feller's characterization](clusters-protocol.md) to one reference action and scale the log generating function to every other action. This proves (1), with uniqueness by its coefficients. Conversely every such family works. Couple the laws at two actions by adding independent groups for the difference. Total variation is at most $\lambda|A(f)-A(g)|$, which implies condition 3 by Cauchy–Schwarz on $K$.

This step lets a single frequency-dependent delay replace a scalar splitter with preassigned silence as in [37N](../OpticalStates/symbol-proof.md). The price is response symmetry under changes of frequency scale and the weak-field inequality. The compound Poisson classification once divisibility holds is prior work.

## What fixes a single report?

For $A>0$, let $p_0,p_1$ be the probabilities of zero and exactly one. In the nonsilent case
$$
 -\log p_0=\lambda A,\qquad p_1/p_0=\lambda_1 A,\qquad
 \Pr(\text{group size}>1)=1-\frac{p_1}{-p_0\log p_0}.
$$
Thus one equality $p_1=-p_0\log p_0$ fixes the Poisson law throughout the classified family without moment assumptions. For noisy data use joint intervals for both probabilities and take the range of the ratio. The estimate becomes poorly conditioned near certain silence or near zero silence. A negative inferred fraction indicates error or model failure.

This equality does not establish a fixed energy transfer. Even a perfect Poisson counter could record one digital mark per avalanche while the deposited energies vary. An independent Bernoulli choice for **each reported item** would insert extra structure before applying a thinning theorem. A wave splitter need never divide the electronic descendants of an avalanche.

## Worked optical comparison

Use the [registered pulses](clusters-protocol.md) and unit action in the chosen calibration. A coherent optical input with unit mean photon number and ideal number-resolving readout gives the first row by ordinary quantum optics. A classical stochastic receiver with a Poisson rate proportional to the wave action gives exactly the same record. Let a primary event cause a second report with probability 0.3 for the next two rows. Last, cap each counter at one.

| Response | No reports | Exactly one before | Exactly one after adding outputs |
|---|---:|---:|---:|
| One per group | 0.36788 | 0.36788 | 0.36788 |
| Extra reports, same group rate | 0.36788 | 0.25752 | 0.25752 |
| Extra reports, same mean count | 0.46337 | 0.24951 | 0.24951 |
| Saturated counter | 0.36788 | 0.63212 | 0.47730 |

All four preserve the quiet probability on splitting. Only the last fails the full distribution test. The other three are exactly compatible with (1). The difference of 0.11036 in singles between the first two can be seen without a hidden label.

Run **python3 -B clusters.py**. The code propagates the two complex arms, then sums over primary events and extra binomial reports. It compares [individual bins and overflow](clusters-data.csv) with a Poisson recurrence for single and double groups. Exact comparisons passed $10^{-9}$ through bin 20, with the [spectral refinement](clusters-steps.csv) meeting $10^{-7}$ for the arm fraction. The [independent sampling run](clusters-trials.csv), seed 63026, had maximum absolute error below 0.0067. These are simulations.

For the unit-action case calibrate the primary rate, bandwidth, losses, coincidence window, recording efficiency, missed reads, dark events and recovery independently. Reset between launches. Keep every trial including zero and multiple records and count invalids in the fixed denominator. Test a specified row with 20,000 independent launches per configuration, systematic allowance 0.005 per probability. On the four planned zero and one comparisons reject any discrepancy exceeding 0.03, with family sampling risk at most $8e^{-25}$. This tests the calibrated row. It leaves the scale $\lambda$ and the physical interpretation of the reports open.
