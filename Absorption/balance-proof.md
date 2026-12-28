# 30Q · Minimum traffic with a finite reserve

[Plain explanation](balance.md) · [Prior work and frozen design](balance-protocol.md) · [Code](balance.py)

## Conservation first

Normalize energy by a calibrated $E_*=\hbar\omega$ at one angular frequency. This assumes the unit to be explained. At the end of each gate t let $x_t\in[0,K]$ be the fill at A, $K-x_t$ the fill at B. Each receives 1/2, A pays $b_t\in\{0,1\}$ and B pays $1-b_t$. Allow signed import $u_t$ from B to A before the gate closes. We give the device simultaneous settlement without constraints on speed, distance or intermediate storage. Thus

$$
d_t=1/2-b_t,\qquad x_t=x_{t-1}+d_t+u_t,\qquad
C=\sum_{t=1}^n |u_t|.
$$

The opposite equation holds at B. Count the crossing once. Refining intragate metering can only raise gross flow. Reversing the labels changes the signs but preserves C. With one store fixed at zero, every step requires half a unit of exchange since its fill cannot change. Equal zero capacities are included. External supplies without a budget defeat a restriction on the direct link alone.

## Exact path cost, including future knowledge

This is the discrete [minimum variation in a corridor](balance-protocol.md). Here is a proof for the data algorithm. For fixed gates through t the least cost to end at y in the store interval has the form

$$
V_t(y)=c_t+\operatorname{dist}(y,[l_t,h_t]).
$$

Initialize $c_0=0$ with the full interval for unknown fill or a single point for a fixed fill. Minimize $V_{t-1}(x)+|y-d_t-x|$ over x. By the triangle inequality and choosing a closest point of the old interval, the result equals the old c plus distance from y to the old interval translated by $d_t$. If it overlaps $[0,K]$, intersect them. If disjoint, add their separation to c and use the nearest boundary point. Equivalently clip both endpoints and add $\max(0,-h_{t-1}-d_t,l_{t-1}+d_t-K)$. Induction gives the claim. No causal choice of the winning label was assumed.

In particular the minimum $C_*=c_n$ for unknown fill is computable from the bits alone. For any fixed start the interval remains a point. The optimum clips $x+d$ to $[0,K]$ at every step, using just enough import or export to compensate. This greedy trajectory is causal **given** the labels. $C_*$ differs from any fixed-start optimum by at most K, since changing the initial fill can be corrected at the first gate. This also holds if the initial fill knows the future. Twenty consecutive A payments then twenty B payments with K = 1 and A initially full require 9 each way. Final net is zero.

For any fixed fill path, changing the supplied differences d to another list changes the gross cost by at most the sum of absolute differences. Minimizing in both directions keeps this bound for $C_*$ and for fixed-start minima. One mistaken A bit therefore costs at most one in the reconstructed statistic.

## Independent fair payments

For $K=m/2$, m a nonnegative integer, start empty. Measure levels in half units. The clipped fair walk goes up or down one, staying put for attempted exits. The transition matrix is symmetric, preserves uniform mass and for $m\ge1$ is irreducible and aperiodic. At stationarity exits are attempted on a fraction $1/(m+1)$ of steps. Each costs 1/2. For m = 0 every step costs 1/2. The finite chain law of large numbers and the K bound give the same limiting minimum almost surely and in mean, even after optimizing the start and using arbitrary continuous controls.

For $K=(m+\theta)/2$ with $0\le\theta\le1$, interpolate the rates **linearly**,

$$
r(K)=\frac{1-\theta}{2(m+1)}+\frac{\theta}{2(m+2)}.
$$

To verify, couple two empty-start greedy paths on integer levels 0 through m and 0 through m+1 by the same steps. Their difference (larger minus smaller) starts at zero and stays zero or one by clipping. At the lower end if one would step below zero the other is at or below zero after the raw step. At the upper end if one would cross its upper boundary the other is at or above its own. This follows from integrality and the one-level bound. Clipping thus commutes with the weighted interpolation on every step and the two corrections have compatible signs. The interpolated gross cost equals the weighted sum, giving the result for fixed start zero. Changing the start again costs at most K. This also covers the held-out 2.75.

A finite lower bound avoids mixing estimates. For fixed start zero write $z=x-K/2$. Squaring a clipped update gives

