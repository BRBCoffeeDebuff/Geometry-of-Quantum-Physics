# 79J · One meter with no source flag

[Index](README.md) · [Prior work and test design](oneknob-protocol.md) · [Program](oneknob.py) · [Data](oneknob-data.csv) · [Designs](oneknob-design.csv) · [Spectrum](oneknob-spectrum.csv) · [Samples](oneknob-trials.csv) · [Meter](oneknob-profiles.csv) · [Bench](oneknob-bench.csv) · [Replay](README.md#replay)

**Yes. The receiver can dispense with the source flag.** The wave tilts a little differently on every launch. At the other end, a meter compares the imbalance it receives to a random threshold. The two devices never have to agree on a random number or on which rule to use this time. Increasing the share that arrives at the plus pad can only help it win.

There are at least **two** intermediate examples. They do require carefully matched distributions of tilts and thresholds. They even agree on every output probability when we turn the analyzer. Their responses to the same known input split are quite different.

| Pair | Mean incoming polarization along the intended direction | Mean fraction moved | Plus probability if we feed the meter 70/30 directly |
|---|---:|---:|---:|
| More inputs near the edge of the tilt range | .762760 | .281495 | .836796 |
| More thresholds near the edge of their range | .874019 | .309310 | .696826 |

![Different monotone responses give the same angular scan. Exchanging the two meters or dropping a sampling weight breaks that match.](oneknob.png)

At analyzer height .4, **both pairs** report .7 on average. The incoming split fluctuates. Clamping that split to 70/30 in a separate calibration experiment changes what the meter sees. That distinction makes the extra structure testable.

## A geometric recipe

Use the two-mode sphere, with the intended preparation at the north pole. In a classical implementation choose a fully polarized unit wave $r$ with forward component $U$ and an independent uniform azimuth. The analyzer direction $n$, chosen independently, has height $z=n_3$. The arriving plus share is $(1+t)/2$ with $t=n\cdot r$. The receiver answers plus if $t>T$. Here $T$ is a threshold in $[-1,1]$, unrelated to sweep time. It is independent of the wave and the setting.

A beta draw with parameters $a,b$ means density proportional to $x^{a-1}(1-x)^{b-1}$ on $[0,1]$. The recipe uses two kinds of number $L$.

* **Edge** uses $L=1/2$.
* **Band** draws $B$ from the symmetric beta law with both parameters $5/4$, then sets $L=\min(B,1-B)$.

Use edge at the source and band at the meter for the first pair. Swap these design choices for the second. The choices stay fixed during a run. Make all draws on the two sides independently.

1. **Source.** Multiply $L$ by a beta draw with parameters $1,1/4$ to obtain $y$. Set $U=\sqrt{1-y}$. Accept with probability $1/(\sqrt2\,U)$, otherwise draw the source variables again.
2. **Meter.** Multiply its own $L$ by a beta draw with parameters $1/2,3/4$ to obtain $w$. Accept with probability $1/[2(1-w)]$, otherwise repeat the meter draw. Give $\sqrt w$ a fair random sign to get $T$.

This is a way of sampling a distribution before use. No experimental launch is dropped. Each sampler terminates almost surely with at most two proposals in expectation. The source lies within $45^\circ$ on the **state sphere**, and $|T|\le1/\sqrt2$. Thus the north setting always gives plus and the south always gives minus, apart from events of probability zero. The probability response is continuous and strictly increasing inside the active band. Outside, it must flatten. A strictly increasing probability on the whole interval cannot give certainty at any $U<1$. The symmetry under exchanging the two pads is in the probabilities. A fixed nonzero threshold need not reverse the individual answer.

## How the tilted beam and the meter cancel different errors

The quantity usually called the Born probability here is just the standard squared overlap with a pure two-mode direction. In signed form its angular law is $z$. We must eliminate every higher angular harmonic. Averaging the source azimuth multiplies each Legendre polynomial of the setting by the source's moment of that degree. The meter can therefore miss some harmonics if the source removes exactly those harmonics.

Let $g(t)=E[\operatorname{sgn}(t-T)]$. It is odd. By the [addition theorem](https://dlmf.nist.gov/14.18.E1), the degree $l$ coefficient of the averaged signed answer is the product
$$
 E[P_l(U)]\ \frac{2l+1}{l(l+1)}E[(1-T^2)P'_l(T)]\qquad(l\ge1).
$$
Indeed integrating the Legendre equation from $T$ to 1 gives the second factor after averaging the step. This argument uses projections in $L^2$, with bounded integrands. It does not require pointwise convergence of the series.

For $l=2m+1$ define the polynomial
$$
 F_m(c,x)=\sum_{j=0}^{m}\frac{(-m)_j(m+3/2)_j}{(c)_j\,j!}x^j
$$
using rising factorials. Substitution in the Legendre equation or the [Jacobi formula](https://dlmf.nist.gov/18.5.E7) gives
$$
 P_l(U)=U F_m(1,1-U^2),\qquad
 P'_l(T)=P'_l(0) F_m(1/2,T^2).
$$
The acceptance weights remove the front factors $U$ and $1-T^2$ inside the moments, up to nonzero normalizations. A beta variable $D$ with parameters $c,5/4-c$ has $E D^j=(c)_j/(5/4)_j$. Thus for either side
$$
 E_D F_m(c,LD)=F_m(5/4,L).
$$
This last polynomial is the Jacobi polynomial $P_m^{(1/4,1/4)}(1-2L)$ normalized to one at $L=0$. Its weight is symmetric about $1/2$. If $m$ is odd it vanishes at the midpoint. If $m>0$ is even, its mean on the lower half with that weight equals its full mean, zero by orthogonality to constants.

One factor therefore vanishes for every odd degree above one. More concretely the midpoint kills $3,7,11,\ldots$ and the folded band kills $5,9,13,\ldots$. Even degrees including zero vanish by the odd response. Only the linear term remains. The averaged response is continuous because the threshold has no atoms, so its equality to a multiple of $z$ holds everywhere. North-pole certainty fixes the multiple to one. Rotating the apparatus together leaves the result unchanged.

## Predictions and falsification

Write $A=E U$. The degree-one identity gives $A(1-E T^2)=2/3$. For uniform settings the imbalance of any unit input is uniform on $[-1,1]$. Integrating the movement to the winning pad gives $W=(1+ET^2)/4=1/2-1/(6A)$ as in [79I](justtheshares.md). This is a dimensionless fraction of a fixed action. The decision rule and the one-unit transfer are separate assumptions.

The direct calibration values in the table use a second calculation. Up to normalization the two threshold densities for $|t|<1/\sqrt2$ are
$$
 p_{\rm edge}(t)\propto\frac{(1/2-t^2)^{-1/4}}{1-t^2},
 \qquad
 p_{\rm band}(t)\propto B_{(1/2-t^2)/(1-t^2)}(3/4,5/4).
$$
Here $B_x$ is the incomplete beta integral. For the band density condition on $L$, change from $D$ to $t^2=LD$, and integrate $(L-t^2)^{-1/4}(1-L)^{1/4}/(1-t^2)$ over $[t^2,1/2]$. Substituting $(L-t^2)/(1-t^2)$ gives the expression. The two curves behave quite differently at the edge.

As a **follow-up design** after the calculation, use 2,048 independent calibrated classical launches with a direct 70/30 split. Preserve total action, spectrum, polarization response, pulse length and detector recovery. Blind the meter to the bypass choice. Permit at most .01 absolute systematic probability error including imbalance uncertainty and missed events. Reject a specified pair if the plus frequency differs from its predicted value by more than .06. With both tests and Hoeffding, family false rejection is at most $4e^{-2(2048)(.05)^2}<.00015$. The .13997 separation exceeds the combined tolerance. If the meter changes when disconnected from the source, the test no longer isolates the proposed independent law. Ordinary quantum counting and classical intensity at a nominal 70/30 setting both give .7 in their respective units. Our bypass is a calibration of a classical decision circuit.

## Reproduction and decision

Run `python3 -B LocalExchange/oneknob.py` in the [pinned environment](README.md#replay). The [spectrum](oneknob-spectrum.csv) checks through degree 41. The [direct angular integral](oneknob-data.csv) instead uses the fraction of an azimuth circle above threshold. Its largest error for the matching pairs at the finest order was below .000005. [Independent draws](oneknob-trials.csv) used seed 79010, 240,000 launches per design and common draws across checked angles. Maximum rate error for the two matching pairs was .002055 or less, with marginal standard error at most .001021. [Meter calibration](oneknob-bench.csv) compares the separate density integral with samples. Using both edges gave errors over six percentage points. Dropping both sampling weights also failed. Neither a grid nor reused settings count as extra independent trials.

**Decision.** A monotone response with no shared source flag works at two intermediate alignments. Matching the distributions has taken over the work of that flag. We still lack a physical reason for the matching, for the random draws, for moving the action or for an exclusive record. The squared projection remains the shorter prediction. The next check is whether smooth, ordinary noise can do the same job.
