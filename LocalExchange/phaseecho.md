# 91M · A forced return at four reference times

[Index](README.md) · [Prior work and test design](phaseecho-protocol.md) · [Program](phaseecho.py) · [Data](phaseecho-data.csv) · [Design](phaseecho-design.csv) · [Checks](phaseecho-checks.csv) · [Power](phaseecho-power.csv) · [Replay](README.md#replay)

**The four waves have to give some of the signal back.** In the short time allowed, almost perfect separation would require each phase to move close to top speed for three overlapping stretches. An arrow going that fast cannot change direction in the overlaps. The arrows would then come close to lining up again. This forces an extra return to one output, even though the input can be dark during any of the individual tests.

![Three linked intervals and the smallest guaranteed extra return](phaseecho.png)

Take four paths, unit maximum relative phase speed in cycles per second and a common normalized intensity capped at $1/.60$ per second. Use the [return port](phasebudget.md) with reference times
$$
 (.2735,\ .775,\ .875,\ 1.3765)\quad\text{in proportions}\quad (2,1,1,2).
$$
For a 1.65-second pulse the expected return is **at least .25025**, versus .25 for four orthogonal signals. This is a lower bound on the effect. A separate calculation at 1.651 still excludes .25. The proof gives no exclusion at 1.652. The [known program](pairedflashes.md) takes 1.80.

## What to measure

Split the same input equally, apply the four phase programs and undo the phases at one randomly drawn reference throughout the launch. Count the return to the equal-sum port, integrating over arrival time. No receiver must identify the pattern in this comparison. Under ideal single-photon optics the four outcomes have probabilities given by the squared output amplitudes integrated in time. At efficiency $\eta$ the return and other singles have probabilities $\eta R$ and $\eta(1-R)$ combined respectively, with silence $1-\eta$ and no doubles. Classical coherent illumination gives the same normalized intensity. Verify timing, amplitude matching, phase speed even during dark gaps, contamination, dark counts, recovery, gate coverage and path visibility separately.

The [registered design](phaseecho-protocol.md) counts all missing, double or ambiguous gates as returns. For $g=.00025$, independently bound aggregate adverse bias by .0000625. Reject the phase and instrument assumptions only for at most 169630928 scored returns in 678184623 independent attempts. The one-sided risk is at most .005. Even with no other imperfections, [power](phaseecho-power.csv) against an instantaneous-reset control falls from .99868 at .9999 efficiency to effectively zero at .999. A normalized coherent intensity comparison would require its own noise budget. For actual counting the [shorter pulse](phasebudget.md) is much more attractive.

## Why there must be a return

Use [91K](phasebudget.md) notation $q(t)=(e^{2\pi i x_j(t)})_{j=1}^4/2$. Write $w_i$ for the four normalized reference weights, $t_i$ for their times and
$$
 H(s)=\sum_i w_i|\langle q(t_i),q(s)\rangle|^2,\quad
 F(s)=\sum_i w_i K(s-t_i),\quad K(u)=\cos^2(\pi\min(|u|,1/2)).
$$
The observed return is $R=\int Hp$ with $\int p=1$, $0\le p\le 1/.60$. The old projection bound gives $H\ge F$. The new step is that **at least one** of the following windows has $H-F\ge.0045$ everywhere.

| Window | Short reference | Maximum allowed lag in the contradiction |
|---|---:|---:|
| $S_1=[.60,.65]$ | .2735 | .016 |
| $S_2=[.50,.55]$ | .875 | .032 |
| $S_3=[1.10,1.15]$ | .775 | .032 |

Assume the contrary and pick $s_j\in S_j$ with smaller excess in each. Subtract from all four phases the integral of the midpoint of their largest and smallest instantaneous velocities. Equivalently first remove any common phase by subtracting one channel, so only Lipschitz differences are differentiated. Each new velocity lies in $[-1/2,1/2]$ almost everywhere. All probabilities stay fixed.

For an interval of length $l$ in the table, $.325\le l\le.3765$. Write $d=l/2-|\Delta x|$ for the lag of a particular arrow. If $d\ge a$, its real projection exceeds $\cos(\pi l)$ by at least $2\sin(\pi(l-a))\sin(\pi a)$. All other projections are at least $\cos(\pi l)$. Averaging the four and squaring gives an excess over $K$ of at least
$$
 \cos(\pi l)\sin(\pi(l-a))\sin(\pi a).
$$
The first two factors exceed .37 and .79. Multiplying by the applicable weight $1/3$ or $1/6$ gives more than .0045 for the listed $a$. Every other term contributes nonnegative excess. Thus **each** arrow has lag below its listed bound.

For a given arrow choose the sign of its displacement in chronological order. Lag is the integral of $1/2$ minus its signed velocity, nonnegative on every subinterval. Opposite signs on two stretches would cost at least their overlap in combined lag. The overlaps are at least .05 and .10, larger than .048 and .064. The sign therefore persists. The lag on the whole stretch from .2735 to $s_3$ is below .080. Its length $L$ is between .8265 and .8765. Each final relative phasor differs by less than $2\pi(.080)$ from one of $e^{\pm i\pi L}$. Its real part is below $-.34$. Thus the first reference alone gives excess at $s_3$ greater than $.34^2/3$, contradicting the choice of $s_3$ since $K(L)=0$.

## Let the source avoid the window

The previous step gives three possible lower costs $F+.0045\mathbf1_{S_j}$. Minimize each over **all** admissible exposures and take the smallest of the three answers. No lower bound on the light in any window is required.

The [certificate](phaseecho-data.csv) uses steps $h=1/2000,1/4000,1/8000$ and two separate endpoints per cell. The extra cost is constant inside each cell. The derivative of $F$ is Lipschitz with constant $2\pi^2$, so interpolation costs at most $\pi^2h^2/4$. Each endpoint's linear basis function can carry mass at most $h/(2\cdot.60)$. Fill the cheapest endpoints to capacity until their total mass is one, then subtract the interpolation error. This relaxation is valid even if those endpoint masses could never arise together. The program uses rational arithmetic, $3.14159265358<\pi<3.14159265359$, lower alternating series through degrees 18 or 19 and downward rounding for the kernel. Columns numerator and denominator specify the lower bounds exactly.

At the finest step the three bounds are .25026222, .25027966 and .25027966 rounded down. Omitting the linked intervals gives only .24999836. The test at 1.651 gives at least .25001977. A shorter pulse could be padded in darkness. The minimum exists by [compactness](pairedflashes.md), so it exceeds 1.651. If $M=4B$ denotes the unit-diagonal signal Gram matrix up to conjugation, $\max_{i\ne j}|M_{ij}|\ge4g/3$ at 1.65 by the matrix row sum bound on $B-I/4$. This is a statement about imperfect overlaps, separate from a count of wrong decisions.

Run **python3 -B LocalExchange/phaseecho.py** in the [pinned environment](README.md#replay), seed 91013. The [design](phaseecho-design.csv) matches scalar costs at .15, .50 and .65 with the inner two probes fixed, then rounds to convenient weights. The proof tests only the frozen values. [Independent optical checks](phaseecho-checks.csv) compare direct quadrature and matrix return on 300 paths within $10^{-8}$. Two counter-rotating groups give .50. Instantaneous changes of sign give .25 by violating the speed premise.

**Decision.** The vector obstruction has a finite margin. The small improvement in minimum duration has little experimental leverage on its own. A return to a test port is distinct from an error at a working receiver.
