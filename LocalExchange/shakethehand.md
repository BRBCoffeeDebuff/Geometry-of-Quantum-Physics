# 86R · A private nudge of one clock hand

[Index](README.md) · [Prior work and test design](shakethehand-protocol.md) · [Program](shakethehand.py) · [Data](shakethehand-data.csv) · [Sample sizes](shakethehand-trials.csv) · [Short circles](shakethehand-grids.csv) · [Records](shakethehand-gates.csv) · [Replay](README.md#replay)

Imagine that all the agreement between two counters has to pass through a clock hand. An experimenter nudges the second hand by a private random angle. How can the counters best avoid firing together? Give them opposite arcs of the dial. That leaves equal gaps on either side, buying as much tolerance for the nudge as possible.

For two counters that each fire 47.5% of the time, the gaps are 2.5% of a turn apiece. If the nudge is uniform from −10% to +10% of a turn, the best possible double rate is **2.8125%**. A balanced one-photon splitter with ideal direct detection after loss gives zero. This is a consequence of a [known rearrangement theorem](shakethehand-protocol.md).

![The most favorable clock law has a coincidence floor. A digital grid can miss a receiver with many fine accepting arcs.](shakethehand.png)

There is a practical trap. Replace that continuous nudge by 101 equally spaced values including both ends. A detector that sees a hand going round 500 times as fast can ignore the shift altogether. The simulation shows zero doubles for that detector, just as it does for a perfect hidden bypass.

## The exact phase-channel assumption

Use turns, so the unit circle has length one. A hand $U$ is uniform. Only B is restricted to receive all common information through $V=U+Z\bmod1$. Here $Z$ is private and independent of the original shared state and A's entire record. B uses $V$ and independent private randomness. At the one fixed splitter, write $f(u)=P(\mathrm{A\ fires}\mid U=u)$ and $g(v)=P(\mathrm{B\ fires}\mid V=v)$, both in $[0,1]$. All constant local inputs are absorbed in these functions. Then

$$
A=\int f,\quad B=\int g,\quad C=\mathbb E_Z\int f(u)g(u+Z)\,du .
$$

These probabilities count all triggers. A can have any original side information. Giving B a second path carrying the unshifted angle, an advance copy of the random number or a common random pulse energy changes the model. Merely sharing the operation $J$ does not create this channel.

## Proof and formula

Take an even shift density decreasing weakly with distance from zero. Minimize $C$ by maximizing $A-C$, replacing $g$ by its complement. Decompose the density into indicators of its superlevel sets, which are centered arcs. Apply [Christ & Iliopoulou, Theorem 1.5, Eq. (1.18)](https://arxiv.org/pdf/1808.08368#page=5) to each layer with $f$, the layer and $1-g$. They are bounded by one. For every layer the maximizing two response sets can be the same centered arcs of lengths $A$ and $1-B$. Integrate the inequalities by positivity. Thus opposite arcs for A and B attain the minimum, including among randomized responses. At zero noise the direct minimum is $(A+B-1)_+$.

For $R=|Z|\in[0,1/2]$ in the principal interval define

$$
q=|1-A-B|/2,\qquad m=\min(A,B,1-A,1-B).
$$

The minimum is

$$
C_*=(A+B-1)_++\mathbb E[(R-q)_+-(R-q-m)_+].
$$

When $A+B\le1$, the arcs start to overlap after the gap $q$, then overlap grows at slope one until the smaller is covered. For $A+B>1$ apply the same argument to the two complements and add $A+B-1$. For uniform shifts of half-width $r>0$ the expectation of each $(R-x)_+$ is $(r-x)_+^2/(2r)$. For triangular density $(r-|z|)_+/r^2$ it is $(r-x)_+^3/(3r^2)$. A full turn of uniform randomization gives $AB$, also immediate from independence. For the 70/30 splitter and .95 efficiency, $q=.025$ and $m=.285$, so at $r=.10$ the same floor survives. At .75 efficiency the gap .125 hides the whole perturbation.

**Digital failure.** For shifts $j/500$, $-50\le j\le50$, use opposite arcs on $500U\bmod1$ and $500V\bmod1$. Both arguments are identical, so the marginals are exact and $C=0$ whenever $A+B\le1$. Continuous uniform perturbation on the same range fully randomizes this fast hand. The two laws are distance one in total variation despite their similar histograms. No inference about arbitrary receivers follows from apparent smoothness of a histogram.

## Instrument, calibration and errors

Use one balanced splitter with a verified empty spare port, fresh single-mode pulses and fixed time gates. Vary the optical phase in B after splitting, keep it constant during each pulse and avoid subsequent recombination. Shield drive signals. Audit pulse shape, arrival, intensity, reference leakage and unused modes, and preserve missed triggers. The interpretation of this control as the **only** common phase at B needs independent physical support. Standard direct quantum counting commutes with that phase shift. The [benchmark](ninecuts.md) with 95% efficiency, .001 two-photon probability and independent dark probability .0001 per counter gives $A=B=.475302$ and $C=.0005462$. Ordinary coherent waves and independent Poisson detectors give $C=AB$ at their own marginals.

The registered comparison uses 50,000 independent gates, lower exact binomial limits for each marginal and an upper limit for doubles at one-sided tail .01/3 each. Widen each by .001 for other calibrated systematic errors. Reduce the marginal inputs to at most .50 for conservatism. The extremum increases with either marginal since one can thin any response. Subtract a further .002 from $C_*$ for an independently established total variation error in the shift distribution. Independence and uniform $U$ ensure a change in shift distribution alone leaves the two marginals unchanged. The coincidence integrand is in $[0,1]$. Reject the phase-only model if this reduced floor still exceeds the upper double limit.

The [simulation and power table](shakethehand-trials.csv) gives 0.02090 versus 0.002014, with [32 simulated doubles](shakethehand-gates.csv). At 10,000 gates even adverse simultaneous .01/3 count quantiles, allowing .001 bias in each adverse direction, leave a positive gap, sufficient for 99% power under this benchmark. At 5,000 this guarantee fails. A count of digital phase commands cannot establish the assumed total variation error.

## Independent checks

Run **python3 -B shakethehand.py** in a disposable copy, seed 8618. [Integrated interval intersections](shakethehand-data.csv) use translated copies on the line, including a stress case with marginals summing to more than one. Tolerance $10^{-9}$. [Exhaustive short circles](shakethehand-grids.csv) enumerate every A set of prescribed size. For each A, taking the B positions with the smallest incoming weights minimizes coincidences. Consecutive A positions attain every tested discrete optimum. These grid comparisons use a discrete hand as well as a discrete shift, unlike the digital failure above. On an $n$-site circle the arc center is rounded by at most $1/(2n)$ and each shift bin has mean displacement $1/(4n)$ from center. Interval overlap is 1-Lipschitz. The discrete and continuum arc minima agree within the resulting $3/(4n)$ allowance. Six stochastic controls use a simultaneous 99% Hoeffding check.

**Decision.** A single setting can test a stronger physical hypothesis than [86Q](nextsplit.md) with fewer counter assumptions. The geometry clarifies the gap and its loss dependence. It still requires a justified noisy phase channel. Determine what a finite calibration can actually guarantee before proposing hardware.
