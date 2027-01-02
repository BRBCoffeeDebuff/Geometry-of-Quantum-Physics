# 67U · A ceiling on each launch

[Index](README.md) · [Prior work and test design](metered-protocol.md) · [Program](metered.py) · [Data](metered-data.csv) · [Checks](metered-check.csv) · [Trials](metered-trials.csv) · [Moments](metered-moments.csv) · [Controls](metered-controls.csv) · [Sizes](metered-scale.csv) · [Replay](README.md#replay)

**How bright was the brightest pulse?** If all we know is the energy of ten launches together, a source could spend almost everything on one lucky focus. A trustworthy ceiling on each launch makes that strategy harder. In our calculation this cuts the example from [2,048 receivers](repeatheat.md) to **32**, even with one full unit in reserve and only 50% absorption.

The trade is a serious one. The new experiment needs time-resolved energy accounting. A power meter averaged over the block cannot provide it.

![Changing the permitted single-launch budget while keeping the total fixed. The two distributions show conservative block probabilities used in the comparison.](metered.png)

## What to measure

Use one 32-port Walsh mixer with the same action on every unresolved mode. After committing each input, apply a fresh independent uniform quarter-turn choice in every arm. Keep all receivers isolated. For a block of ten launches require certified upper bounds of 1.02 on each incident energy and 10.2 in total. **Count a success only if both audits pass and some receiver's lower heat total exceeds 1.91.** A failed or unresolved block stays in the denominator and contributes zero. Every receiver starts each block with at most one available unit. Arbitrary waste is allowed. No power supply, exchange or reuse funds a withdrawal.

The incident bound might come from independently limited pulses or from a [complete balance](alltheheat.md) on each gate including escapes and net changes in all usable stores. That requires a sufficiently precise measurement of the **sum** of changes. Adding 32 possible full end reserves would make the bound useless. A calibrated noninvasive input monitor would also need to preserve the optical comparison and account for all other modes. We assume a valid bound. We have no such hardware result.

## A conditional bound for many launches

Write $T_j$ for true energy on launch $j$, $A$ for the individual ceiling, $B$ the block ceiling, and $b$ the required excess above one receiver's initial reserve. Let $q_{ij}$ be the optical fraction going to $i$ before loss. Allow $|F_{ix}|^2\le s/d$ for the fixed unitary matrix. Full independence across arms gives [67T's estimate](phasepeaks.md) at every order. Conditional on past history and present fields,
$$
 \mathbb E_j e^{u q_{ij}}\le\frac1{1-us/d},\qquad 0\le u<d/s.
$$
Expand the exponential and use $\mathbb E_j q_{ij}^k\le k!(s/d)^k$. This also covers a mixed input covariance.

The audit might be decided long after the last switch. To avoid conditioning on a future decision use hypothetical weights
$$
 w_j=\min\left\{T_j,A,B-\sum_{\ell<j}w_\ell\right\}.
$$
They are fixed before each current choice. On any successful block they equal the actual energies. Thus success implies $\sum_j w_j q_{ij}>b$ for some $i$. For $\theta s A/d<1$ convexity gives
$$
 -\log(1-\theta s w_j/d)
 \le-(w_j/A)\log(1-\theta s A/d).
$$
Multiply the exponential of each weighted fraction by $ (1-\theta s A/d)^{w_j/A}$. Its conditional mean is at most one. Iterate and use $\sum w_j\le B$. For a fixed receiver the tail is at most $\exp(-\theta b)(1-\theta s A/d)^{-B/A}$. Optimizing at $\theta=d(1-1/R)/(sA)$ and adding over receivers gives
$$
 p_{\rm wave}\le\min\left(1,d\exp[-(B/A)(R-1-\log R)]\right),
 \qquad R=\frac{db}{sB}>1 .
