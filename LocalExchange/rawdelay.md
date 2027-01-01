# 72A · How long the clock must run

[Index](README.md) · [Prior work and test design](rawdelay-protocol.md) · [Program](rawdelay.py) · [Data](rawdelay-data.csv) · [Trials](rawdelay-trials.csv) · [Risk](rawdelay-risk.csv) · [Gap](rawdelay-gap.csv) · [Replay](README.md#replay)

**A continuous meter can be checked without rounding its answers.** Let the clock run for a random time. A wrong energy can put its hand back where it started at one particular delay, but repeating the test across a range of delays prevents that trick. One difficulty remains. Two waves that have barely moved relative to each other can hide a large error by interference. Give them a known amount of time to separate in phase.

Here is the catch. Take two equal wave components. Make a meter that recognizes their sum and their difference, and assign a wildly wrong reading to the difference. A coherent sum sent down the line has almost no difference component until the waves have had time to turn apart. Send the two frequencies separately and the wrong output occurs half the time. In the simulation at the far left of the right panel the short clock test fails less than once in a billion attempts on average.

![Three timing choices on the same inputs. As the true gap falls below the assumed gap coherent interference can hide a meter error.](rawdelay.png)

## What is being certified

Keep the controlled comparison in [71Z](delaycheck.md). Let $K=\sum_j k_j P_j$ have finitely many distinct angular frequencies in inverse seconds with gaps at least $g>0$. Blocks can be degenerate. For an energy meter with effects $M(dy)$ put $b=y/J_0$, where $J_0$ is a fixed action calibrated independently. For a prescribed tolerance $\delta>0$ in inverse seconds define

$$
D_\delta=\sum_j\int_{|b-k_j|\ge\delta}\operatorname{Tr}\big[M(dy)P_j\rho P_j\big].
$$

This is the fraction of errors of at least $J_0\delta$ **if the reference level is first resolved**, keeping the original populations and each conditional state. It is a counterfactual calibration target for a coherent input. It assigns no hidden frequency to a coherent launch. No discreteness, upper cutoff or moment is assumed for the meter output.

Draw $U$ uniformly on $[0,2/\delta]$. Independently let $A$ be the sum of two uniform draws on $[0,2\pi/g]$. Let $p$ be the mean probability of a failed return for the corresponding row.

| Preparation and controlled delay | Upper bound on $D_\delta$ | Maximum elapsed time |
|---|---|---|
| Resolve the reference levels, then use $U$ | $4p$ | $2/\delta$ plus preparation |
| Let the whole input evolve for $A$, then compare with delay $U$ | $6p$ | $4\pi/g+2/\delta$ |
| Original input, a fair coin chooses delay $A$ or $A+U$ | $24p$ | $4\pi/g+2/\delta$ |

Clip all probability bounds at one. The single-delay option uses only one controlled evolution per launch. It is the weakest bound here.

## Proof

Write $X=\sqrt\rho$, $B=\widehat Y/J_0$ for the pointer in a measurement dilation with isometry $W$. Define $F(t)=W e^{-itK}-e^{-itB}W$. The ordinary quantum calculation gives $4p_X(t)=\|F(t)X\|_{\rm HS}^2$.

**Resolved levels.** At fixed $k_j,b$ the conditional failure probability averaged over $U$ is $(1-\sin z/z)/2$ with $z=2(k_j-b)/\delta$. For $|z|\ge2$ it is at least $1/4$. Summing proves the first row, the characteristic-function tail inequality in [Pike's Lemma 12.2](rawdelay-protocol.md). Independent classical marks with cosine readout give the same result.

**A common shift.** For any finite list of vectors $v_j$ in a Hilbert space,

$$
\mathbb E_A\Big\|\sum_j e^{-ik_j A}v_j\Big\|^2\ \ge\ \frac23\sum_j\|v_j\|^2.
$$

Indeed, the diagonal coefficients are one. The off-diagonal coefficient at difference $d$ has modulus $\operatorname{sinc}^2(\pi d/g)$, using $\operatorname{sinc}(x)=\sin(x)/x$. In increasing order, the $r$th neighbor on either side has $|d|\ge rg$. The absolute row sum away from the diagonal is at most $2\sum_{r\ge1}1/(\pi r)^2=1/3$. Bound the cross products using $2ab\le a^2+b^2$. Apply this estimate to $v_j=F(U)P_jX$ in Hilbert–Schmidt space. The sum of their squared norms divided by four is the resolved case. This proves the second row after averaging over $U$.

**One randomized controlled delay.** The group law gives the exact identity

$$
F(U)e^{-iAK}=F(A+U)-e^{-iUB}F(A).
$$

The squared norm after multiplication by $X$ is at most twice the sum of the two squared norms on the right. The common-shift failure is therefore at most four times the mean failure of the coin design. This proves the third row. The identity compares amplitudes analytically. The experiment never subtracts amplitudes from different launches.

## Failure controls and independent checks

A single fixed $t$ misses an offset $2\pi/t$ in the frequency reading. For the more serious gap failure take $k_1=1,k_2=1+\epsilon$, input $(1,1)/\sqrt2$ and read sum and difference as 1 and 3. For $0<\epsilon<.5$, $D_{.5}=1/2$. At $\epsilon=0$ the sum is an exact level with the right reading. For any fixed finite waits the coherent failure converges to zero by continuity as $\epsilon$ decreases. The reference projection changes at degeneracy. This disproves a uniform bound vanishing with failure probability **at a fixed maximum time independent of gap**. The table never applies its guarantee to that control.

The code averages time factors analytically and integrates independent continuous response jitter. A separate path calculation propagates the two flag arms at Gauss nodes, averaging jitter by its sinc factor. For the held-out four-level case the single-delay estimate changes from .46866959 at 10 nodes per time variable to .46867051 at 40. All refined quadratures agree within $10^{-9}$. The trials draw times, meter rows, continuous readings and flags directly with seed 72001. All diagnostic comparisons pass. The coherent four-level single-delay simulation gives .46709 in 80,000 attempts. Integration points are not experimental trials. The source log corrects the author of the Cornell lecture notes to John Pike.

## Proposed decision and cost

For each row separately, zero failures in the [registered sample](rawdelay-risk.csv) excludes $D_{.5}\ge .10$ at the specified risk. With constant $C$ in the table, $n$ independent launches and total downward bias at most .0002, false certification is bounded by $(1-.10/C+.0002)^n$. For 400, 600 and 2,400 attempts the sum is below .000163. At the opposite bias limit a perfect device could fail to certify about 38% of the time in the last design. This is an important cost of the zero-failure rule.

Calibrate the input gaps by independent frequency spectroscopy and use a conservative lower bound. Verify both arms on separate superpositions. Verify the clock distribution, phase feedback, raw energy range and blanks against independent standards. Count missing flag or meter readings as failures and check independence after reset. Unbounded readings make clock and phase calibration especially demanding. Errors outside a validated range must be charged to the budget or counted as failures. A joint total variation discrepancy at most .0002 suffices. No apparatus has been calibrated here.

Prefer the common shift when it is accessible. A spread of delays controls phase wrapping. The price for transferring that conclusion to separate levels is enough time to resolve their gaps. This is standard wave geometry within a quantum instrument model. The argument does not fix $J_0$.
