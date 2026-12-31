# 67L · Counting all the heat

[Index](README.md) · [Prior work and test design](alltheheat-protocol.md) · [Program](alltheheat.py) · [Data](alltheheat-data.csv) · [Checks](alltheheat-check.csv) · [Trials](alltheheat-trials.csv) · [Replay](README.md#replay)

**We can replace the source calibration, if we can measure where the energy went.** The instrument would surround both routes with energy collectors. For each 192 launches it would add up all absorbed heat, light leaving the apparatus and the change in what the receivers have saved. It must count energy on silent gates and waste from bright ones. A second record keeps the individual reports and switch positions.

Simply counting the heat attached to marks gives a false positive. Send one full unit along **each** arm. On a direct measurement let a fair instruction choose the lamp that spends one. At the mixer spend one at the bright port. In both cases discard one. The marks and their heat look exactly right for a perfect photon. The omitted unit is what makes this possible.

![Clipping an integrator too soon favors a two-unit wave. Overestimating the budget reduces the separation for the photon comparison.](alltheheat.png)

## What changes

Keep the [67J apparatus](paidchoice.md). After the fields are committed, choose direct with probability $p=1/3$ or a balanced mixer otherwise, independently of the fields and past. Each of the four isolated receivers may keep $K=1/2$ in units of a minimum irreversible payment. No return, exchange, side income or active gain. In each block let $B$ be the following bill.

* Remember the last direct sole mark, ignoring blanks, doubles and mixed gates for this memory. Add ½ per direct sole mark and ½ more for each repeat.
* Add one for each bright flag, even in a mixed coincidence. Subtract ½ once for the initial bright store. At most one credit per receiver per gate.

Use a closed physical boundary. Let $H$ be all **irreversible** withdrawals, $O$ every other outgoing energy including optical loss, and $F_0,F_1$ the total usable reserves at the endpoints. Do not count any withdrawal again as outgoing waste. Include changes of internal energy outside the stores if present. With only the two incident waves supplying energy,
$$
 U=H+O+F_1-F_0=\sum_t T_t,\qquad T_t=\|a_t\|^2+\|b_t\|^2 .
$$
A verified upper bound on the right side suffices. Taking $H+O+4K$ is conservative if the stores are the only unknowns. A passive return to a lamp after payment, untracked work by the switch, or bias power funding a mark breaks the model. Subtracting an estimated power bill does not by itself restore local funding.

## A finite range despite arbitrary pulses

Write $\lambda=(3+\sqrt5)/6$, $L=1+K$ and $n=192$. For a block score in energy units use
$$
 Z=B-\lambda \min\{U,nL/\lambda\}.
$$
The sufficient ceiling is **330.019** units rounded up per block. It applies to the sum after accounting for storage. Clipping individual terms in a subtraction needs separate justification.

**Proof.** In an auxiliary record keep only the charged withdrawals of one unit. In any credited receiver replace its current income $w$ by $\min(w,L)$ on **every** active gate, including uncredited ones. When clipping occurs there is still enough to pay one and end full. Otherwise maximal retention preserves at least the original feasible fill. For direct gates funding both receivers with the larger clipped input can only help. Their [minimum common supply](equalfeed.md) is the repeat bill. Summation at the bright lamp accounts for its initial allowance. Thus $B\le\sum Y_t$, where $Y_t$ is the selected one of
$$
 \min(L,u_t),\quad\min(L,v_t),\qquad
 u_t=\max(\|a_t\|^2,\|b_t\|^2),\quad v_t=\|a_t+b_t\|^2/2 .
$$
Given the past and the two fields, the [projection inequality](paidchoice.md) gives
$$
 m_t=\mathbb E_t Y_t\le\min(L,pu_t+(1-p)v_t)
 \le\min(L,\lambda T_t).
$$
Pathwise $\sum m_t\le\min(nL,\lambda U)$. Hence $Z\le\sum(Y_t-m_t)$. This order of steps allows a source to adapt after every choice. Conditioning the switch history on the eventual total could bias its probabilities.

For $M$ total launches, the centered differences have conditional range of width at most $L$. The conditional exponential moment at $h>0$ is at most $\exp(h^2L^2/8)$ by Hoeffding's lemma. Iterating and minimizing the resulting exponential bound gives
$$
 \Pr\left(\sum_{\rm blocks} Z/M\ge x\right)
 \le \exp(-2Mx^2/L^2),\quad x>0 .
$$
No independent blocks or bound on mean source energy is needed here. The overflow indicator can be used even with a shorter meter. Charge **the full proved ceiling** on any overflow and retain the block. A run with an unresolved accounting failure cannot claim rejection. The cap is sufficient, with no optimality claim.

## What distinguishes the two records

In [67J's photon comparison](paidchoice.md#ordinary-prediction) take independent number draws, a balanced entrance, .996 contrast, .99 absorption, independent false bits of probability $10^{-5}$ and full recovery. Measure all absorbed energy including extra photons in one flag, and all unabsorbed energy separately. Assume a narrow band and calibrate payment and budget in the same units. The total then has mean one per launch. The ordinary expected excess before clipping is $.901253-\lambda=.028575$ per launch. For independent totals in $[0,2]$ clipping can only increase this by at most $(2\lambda-L)\exp[-n(L/\lambda-1)^2/2]<7.1\,10^{-23}$. This benchmark gives no reason why absorption is quantized.

[Simulation](alltheheat-trials.csv), 2,000 blocks, seed 67012, with maximal-fill and repeat algorithms checked gate by gate. Direct choices, individual photon routes, absorption, escaping energy and false bits were sampled separately.

| Record | Average excess per launch |
|---|---:|
| Photon comparison | .02840 ± .00034 sampling error |
| Allow all four final reserves | .01931 |
| .95 absorption | −.00877 |
| Adaptive waves with occasional 1,000-unit bursts | −.87446 |
| Equal one-unit arms, complete accounting with safe ceiling | −.58735 |
| Same arms, omit discarded light or cap the sum at 192 | **+.03997** |

The second line's mean remains above the decision level but its conservative power guarantee is weaker. The last line is the explicit failure of the low ceiling. No run was filtered for brightness. The [sweep](alltheheat-data.csv) separates this bias from sampling variation.

**Registered rule.** For 384,000 launches reject above .014 given a total adverse shift of at most .003 per launch averaged over the run. This must cover payments without funding, energy underestimation, routing errors, ambiguous windows and timing failures. A bound in expectation alone is insufficient. If this calibration guarantee has a failure probability, add it to the [conditional risks](alltheheat-check.csv). A budget shortfall of .344% of a unit already uses essentially the entire allowance. Verify the energy balance with independently calibrated sources and loads, weak and pulsed, including overflow, both settings and every accessible mode.

The wave tail at .011 is below $1.2\,10^{-18}$. For the independent photon benchmark, changing one gate changes the bill by at most one. Removing its direct label leaves the neighboring labels adjacent, and inserting any label adds between zero and one. A bright credit adds at most one as well. The budget changes by at most two. Bounded differences with width $1+2\lambda$ gives miss risk below $1.2\,10^{-6}$ at the .017 adverse cutoff. These are bounds on one registered comparison, distinct from calibration confidence.

**Decision.** We exchanged an assumed source average for output accounting. The premises are substantial. A detector with excellent spectral resolution can still miss escaping energy. Can we also dispense with a fixed payment and even the idea of a binary mark?
