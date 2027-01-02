# 92B · Choose the sign after the early readings

[Index](README.md) · [Prior work and test design](lastsign-protocol.md) · [Program](lastsign.py) · [Data](lastsign-data.csv) · [Parity](lastsign-curve.csv) · [Intervals](lastsign-grid.csv) · [Power](lastsign-power.csv) · [Replay](README.md#replay)

**Let the apparatus begin, then toss the coin that determines the right answer.** Seal the first eight meter readings. Only now either leave the last optical slot alone or change its phase by half a cycle. The first choice sets the target to one, the second to zero. On randomly interleaved monitor trials, instead measure whether the last slot contains an odd number of photons.

This changes the experiment. [Checking the entire input](twocounters.md) needed a trusted waveform and very precise counters. Here the receiver may have seen any early light at all and kept a memory. The pulse can contain zero, one or many photons.

Three observable rates suffice for a sharp bound on a meter permitted one fixed jump from zero to $d$, or no jump. Use the [same nine dates](onememory.md). The scores are the average of the first eight squared errors plus $9/32$ times the final squared error.

| Quantity | Count it over all launches in the indicated arm | Example |
|---|---|---:|
| $A$ | Fraction of the eight early readings already positive, averaged on terminal trials | .203125 |
| $X$ | Positive by the eighth reading on terminal trials | .25 |
| $O$ | Still zero at the eighth reading **and** odd last-slot number on monitor trials | .50 |

At these rates the best common-size score is about **.48912**. A [variable meter](one-payment-many-sizes.md) reaches .47266. A simpler timing argument already forces .48582 even if the meter learns the sign perfectly at the end. Only the additional .00330 here uses the optical restriction. The comparison holds at the stated early rates. A different early policy can change those rates. For instance paying half immediately on every launch costs .3203125. Do not present .48912 as an unconditional floor or as evidence for a new quantum law.

![The optical improvement over a timing-only comparison vanishes at equal parity masses among unpaid records.](lastsign.png)

## What the last sign can change

A jump already made cannot be changed. On these trials the fair sign costs $1/2-d(1-d)$ at each subsequent reading. Before a jump the score is $1/2$. Put $M=1-X$, $\lambda=9/32$ and $W=1+\lambda$. On the unpaid branch purify the entire state, including the retained memory and any earlier private results. Give all of it to the terminal decision maker for a lower bound. This branch has squared norm $M$.

Write the even and odd pieces as $u,v$. They are orthogonal with squared lengths $M-O,O$. The two encodings give $h=u+v$ and $l=u-v$. Thus the remaining pair has common mass $M$ and inner product $t=M-2O$. This is the binary version of [known symmetric phase discrimination](lastsign-protocol.md). Mixed states and hidden losses can reduce accessible information. They cannot improve on access to the purification.

The best final saving from jumping selectively on this pair is half the positive eigenvalue of $d(2-d)hh^\dagger-d^2ll^\dagger$, by the [binary cost calculation](commonjump.md). Including all earlier costs gives
$$
 J\ge \frac W2-d(1-d)\left[A+\frac{\lambda(1+X)}2\right]
 -\frac{\lambda d}2\sqrt{M^2-d(2-d)(M-2O)^2}.
$$
Minimize over the one true common $d$ in $[0,1]$. This bound is sharp given only these summaries. Prepare an independent classical schedule with the stated early jump distribution. On unpaid trials provide a pure superposition of even and odd branches in the proportions above and measure the positive eigenspace at the end. The program can share an independent preparation flag between early and late paths. The fresh encoding bit must remain private. An alternative is a single excitation delocalized between a reference and the shifted path. When $M=0$ the terminal choice has no effect.

Omitting parity amounts to allowing $t=0$. This is precisely the causal bound obtained by letting the reader know the final answer for free on every unpaid trial. A wire carrying the sign after the eighth date can attain it. An observer given a noiseless complex classical field and a reference can read any nonzero final amplitude perfectly. A wire arriving **before** the eighth date would invalidate the early fair-cost calculation too. Check early outcomes, timing, missing logs and all source controls for dependence on the future choice, with all launches represented.

## Measurement and checks

Set $N=500000$ per arm. In the [registered comparison](lastsign-protocol.md) put $h=\sqrt{\log(1000)/(2N)}$. Use the terminal arm for $A_U=\widehat A+h+.0005$, $X_{U,L}=\widehat X\pm(h+.0005)$ and the score upper limit $\widehat J+Wh+.0015$. Use the monitor arm for $O_L=\widehat O-h-.002$. Clip rates to $[0,1]$. Missing entries take the adverse value separately for each limit. Use the [91Z threshold](blanklimit.md) and separately exclude tiny jumps by their high error alone. Audit the full timing window, encoder phase, receiver isolation, parity measurement including saturation, and recovery. If a parity counter cannot meet its calibration, drop that term and keep the causal comparison.

In the square root replace $M$ by $1-X_L$ and $|M-2O|$ by $\max(0,2O_L-1+X_L)$. Use $A_U,X_U$ outside. Bound the saving above on each of 512 equal intervals in $d$, using the maximum of $d(1-d)$ there, its right endpoint for the outside $d$, and its left endpoint for $d(2-d)$ inside the radical. Reject only if the upper score is below the resulting floor. The five limits have combined risk at most .005. A negative radicand from inconsistent limits calls for a calibration check.

Run **python3 -B LocalExchange/lastsign.py**, seed 92002, in the [pinned environment](README.md#replay). [280 direct matrix tests](lastsign-data.csv) verify the lower bound and equality with access to the purification to $10^{-8}$. [Reversing the phase](lastsign-curve.csv) on one, three or nine photons gives the same comparison. Losing coherence can spoil equality. [Interval refinement](lastsign-grid.csv) brackets the example optimum between .48911911 and .48912218. [10000 simulated experiments per loss point](lastsign-power.csv) give .985 power at .8% missing logs. Ignoring parity gave .0182 there, and both comparisons detected the difference in all simulated runs with no missing logs. This is a sensitivity check on the same data.

**Decision.** The new comparison trades a full source specification for a controlled last operation and observed early rates. Its largest effect in this example is an elementary cost of committing before the target is set. It says nothing by itself about why a detector should have a fixed action increment.
