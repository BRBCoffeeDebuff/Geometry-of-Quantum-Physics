# 80O · Two turns are too few

[Index](README.md) · [Prior work and test design](menucost-protocol.md) · [Program](menucost.py) · [Data](menucost-data.csv) · [Circle search](menucost-grid.csv) · [Vector trials](menucost-trials.csv) · [Separate inputs](menucost-conditional.csv) · [Design](menucost-risk.csv) · [Replay](README.md#replay)

**One bit is too little, although the minimum average information was less than a quarter of a bit.** A device with a hard limit of 45° and a choice of two turns can produce at most 29.29% negative returns. Three choices allow 40.17%. The quantum example gives 33.33% overall.

The distinction is visible on a circle. The device must steer away from the transverse direction of the preparation to cross the boundary. Sometimes only a tiny arc of directions works. An information average lets the device specialize on those cases. Two fixed options for each incoming arrow cannot reach enough of them.

![A bit gives two choices and misses the projective target. Three choices match the average yet fail on two separately prepared states.](menucost.png)

## Exact maximum for a fixed message alphabet

Keep the [uniform pure preparation, cosine input law and final matched sign](memoryangle.md). A sender knows both $s$ and $x$. The receiver already knows $x$ and gets one of $M$ messages. All other shared or private randomness available to the receiver before the message is independent of $s$ given $x$. Allow any directions chosen according to $x$ and these random coins. Require every used turn to have angle at most $L\le\pi/2$. No trial may be discarded. No timing or other channel carries additional information.

Condition on $x$ and the random coins. We may sample a proposed output for every possible message in advance, even for a stochastic receiver, replacing unused inadmissible values by staying still. Giving those coins to the sender can only help. Given $x$ and height $t=s\cdot x$, the relative preparation azimuth is uniform. For any one proposed output the arc of azimuths yielding $s\cdot x'<0$ has fractional length at most [the previously calculated](memoryangle.md) $p_L(t)$. The union bound is sharp. Place $M$ directions equally spaced around the outer ring of allowed turns. At each height the equal arcs either have disjoint interiors or cover the circle. The sender chooses a successful direction whenever one exists. Hence the maximum is

$$
 B_M(L)=\int_0^1 2t\min(1,Mp_L(t))\,dt.
$$

No sender or receiver needs to know the actual hidden height at the other end beyond the stated inputs. This is a geometric instance of a [standard coding converse](menucost-protocol.md), with exact attainability across all heights.

## A shorter way to calculate it

For $M\ge2$, the absolute azimuth error $u$ to the closest of the possible turns away from the preparation is uniform on $[0,\pi/M]$. A negative sign occurs if

$$
 t\cos L<\sqrt{1-t^2}\sin L\cos u.
$$

Since $t^2$ is uniform, at fixed $u$ the failure probability is $1-1/(1+\tan^2L\cos^2u)$. Integrate using $\tan u$ as variable. With $c=\cos L$,

$$
 B_1=(1-c)/2,\quad B_2=1-c,\quad
 B_M=1-\frac{Mc}{\pi}\arctan(c\tan(\pi/M))\quad (M\ge3).
$$

Use the single-turn result for $M=1$ since its azimuth error can exceed a right angle. At zero cap all bounds vanish. At 90° the one-turn limit is one half and two choices achieve one. As $M$ grows the bound tends to $1-c^2$, the reachability limit even with the entire label.

| Choices | Largest negative fraction at 45° | Minimum cap for one third |
|---:|---:|---:|
| 1 | .146447 | 70.529° |
| 2 | .292893 | 48.190° |
| 3 | .401688 | 40.657° |
| 4 | .445874 | 38.186° |
| Unlimited | .500000 | 35.264° |

The [average dependence](memoryangle.md) of .23057 bit at 45° is compatible with this result. An upper bound on average mutual information does not give a fixed upper bound on the number of output options per trial. These devices also start with a continuous arrow correlated with $s$. This changes the problem from communicating a qubit with independent shared randomness.

## The successful average fails again

Use an independent uniform random rotation of the three possible turns around $x$. With probability $.829832$ use the three-choice maximum rule, otherwise use shared randomness to leave the arrow still. That common decision conveys no label. The resulting overall rate is exactly one third using the unrounded mixing probability $1/(3B_3)$. Rotational symmetry gives the same rate for every input. In ordinary quantum theory the ignored projection along $a$ gives $[1-(s\cdot a)^2]/2$.

The simulation found .332623 for aligned and .333242 for perpendicular preparations, against targets zero and one half. This disproves the tested symmetric implementation. It still leaves open a more careful choice of turns that depends on the intervening device axis.

## Checks and one rejection rule

Run `python3 -B LocalExchange/menucost.py` in the [replay environment](README.md#replay), seed 80015. Independent height quadrature agreed with the azimuth calculation to $10^{-7}$. All seven finite-circle exhaustions returned the regular arrangement as an optimum. Sampling 260,000 direct vector trials per case gave .293612 for two choices, .4032 for three and .414258 for the reserved seven-choice 41° case versus .413778. Clustering the three options at 45° reduced the observed rate to .22285. Repeated directions and a receiver ignoring the message fell back to about .147. Tests share some draws and are simulation controls.

Use the uniformly randomized matched test of [80L](returncost.md) with externally established limits on angular reach, the sender, side channels and the number of settings of the internal memory. Controls must bound total probability error by .006 including preparation, axis matching, loss, timing channels and readout. Count unresolved launches separately and outside the negative count. In 30,000 independent launches reject a 45° cap with at most one additional bit at 9,390 or more negatives. The false rejection bound is $5.53\times10^{-8}$ and the miss bound under the nominal projective law is $5.29\times10^{-8}$, rounded up. These are conditional design calculations. The other numerical variants are diagnostics.

**Decision.** The covering calculation separates memory size from average dependence. It adds a sender, a receiver and a private representation to an example the projector solves in one line. Next ask whether a finite set of messages can meet the exact conditional return curve at the smallest geometrically possible cap.
