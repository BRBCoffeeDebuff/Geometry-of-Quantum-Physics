# 79S · One third spent, one whole pulse waiting

[Index](README.md) · [Prior work and test design](conefill-protocol.md) · [Program](conefill.py) · [Data](conefill-data.csv) · [Transport](conefill-transport.csv) · [Programs](conefill-menus.csv) · [Trials](conefill-trials.csv) · [Patterns](conefill-patterns.csv) · [Test](conefill-test.csv) · [Replay](README.md#replay)

**One third spent, one whole pulse on hand.** Those are different costs. Send 30% of a wave to pad A and 70% to B. If A gives a full pulse of energy to a separate load before anything can come from B, A must already have access to the missing 70%. A clock flash alone establishes no such transfer.

Now choose the split at random, after preparing the stores. Require the usual proportion of successes at each possible split. The two pads together must have at least one extra pulse of usable energy on hand on average. One is also sufficient in the ideal accounting model. This explains how local stores could conceal the problem on one trial. It leaves us asking what the **next** trial would show.

![Arrival times with and without prepositioned energy, and the two probability curves that bound the initial stores](conefill.png)

## Why the distance matters

Choose an initial time after the wave has separated. Normalize by pulse energy $E_0>0$. At a common fixed angular frequency $\omega$ this is also normalization by action $E_0/\omega$. For a general pulse use energy throughout. The deadline $\tau$ is elapsed laboratory time from this slice, unrelated to the sweep parameter of [Note 12](../PhaseRouting/README.md).

Let $F$ be the physical region of a load at the deadline. On a fixed laboratory background let transferable energy density $e\ge0$ and flux $j$ obey $\partial_t e+\nabla\cdot j\le s$ with $s\ge0$ counting all positive extra supplies and $|j|\le v e$. Include energy already deposited and kept in the load, with zero flux if stationary. For $F_t$ the expansion of $F$ by $v(\tau-t)$,
$$
 \int_F e(\tau)\le\int_{F_0}e(0)+\int_0^\tau\int_{F_t}s(t)\,dt .
$$
For smooth boundaries differentiate the integral over the shrinking region. The surface integrand is $-j\cdot n-ve\le0$. For a general closed region use a decreasing smooth approximation to the indicator applied to $\operatorname{dist}(x,F)-v(\tau-t)$ and pass to the limit. The distance has weak gradient of norm at most one. This is the elementary energy version of the [causal measure bound](conefill-protocol.md). The free Maxwell energy satisfies the speed bound at $v=c$ by $2|E||cB|\le |E|^2+c^2|B|^2$. When matter is present account for its work, stored energy and all driving fields. A background-subtracted signed density need not satisfy the premise.

If the opposite packet is strictly farther away than $v\tau$, none of its initial energy can fund this payment. Equality allows arrival. The [line calculation](conefill-transport.csv) shows the distinction. At 3 m clear separation, a 4 ns window allows at most 1.20 m of travel at light speed. Use nearest edges and include timing uncertainty. The two backward regions are then disjoint. For longer windows the regions can overlap even before a full crossing. Do not count one common store as two independent supplies. A midpoint source can help after half a crossing. If the packets were never separately localized, a clock starting late cannot justify the initial condition.

## The least reserve for two measured curves

Suppose the two local pulse budgets are at most $q$ and $1-q$ in every run, where the calibrated split $q$ can be freely commanded. In addition, the pads have nonnegative reserves $R_A,R_B$ with a joint distribution independent of that command. These include **all** usable energy in the backward regions beyond the specified input. Preload or control energy that can be moved into place in response to the command breaks this independence unless separately bounded. A fast deadline by itself does not establish it.

A credited event pays at least $h\in[0,1]$ to a load, after allowing for any separately bounded help. For example a verified .98 increment with at most .02 uncounted assistance gives $h=.96$. A can pay only if $q+R_A\ge h$. B needs $1-q+R_B\ge h$. Let $f_i(t)$ be the probability of a sole paid event at $i$ when its own input is $t$. Count blanks, doubtful payments and doubles as zero credit and retain their records. We optimize over all ways to explain the **sole** curves, with no constraint on the uncredited records beyond nonnegativity. Additional data can increase the cost.

For any menu of splits, finite or continuous, define
$$
 M_i(x)=\sup_{t\le x} f_i(t)
$$
over tested local fractions, with empty supremum zero. Assume $f_A(q)+f_B(1-q)\le1$. Then the exact minimum possible mean prepositioned energy in this accounting model is
$$
 \boxed{\min E(R_A+R_B)=\int_0^h [M_A(x)+M_B(x)]\,dx .}
$$
Indeed every $t\le x$ needs $\Pr(R_i\ge h-x)\ge f_i(t)$. Take the supremum and integrate the tail. Conversely prepare one uniform number $U$ and assign $V_A=U,V_B=1-U$. Each pad stores
$$
 R_i=\sup\big(\{(h-t)_+:V_i<f_i(t)\}\cup\{0\}\big)
$$
and pays exactly when $V_i<f_i(t)$ at the actual local fraction. These two tests cannot both succeed. Each local amount suffices. For fixed $V_i$ its reserve is the length of the interval of $x\in[0,h]$ where $M_i(x)>V_i$, ignoring possible differences at the lower endpoint. Integrating first over $V_i$ gives the stated cost. This is a construction with local readout, prearranged information and arbitrary transfer rates. It imposes the unit and the target probabilities explicitly.

The running maximum matters. A pays certainly at input .2 and never elsewhere. B never pays. The area under the unmodified A curve is zero but the store must always hold .8 if $h=1$. The supremum treats specified settings pointwise. If conditional rates are known only almost everywhere, use essential suprema and fit only almost everywhere.

## The full-payment case is rigid

For $f_i(t)=t$ on the entire interval and $h=1$ the two areas are $1/2$ each. At the minimum, the reserves must sum to **exactly** one almost surely. Any realized sum below one leaves an open interval of impossible splits of length $1-R_A-R_B$. An independent uniform split would find these holes with positive probability. Thus the sum is at least one almost surely, and the mean fixes equality.

Consequently A alone can pay for $q>1-R_A$ and B alone for $q<1-R_A$. At equality both can pay individually, so a tie needs a convention. The ideal rates force $1-R_A$ to be uniform by taking one-sided limits, eliminating atoms. This recovers a shared uniform threshold from a constraint on the **available amount**. It gives no physical reason for the amount to be minimal or the threshold law to be uniform without the required response curve.

If each winner uses its own incoming share first, the mean additional draw at uniform $q$ is $\int_0^1 2q(1-q)dq=1/3$, as in [79F](movetheanswer.md). The rest of the reserve need not be spent. Knowing the split in advance permits provisioning just this draw and defeats the one-unit bound. With only $m+1$ equally spaced settings including the poles, even a command-independent preparation needs just $1-1/m$ on average. The [mesh study](conefill-data.csv) checks that limit separately from probability sampling.

## What an instrument could test

Use a randomly set splitter and a sealed load at each pad that traps the absorbed energy. Read the loads later if the closing time of the traps is independently verified. Check net increments, residual fields, thermal and bias supplies, command-dependent storage and all other energy in the two backward regions. An avalanche powered by a local bias can mark the time but does not certify payment from the pulse. The assumptions require actual classical shares or a model guaranteeing their per-launch upper limits. Mean optical calibration alone is insufficient.

For a direct bounded statistic draw $q$ uniformly. Score one only for a sole timely paid event when that pad's commanded share is **below** $h=.96$. A given reserve $R_i$ enables at most a length $R_i$ of that interval. The mean score therefore cannot exceed the mean total reserve. At a cap of .65 and a combined .015 directional bias allowance, reject above 450 successes in 600 independent gates. Hoeffding gives size below .000172. For a clean effective single-photon probability at least .92, the score is at least $.92h^2-.015=.832872$ after allowance, giving miss below .000264. This is a single predeclared comparison. Account separately for failures of calibration.

**Same settings, different input promises.** A classical passive wave predicts fractions $q,1-q$. With no stores and $h=1$ an interior split pays neither side. An ideal photon incident on one splitter input with vacuum at the other gives the state $\sqrt q\,|10\rangle+e^{i\phi}\sqrt{1-q}\,|01\rangle$ and one ideal absorption with the usual probabilities. The fractions are then expectations, with no identifiable divided packet that has to cross after detection. A classical particle sent to one side before separation can also pass this energy test.

For a numerical counter benchmark use input occupations $(.015,.981,.004)$ for zero, one or two photons in the same input mode, effective efficiency $\eta=.95$ including gate capture, and dark probability $d=.0002$ per recovered counter per gate. For $k$ photons the no-mark probabilities are $(1-d)(1-q\eta)^k$ at A, $(1-d)(1-(1-q)\eta)^k$ at B, and $(1-d)^2(1-\eta)^k$ jointly. Subtraction gives both singles and coincidences in the [table](conefill-patterns.csv). Require full recovery between gates, a common timed window and independently verified whole-energy capture on the clean component. Then $.981\eta(1-d)^2>.92$. Contaminated gates receive no guaranteed credit. These are design values. [Published space-like antibunching](conefill-protocol.md) does not validate this calorimetry or the reserve cap.

## Reproduction and decision

Run `python3 -B LocalExchange/conefill.py` with the [pinned environment](README.md#replay), seed 79019. Backward reachability agrees with a forward routed pulse and direct distance on four space-time grids. Fifty independent linear programs over all trinary response words agree with the envelope within $10^{-8}$. At 500,000 simulated trials the optimal full receiver draws .33319 on average. The deliberately informed receiver has the same outcomes while holding only .33319 on average. An unaccounted recharge also breaks the inference.

**The obstruction is conditional.** A shorter route in phase space cannot defeat local energy continuity. [Note 12](../PhaseRouting/README.md) uses a source, so its apparatus needs a space-time placement of that supply before this test applies. The simpler alternative of a local reserve now faces a repeatability question. Can the same initial unit keep producing independent records without ever crossing between the pads?