$$
Use one for $R\le1$. The rate is familiar from [weighted exponential sums](metered-protocol.md). The argument explicitly allows feedback, unbounded actual pulses and retrospective reporting. Knowing only the combined upper bound gives the same formula with $A=B$. It is vacuous in this example.

## Test and checks

For $b=.91$, $s=1$, the wave upper bound is **.010124** rounded up. In the photon comparison an absorption contributes at least .96 locally. For a block containing one photon in every gate, with the specified successful audits, any two absorptions at the same receiver suffice. Uniform labels follow from random phase averaging. The [ordinary repeat calculation](repeatheat.md) gives .291782 at half absorption. For .001 vacuum, .998 single and .001 pair per launch, a lower bound is $.998^{10}$ times that probability, or **.285998** rounded down. This discards any favorable contribution from irregular inputs, keeping the blocks.

Reject at 12 or more successes in 96 blocks. [Conditional risks](metered-check.csv) by binomial comparison are below $3.3\,10^{-10}$ for false rejection and .000049 for a miss under independent photon launches. The wave risk also holds conditional on all past blocks. It is below $2.6\,10^{-9}$ with 1% excess in the largest transition power. For that variant a fresh uniform physical permutation restores uniform photon labels. At 25% absorption the photon miss probability rises to .905. This is a failure of that design at the lower absorption.

The [simulations](metered-trials.csv), seed 67021, use 20,000 blocks per case with explicit phase mixing and independent absorption. With ideal occupation the success rate was .29335 ± .00321. With vacuum and pairs it was .28550 ± .00320. In that simulation a pair automatically fails the block even if some photons escape. Vacua do not heat. Direct enumeration of [small mask ensembles](metered-moments.csv) checks the exponential estimate. [Independent numerical minimization](metered-data.csv) confirms the rate bound to $10^{-8}$.

**Failure of selective reporting.** A source may inspect nine gates. If some receiver has already spent enough, send a final blank. Otherwise send an overbright pulse. Such a strategy can produce success on **all retained blocks** if failed audits are dropped. The conditioning event can have positive probability. For example, two unit pulses can focus completely on the same port by chance under the finite masks. The simulated [less extreme strategy](metered-controls.csv) increased the apparent rate from .00010 to .00035 by selectively failing the last gate. Leaking the current setting instead raised success to one. See [64J](pairroute.md) for the earlier selection counterexample.

## Scaling and limits

For any fixed $K$, take $r$ with $.96r>K$, choose $0<b<.96r-K$ and let the block length grow as a small positive multiple of $d$, below $b d/(sA)$. With $B=nA$, the wave bound vanishes exponentially up to the factor $d$. For any fixed absorption above zero each receiver now has a positive limiting probability of $r$ hits, however small. The [second moment argument](repeatheat.md#any-fixed-reserve-and-any-positive-efficiency) gives photon success tending to one. This assumes one photon per gate and all audits valid. With fixed nonzero pair contamination the factor $.998^n$ tends to zero. No comparable power claim follows from that factor for growing blocks.

At 50% absorption a conservative [size calculation](metered-scale.csv) giving at least .90 photon success against at most .01 wave probability uses 1,024, 16,384 and 524,288 modes for reserves 1, 2 and 3 respectively. The formula sets $r=K+1$, $b=.96r-K-.01$ and $n=\lfloor .4db/A\rfloor$ for these examples. It is a sufficient construction. Very small upper bounds are stored as base-ten logarithms to avoid numerical underflow.

**Precision.** At 32 ports, verify every optical power, timing, recovery, phase distribution, reserve and per-launch budget. The .01 margin in two credited heats against 1.91 is separate from the .02 allowance on a unit launch. A bias common to several launches can exhaust those margins. Include calibration failure separately. All numerical risks assume the specified guarantees. Geometry explains a restriction on the incoming wave. The photon state and its heat conversion are still given independently.

**Next.** The example used many receivers to find a repeat quickly. Can two receivers suffice if we are willing to wait much longer for a remarkable sequence?
