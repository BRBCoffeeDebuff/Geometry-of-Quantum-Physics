# 66F · Press the same button twice

[Index](README.md) · [Prior work and test design](samecontact-protocol.md) · [Program](samecontact.py) · [Data](samecontact-data.csv) · [Checks](samecontact-check.csv) · [Trials](samecontact-trials.csv) · [Replay](README.md#replay)

The smallest experiment needs just one button. Prepare a blank, press the button once and ask how often it lights. On fresh runs press twice with **no reading in between**. The [programmed exchange](pricedport.md) predicts **45% after one press and 9% after two**. A contact that simply lets the device approach equilibrium under the fixed symmetric law below can never produce that decrease from a thermal blank.

![Two kinds of contact behave differently on repetition. A sufficiently large thermal receiver can also pass the three-setting test.](samecontact.png)

The reason is simple. The programmed exchange sends most of the population on a selected direction to a mark. On the next use it sends most of the mark back. A steady thermal contact mixes those populations gradually. Many hidden states can give many relaxation times. Every contribution to the probability of **return to the initial group** still decays with a nonnegative weight.

The difference has a cost in the three-button experiment as well. At an energy gap of $k_BT\log 3$, the programmed device used three states per mark. With steady symmetric relaxation it takes **at least 17** to exceed one third, however long we wait, and **18** with the time budget below. These thresholds are exact for the specified models.

## Why the second press matters

Let $\Gamma$ be the full-rank Gibbs state of the receiver. Keep the [protected contacts](secondport.md) and thermal ready preparation $P_R\Gamma/\pi_R$, where $\pi_R=\operatorname{Tr}(\Gamma P_R)$ and ready and mark projections commute with $\Gamma$. Each button has a constant generator $L$ on observables, self-adjoint for
$$
 \langle A,B\rangle_\Gamma=\operatorname{Tr}(\Gamma^{1/2} A^\dagger\Gamma^{1/2}B).
$$
Assume $K_t=e^{tL}$ is a unital completely positive semigroup. This is a strong detailed balance condition. One may work in an interaction picture if the removed motion leaves the preparations and readings unchanged and commutes with the relaxation. A rotating drive, general time-dependent rates or a different bath state on each use can invalidate the inference.

For a single addressed mark, the only possibilities are that mark and the ready group. The chance to be marked by the endpoint, allowing intervening returns, is
$$
 f(t)=1-\langle P_R,K_tP_R\rangle_\Gamma/\pi_R
     =1-\sum_\ell w_\ell e^{-\lambda_\ell t}.
$$
The nonnegative decay rates follow from self-adjointness and boundedness of the semigroup. The weights are squared projections divided by $\pi_R$ and sum to one. This is [the usual autocorrelation argument](samecontact-protocol.md), valid also for ordinary reversible rate equations. In particular $f(2t)\ge f(t)$.

In the growing bath of [66D](pricedport.md) with $m=3,z=1/3$ and ten energies, the top and bottom levels each have thermal mass .1. A fresh bath therefore swaps the bright direction up with probability .9 and any of the three matched mark states down with probability .9. The other ready direction stays put. The active two-group transition has eigenvalue $1-.9-.9=-.8$ in addition to one. Starting with half the mass active gives $f_k=[1-(-.8)^k]/4$ after $k$ uses. This discrete stochastic description already explains the fall. Observing it would rule out the symmetric semigroup under the preparation assumptions. It cannot certify a quantum origin.

## A sharp time and capacity bound

For the three-button test, use a degenerate blank and $m$ degenerate states of energy $\epsilon$ per mark. Put $z=e^{-\epsilon/(k_BT)}$ and $W=mz$. Bound **all** decay rates by $\Lambda$. For a ready ray $P$ and the addressed mark projection $Q$, their Gibbs weights are $u$ and $Wu$. Let $e=\langle P,K_tQ\rangle_\Gamma/u$ be the excitation chance on that ray and $r=e^{-\Lambda t}$.

The operator $K_t-rI$ on the space of observables is positive semidefinite for the given inner product. Its two diagonal forms on $P,Q$ are at most $u(1-r-e)$ and $u[W(1-r)-e]$ since $P+Q\le I$, $K_t$ is positive unital and the cross terms agree by symmetry. Cauchy–Schwarz on this form gives
$$
 e^2\le(1-r-e)[W(1-r)-e],\qquad
 e\le c=(1-e^{-\Lambda t})\frac W{1+W}.
$$
At $t=0$ the conclusion follows directly. Because this holds for every ready ray, $E_i\le cI$. The [projection argument](pricedport.md) now requires $c>2-2/\sqrt3$ to exceed a mean second-mark probability of one third. Each button is its own equilibrium reverse and the pairwise overlap trace is symmetric, so the same criterion applies to averaging both triangle orientations.

### Attainment

Choose each trine ready direction $v_i$ in turn. For each state $a$ of the addressed mark, use upward and downward Lindblad jumps
$$
 \sqrt{\gamma z}\,|a\rangle\langle v_i|,\qquad
 \sqrt\gamma\,|v_i\rangle\langle a|,\qquad
 \gamma=\Lambda/(1+W).
$$
In the basis containing that ray the diagonal rates obey detailed balance, and every off-diagonal matrix unit decays at half the sum of the two departure rates. This proves the required symmetry. The nonzero population rates are $\gamma$ for differences within the mark when $m>1$, and $\Lambda$ for the bright versus marked imbalance. No coherence decays faster. The remaining directions and protected populations are stationary.

The bright excitation solves $\dot e=\gamma[W(1-e)-e]$ with $e(0)=0$, so $e=c$. The achievement of the cap and the trine overlaps give $S=c/2-c^2/8$. This proves sufficiency with a two-dimensional blank. At large time $W$ must exceed $2+2\sqrt3\simeq5.4641$. At $\Lambda t=5$ it must exceed 5.71293 to the displayed precision. Thus the exact change from 17 to 18 states at $z=1/3$. The corresponding scores are .333037 and .335080. Choosing 27 for margin gives .347078. Removing the relative phase lowers this to .247188. The ten-level programmed exchange with three states attained .34875. That comparison counts receiver states only. The two bath models and their controls have different resource requirements.

## What would falsify each claim?

Run **python3 -B samecontact.py**, seed 66006. It enumerates the exchange, integrates all receiver density matrix entries with DOP853, checks the Gibbs state and compares a separate population matrix exponential, normalization and all six orders to $10^{-9}$. [The checks](samecontact-check.csv) vary angle, time, capacity and dephasing. The [registered tests](samecontact-protocol.md) use independent fresh launches.

* **One button.** After 600 launches per arm, reject homogeneous symmetric relaxation for a drop greater than .18 with total adverse contrast bias at most .03. Count a valid addressed symbol as one and all else zero. [Simulated counts](samecontact-trials.csv) were 276 and 54. Both false rejection and missed rejection under the exchange are bounded by $e^{-600(.15)^2}$.
* **Three buttons.** For 300,000 uniform ordered pairs of distinct labels at 27 states and time five, use a point only for the second label. Reject protected equilibrium stochastic contacts above $1/3+.007$ with total bias at most .003. The simulated mean was .34642. The false rejection bound is $e^{-9.6}$ and the missed rejection bound at target is below .000223.

Together these give sampling risks below .000070 for any false rejection and .000225 for missing either target, plus calibration risk. Retain every trigger. Verify independent resets, dark transitions, label isolation, stability across repetitions, readout fidelity and the absence of an intermediate observation. The capacity inference also requires spectrum, temperature and fastest rate calibration. A biased preparation can defeat the inference as [66E](tiltedblank.md) illustrates. A short single-button experiment tests one aspect of the contact without having to measure a microscopic bath rate.

Here the bath can raise the symbol with **no light at all**. The light would need to influence the choice and rates of contact in a derived way. Identifying the wave, the bath and the trigger as separate inputs prevents attributing the heat supply to the geometry of the incoming wave.