$$
z_t^2-z_{t-1}^2=2z_{t-1}d_t+1/4-K|u_t|-u_t^2 .
$$

The cross term has zero expectation on this adapted greedy path. Since $|u_t|\le1/2$ and $z_t^2\le K^2/4$, summing and allowing an arbitrary start gives the conservative bound

$$
\mathbb E C_*\ \ge\ \frac{n/4-K^2/4}{K+1/2}-K.
$$

The lower bound may be vacuous at short durations. There is no requirement of time stationarity of the device. Independence and fairness refer to the desired **bit sequence**, in contrast to a random first bit followed by exact alternation.

## The observable and its uncertainty

Use a known single spatial input in independent temporal gates, other input vacuum. Split once and absorb at A and B. No recombination. In the quantum comparator an ideal one-photon gate yields a fair destination. Quantization of energy, independent preparations and the measurement law are supplied. Random classical particle allocation gives identical flags here. A continuous wave with two fixed half payments faces the additional balance constraint.

Record both bits inside fixed coincidence windows with guard time for recovery. Take the raw A bit even on doubles and zeros. The statistic is the unknown-start $C_*$ for that bit string. With n input photons in the characterized source component, A and B silence probabilities are $(1-b)(1-p\eta)^n$ and $(1-b)(1-(1-p)\eta)^n$, joint silence $(1-b)^2(1-\eta)^n$. Subtract joint silence to obtain the two exclusive probabilities, then use the remainder for doubles. [Conditional flags and source weights](balance-flags.csv) use $\eta=.997$, $p=.5005$, $b=.0001$. Relative to a fair independent destination one may couple a single photon by the same uniform draw. Source errors .001, imbalance .0005, loss .003, A background .0001 and extra recovery or window error .0002 give a union bound of .0048. These are design inputs.

The null allows arbitrary dependence of the true paid bits, A capacity at most one, absolute input or payment deviations totaling at most $.005n$ and additional gross exchange at A at most $.03n$. Any powered reset has to be counted. The true bit statistic is at most $.035n$ by the pathwise bound. Require a separate calibrated upper bound .006 on the probability of a false A bit per gate given all earlier errors under **each** model. This is stronger than an average error fraction. Both models then have probability at most $\Pr[\mathrm{Bin}(4096,.006)>52]$ of more than 52 bit errors by sequential coupling to uniform random draws.

* **One planned test.** Reject only this low-flow hypothesis if $C_*>260$ units over 4,096 gates. Under the null $.035(4096)+52<260$. Conditional on the stipulated calibration limits, size is at most $4.07\times10^{-7}$.
* **Power.** For the ideal independent bits the finite lower bound is 681.5. The chance the ideal cost is at most $260+52$ is bounded by $\exp[-2(681.5-312)^2/4096]$ by bounded differences. Add the bit error tail without assuming it is independent of the ideal statistic. [Power](balance-test.csv) exceeds .9999995. No inference from the diagnostic capacities.
* **Calibration is the limitation.** Independently meter all energy supplies, both directions, within each gate and during resets. Verify input energy per gate, actual payment per mark, store including hidden degrees of freedom, source mixture, loss, dark counts and recovery on successive gates. Allocate additional failure probability for any estimated simultaneous bounds, e.g. below .009 in total for the stated size target. Final or average net energy cannot certify absolute traffic. A destructive arm meter can itself alter a quantum trial. If actual half delivery cannot be independently justified, the inference remains conditional. No such apparatus was used.

## Checks

Run [balance.py](balance.py) then [balance_plot.py](balance_plot.py) in the [replay environment](README.md#replay). For all 510 nonempty strings through length eight and seven capacities the interval answer matched a linear program over all fills and both directed flows. State propagation matched direct averaging ([errors](balance-checks.csv), target $10^{-8}$). Seed 3001702 checks interpolation on 150 additional widths. Seed 3001701 drives 8,192 independent fixed-start histories of 4,096 gates per width. Bounded differences with simultaneous 99% allowance $\sqrt{\log(14/.01)/(2\cdot8192\cdot4096)}$ and initial slack $K/4096$ covers all [means](balance-data.csv). These are Monte Carlo errors separate from finite-run bias. Seed 3001703 supplies the [illustrative record](balance-paths.csv). All gates are discrete by hypothesis. No time integration or mesh parameter is involved.
