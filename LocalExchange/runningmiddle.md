# 81R · A forecast from the running midpoint

[Index](README.md) · [Prior work and test design](runningmiddle-protocol.md) · [Program](runningmiddle.py) · [Data](runningmiddle-data.csv) · [Paths](runningmiddle-paths.csv) · [Policy](runningmiddle-policy.csv) · [Traces](runningmiddle-trace.csv) · [Trials](runningmiddle-trials.csv) · [Replay](README.md#replay)

A detector can pay out too much today by spending what it saved yesterday. If it keeps making variable payments from the same small store, part of that variation becomes **predictable from the visible readings**.

Add up all payments so far and subtract what was supplied. Mark the lowest and highest levels reached by this running excess. If the excess is above their midpoint, forecast a shortfall next. Below the midpoint, forecast an extra payment. At the midpoint, abstain. The farther from the middle, the stronger the forecast. This does not tell us which detector will fire or exactly when the next change will occur. It earns a signed score for predicting the direction of an amount change relative to the supply.

![Predicting future deviations using past cumulative readings, compared with the sum of squared deviations](runningmiddle.png)

For example, supply two units per launch. The store can hold one. It switches between empty and full with probability one eighth each time, otherwise it stays put. A deposit of three means the store has just emptied. Until it refills, the next nonstandard payment has to be **one**. A fresh store at each launch gives the same individual probabilities for one, two and three. The forecast then loses its advantage.

## The physical condition

Close the energy account at every stop. Use stable, jointly readable deposits $Q_i$ and known inputs $E_i$, with all work and outgoing flows included in the net supply. At frequency $\omega$ divide by that common frequency for action. Write $d_i=Q_i-E_i$ and $x_j=\sum_{i=1}^j d_i$, $x_0=0$. Every contiguous block has $|\sum d_i|\le W$ where $W>0$ is an independently bounded accessible store width in the same units. Equivalently the range of $x$ is at most $W$. For $W=0$ every amount already equals its supply. No equilibrium, fixed initial fill, Markov law or classical hidden position is required.

For a classical store $x$ is the drop from its initial energy. In the quantum case the [block support argument](borrowed.md) applies when the inputs are sharp in energy, contacts conserve the total, the inventory has spectral width $W$ and measurements leave settled records unchanged. The sum of recorded energies and final inventory on each block must lie in the initial energy interval shifted by the block supply. This gives the same inequality. A shared mean, an uncontrolled reset or a nominal carrier label alone would not justify it.

## Exact finite guarantee

Just before launch $i$ let $l,h$ be the minimum and maximum of $x_0,\ldots,x_{i-1}$, and $x=x_{i-1}$. Announce

$$
 g_i=(l+h-2x)/W,\qquad |g_i|\le1.
$$

Clip to $[-1,1]$ if running the test outside the model. With $G_n=\sum g_i d_i$ and $D_n=\sum d_i^2$, every allowed record obeys

$$
 \boxed{G_n\ge D_n/W-W.}
$$

Here $G_n$ has units of energy and $D_n$ of energy squared. A persistent mean squared fluctuation forces a persistent forecast score. Individual predictions can be wrong. A single full jump from the initial level is missed completely.

**Why the constant is sharp.** At any stop let $a=x-l$, $b=h-x$, $V=(W-a)(W-b)$ and $R=h-l$. On the next step $d$ the feasible interval is $[-(W-b),W-a]$. With new-state quantities primed,

$$
 Wg d-d^2=V'-V+(R'-R)(W-R').
$$

For an interior step expand $(W-a-d)(W-b+d)$. A new high clips the new distance $b-d$ to zero, leaving a correction $(d-b)(W-a-d)$. A new low works by reversing signs. Summation with $V_0=W^2$ gives the result. In fact, from **any** current state the worst possible future cost $\sum (d_i^2-W g_i d_i)$ is at most the current $V$.

No bounded forecast can guarantee less for the allowed paths, even with a known remaining horizon of at least one step. Consider either extreme next step and then zeros. For a chosen forecast $g$ the costs are $A^2-WgA$ and $B^2+WgB$, with $A=W-a$, $B=W-b$. Their maximum is minimized at $g=(A-B)/W$ and equals $AB$. If one endpoint is zero the unit bound on the forecast still gives the same minimizer. This is precisely the running-midpoint rule. Realizability of the worst cases requires freedom to choose the hidden initial fill consistently with the past and sufficient input to pay a full deficit, for example $E_i\ge W$. A known fill can improve the first forecast. Repeated jumps of size $W$ show that the coefficient of $D_n$ cannot be increased at any fixed starting cost.

### What equal means would have to mean

Let $m_i$ be the expected next deviation conditional on the visible past. By predictability of $g_i$,

$$
 \frac1n\sum_i\mathbb E|m_i|\ \ge\
 \frac{\mathbb E D_n}{nW}-\frac Wn .
$$

In a stationary two-level example with switch probability $p$, $\mathbb E D_n=npW^2$ and $\mathbb E G_n=W[np-1+(1-p)^n]$. Each switch after the first scores $W$. Until the first switch both initial fills are equally likely. Thereafter the conditional mean has magnitude $pW$. Thus the leading rate is attained. A quantitative forecast $E_i+\lambda Wg_i$ improves total squared error over always predicting $E_i$ by $2\lambda WG_n-\lambda^2W^2\sum g_i^2$. Fix $\lambda$ beforehand if using this as a test.

If $m_i=0$ always, then $\mathbb E D_n\le W^2$ at every length. Over an infinite run the deviations therefore have summable squares almost surely and tend to zero. **They need not vanish on every launch.** A random first full jump of either sign and then no further changes is a counterexample with a correlated initial fill. Equal second moments at all times would force all deviations to vanish, as would stationarity. [76D](borrowed.md) already obtains that last conclusion from uncorrelated stationary readings. Here we obtain a finite, optimal forecast without assuming stationarity.

## Instrument comparison

Use a fixed run of $n=1{,}024$ launches, $E=2,W=1$. Both an ordinary quantum apparatus with a classical stochastic swap of two inventory levels and the classical rule above have the same logged probabilities. A controlled exchange can move an initially sharp load of two to one or three as the store fills or empties. A fresh independent fair initial fill and independent switch flag at each launch give probabilities $(1/16,7/8,1/16)$ on those three amounts, exactly as under reuse. The reset energy must now be booked. Neither apparatus explains a universal action.

Test the null $\mathbb E[d_i\mid\text{past}]=0$ with independently guaranteed $|d_i|\le W$. Form the predictable clipped score even on histories outside the shared-store range. By the conditional bounded-increment inequality, reject at one-sided .01 if $G_n>W\sqrt{2n\log100}$, or 97.116 rounded up here. No selection among times. The reuse model has expected score about 127 and passes the rejection threshold after at least 99 switches. Simulations with seed 81018 and 8,192 trains gave rejection fractions .99744 and zero for reuse and fresh stores. The latter can also be distinguished by simple range checks. The forecast adds a statement about predictability, with no claim of maximal statistical power.

A bound $\epsilon$ on each cumulative reading error widens the measured range to $W+2\epsilon$. Form forecasts with that width from the actual available past. For the statistical test use the physical bound $W$ on true deviations and require the null given the complete past available to the forecaster. Subtract at most $\epsilon(|g_1|+|g_n|+\sum_{i<n}|g_{i+1}-g_i|)$ from the measured score by summation by parts. Alternating readout error alone can otherwise create a positive score. Deduct any additional input uncertainty separately. Without a reading use zero forecast on the next step until the running information is restored, retain previously committed forecasts and charge missing increments their worst value $-W|g_i|$. Without a justified magnitude bound this statistical test is unavailable.

Run `python3 -B LocalExchange/runningmiddle.py`. Exact lattice enumeration, an independent minimax recursion to six steps, expanding ranges, isolated jumps and readout controls appear in the linked tables. The sharp assumption remains the input supply. Recovering that supply from a wave is an independent problem.
