# 66X · How much loss hides a local explanation?

[Index](README.md) · [Prior work and test design](tapefficiency-protocol.md) · [Program](tapefficiency.py) · [Data](tapefficiency-data.csv) · [Refinement](tapefficiency-grid.csv) · [Predictions](tapefficiency-law.csv) · [Trials](tapefficiency-trials.csv) · [Replay](README.md#replay)

How efficient must the three lamps be before the local threshold explanation fails? It depends on the entrance splitter. Put a quarter of the power in the untouched arm and equal efficiencies above **two thirds** are enough. Start at half instead and the cutoff is **$1/\sqrt2$**.

Below or at the cutoff we can give explicit local instructions that reproduce the entire ideal one-photon table for every tap setting and every phase. Above it no fixed assignment to the repeated complex pulses works, even with unlimited prior coordination. The only record required here is the three bits on each launch.

![The common efficiency cutoff and the stronger unequal-power comparison needed by unequal lamps](tapefficiency.png)

The right panel shows a pitfall. At one unequal calibration the half-power comparison fits. Move the tap from .442 to .194 of the input, and the same lamps need 100.75% of the available probability. The excess is small but impossible.

## Set the optical and statistical assumptions

Use [66W's amplitudes](watchedtap.md) with fixed $a\in[0,1]$, adjustable extraction $0\le z\le1-a$, and independent downstream phase plates. Write $x,y$ for the two final powers, $x+y=1-z$. A local classical station can use its whole complex input in the common pulse mode and a setting-independent random seed. It must reuse its answer at fixed seed for an identical local input. No tags, extra inputs or communication are allowed. The benchmark has one excitation, no dark events and efficiencies $h,l,c\in[0,1]$ for A,B,C, renaming the late lamps so $h\ge l$. A, B and C alone have probabilities $hx,ly,cz$ respectively. The remaining probability is blank. Multiple marks are forbidden.

At tap $z$, the largest attainable $x$ or $y$ is

$$
 g(z)=\tfrac12(\sqrt a+\sqrt{1-a-z})^2.
$$

The other endpoint of either late power interval is $1-z-g(z)$. Continuous variation of the relative phase fills this interval. A common phase change on the surviving arms can give any desired argument to one chosen nonzero final amplitude, leaving the tap input alone.

## Exact condition

Define
$$
 R(z)=cz+(h-l)g(z)+l\min\{1,2g(z)\}.
$$
The local model exists **if and only if $\max_z R(z)\le1$**.

**Necessity.** Fix $z$, put $g=g(z)$, and choose repeated local powers $x=g$, $y=\min(g,1-g)$ and $z$. These values need only coexist in pairs.

* For the AC and BC comparisons choose the same tap $z$. Each specified late power is in its allowed interval. For $y=1-g$ use $1-g\ge1-z-g$.
* For AB, if $g\ge1/2$, choose no tap. Then $x+y=1$ and $g\in[1/2,g(0)]$. Otherwise choose $1-2g$ for the tap. This is possible since $2g\ge a$, and quadrature gives $x=y=g$.
* Set the two late phases in the AB row first. Rotate the surviving arms together in each of AC and BC to match the repeated complex field at the selected late lamp. This leaves C unchanged.

Under the local premise, the three repeated inputs give three random bits defined on one probability space. Each pair must be disjoint because no coincidences are allowed in its joint setting. Their expected sum is $hx+ly+cz=R(z)$, proving the bound.

**Sufficiency.** Use a unit interval of shared random instructions.

1. On a part of length $l$, enable both A and B with complementary uniform thresholds $U,1-U$.
2. On a separate part of length $h-l$, enable A alone with a uniform threshold. Disable both on the remaining part.
3. Treat a disabled threshold as infinity. Let $K$ be the smaller of the two thresholds. Order the instructions by decreasing $K$, breaking ties uniformly within any atom. Give C the rank $V$ in $[0,1]$ at preparation. It fires when $V<cz$.

A and B light when their own power exceeds their assigned threshold. They have the correct marginals and cannot fire together since $x+y\le1$. The probability of at least one threshold **below** $g$ is $(h-l)g+l\min(1,2g)$. Therefore $R(z)\le1$ leaves at least $cz$ of the instructions with both thresholds at least $g(z)$. Our ordering puts those instructions first for **every** tap simultaneously. The rank is uniform. Thus C has probability $cz$ and never coincides with either late lamp. At run time each lamp only needs its own instruction and power. All other output probabilities follow.

## Finding the strongest test

For equal efficiencies $\eta$, below $z_*=2\sqrt a-2a$ the demand is $\eta(1+z)$. Above it the demand is $\eta(1+2\sqrt{a(1-a-z)})$. The maximum is $\eta(1+z_*)$, including the one-arm limits $a=0,1$. Hence the common cutoff is $1/(1+z_*)$.

For unequal efficiencies write $r=\sqrt{1-a-z}$. Each side of $r=1-\sqrt a$ gives a quadratic with nonconstant part $b\sqrt a\,r+(b/2-c)r^2$, where $b=h+l$ below that value of $r$ and $b=h-l$ above it. Check both endpoints of each interval and $b\sqrt a/(2c-b)$ when $2c>b$ and the point is inside. There is no fit to the measured record.

At $a=.45$ with $(h,l,c)=(1,.2,.85)$, the 66W choice gives $R=.975395$. The maximum is $1.0075$ at $z=7/36$. Checking only the easier half-power inputs would incorrectly suggest global feasibility. At eight uniform tap intervals the maximum error for this example is .00004485. A half-step offset grid of eight phases misses the constructive power by .03045. The [two refinements](tapefficiency-grid.csv) are different numerical errors.

## Independent checks and risk

For 56 splitter and efficiency combinations, solve a finite linear program over all eight assignments to the three repeated bits, imposing each tested pair's zero joint probability. The largest common multiplier of the efficiencies, capped at one, agrees with $1/\max(1,\max R)$ to $10^{-7}$. The program solves only the necessary subproblem. The sufficiency proof handles all remaining settings. Independently partition the seed interval at the actual firing boundaries of all three lamps. At the feasible scale the resulting eight cell probabilities agree with the target within $10^{-9}$ at both endpoints, the maximizing tap and 30 other taps, with four relative phases each.

For $a=.5$, $(h,l,c)=(.98,.62,.90)$, the maximizing tap is .414214 and the ideal mean disagreement is $2R/3=.78186$. The [66W source mixture](watchedtap.md) and .0001 false probability per recovered lamp give .75703 by direct enumeration and by the generating-function calculation with subset detection probability $\sum_{i\in S}\eta_i p_i$. The sampled mean was .75770. The unused lamp's records stay in the tables.

With 20,000 independent uniformly randomized settings and total adverse bias .015, a score above .72 has false rejection at most $\exp[-40000(.72-2/3-.015)^2]$ and miss risk at most $\exp[-40000(.75702-.72-.015)^2]$ for the noisy benchmark. Independently calibrate input occupations, phases, tap power, losses, backgrounds and gated readout. Monitor local waveforms, timing and every miss. The precision budget needs justification even when the nominal transformations are perfect. The proof assumes identical conditional inputs. It does not explain how actual lamps could communicate the required instructions or store the photon's energy.
