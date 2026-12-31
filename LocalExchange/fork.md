# 60A · Identical power can hide two different payments

[Index](README.md) · [Prior work and test design](fork-protocol.md) · [Program](fork.py) · [Data](fork-data.csv) · [Controls](fork-tests.csv)

Imagine charging two small receivers and watching their average stored energy. The curves coincide, even if you can measure every instant. Stop both when charging finishes. One receiver always has 1.625 units. The other has 1.25 or 2 with equal probability. The difference survives a strict limit of one unit on every elementary exchange.

![Equal means and distinct final distributions](fork.png)

## What to measure

Repeat a calibrated launch into an empty receiver. Reconstruct the mean and its time derivative on separate preparations, then measure the final energy on individual new launches. Keep every record. At the design stop count receipts outside $1.625\pm0.15$ in units of the largest step. The ideal rates are zero and one. With independently bounded total classification, preparation and timing error of at most 0.05 in probability, use 40 independent launches and the midpoint 0.5. At the midpoint remain undecided. The risk in either direction is at most $\exp[-2(40)(0.45)^2]<10^{-7}$ conditional on calibration. Require the conclusion to survive assigning every missing reading against it. Check energy resolution on known levels and timing with an independent drive. A discrepancy challenges that contact model. It cannot refute quantum mechanics.

## Exact counterexample

Work in units of an energy $\Delta>0$ and dimensionless time $t=\Omega t_{\rm lab}$. In a common bare energy sector $B=3$, write

$$
|r\rangle=|B-r\rangle_{\rm source}|r\rangle_{\rm receiver},
\quad r\in\{0,1,l,m,u\},\qquad 1<l<m<u\le2.
$$

Both devices use these same bare levels. In the interaction picture let the contact energy be $\hbar\Omega H$, where

$$
H=(|0\rangle\langle1|+|1\rangle\langle b|+\mathrm{h.c.})/\sqrt 2 .
$$

Choose $b=|m\rangle$ on the line and $b=\sqrt w\,|l\rangle+\sqrt{1-w}\,|u\rangle$ on the fork, $0<w<1$, $m=wl+(1-w)u$. Each term exchanges energy between one neighboring pair and commutes with the bare total. Extend by zero to other sectors. All nonzero edges change the receiver by at most one, and the initial edge attains one. This is a bound on energy per matrix element. We assume no particular atomic selection rule.

A unitary fixes the first two vectors and maps one $b$ to the other. It preserves the spectrum $(-1,0,0,0,1)$ and all two-time wave overlaps for launch at $|0\rangle$. It changes the contact relative to the fixed receiver measurement. Direct substitution gives

$$
|\psi(t)\rangle=\cos^2(t/2)|0\rangle
-i\sin(t)|1\rangle/\sqrt{2}-\sin^2(t/2)|b\rangle .
$$

The compression of receiver energy to this moving three-dimensional space is $\mathrm{diag}(0,1,m)$ for both. Hence the mean $\sin^2(t)/2+m\sin^4(t/2)$ and its derivative coincide for all times. The second moments differ by $w(1-w)(u-l)^2\sin^4(t/2)$. At $\pi$ set $l=5/4,u=2,w=1/2$. The variance difference is $9/64$. Source loss balances the receiver on each joint bare measurement. The interaction can be left on, in which case the wave comes back. A stop or stable memory costs additional apparatus. The bare sum commutes with the contact even during a scalar switch, and the contact expectation is zero here. This does not account for the cost of a physical controller.

## Checks and interpretation

[Controls](fork-tests.csv) use two unequal-weight cases, a biased middle receipt, an over-range edge and an idle contact. Changing $m$ by 0.1 breaks equality by exactly that much at the stop. Moving $u$ to 2.1 breaks the cap despite equal means. At zero coupling nothing arrives. Full matrix exponentials on 129 times agree with the analytic probabilities and with independent DOP853 integration, whose maximum state error fell from $1.67\,10^{-6}$ to $1.93\,10^{-12}$ with relative tolerance changed from $10^{-6}$ to $10^{-12}$. No sampling or quadrature enters the proof.

The shortest ordinary calculation reduces the two branches to their single coupled combination. Classical coherent modes have the same normalized intensities. They can illuminate both output channels together. Interpreting intensities as mutually exclusive receipts uses the quantum measurement rule. The [earlier clock](../OpticalStates/paidclock.md) and its global control have been removed. Restricting the size of a step still leaves freedom in which transitions share it. Energy per step supplies no universal unit of action.
