# 68R · Three visits reveal a direction that every pair misses

[Index](README.md) · [Prior work and test design](thirdaxis-protocol.md) · [Program](thirdaxis.py) · [Data](thirdaxis-data.csv) · [Pair paths](thirdaxis-pairs.csv) · [Controls](thirdaxis-controls.csv) · [Grid](thirdaxis-grid.csv) · [Trials](thirdaxis-trials.csv) · [Replay](README.md#replay)

**Two devices can agree on every test using any two of their analyzers and separate on the third visit.** Send equal, mutually incoherent power down the four accepted directions of A. A visit to B means passing through B and back through A. A visit to C works the same way. Count the fraction of the original power that reaches the end.

Both devices pass 19.57% through BBC. Change the order to BCB. The first still passes 19.57%. The second passes 9.78%. Returning to A has left a direction inside A. In the second device switching between the other two analyzers turns that direction again. Repeating a visit avoids the extra loss.

![The two arrangements first separate at three visits. The gap peaks at a relative internal angle of 45 degrees](thirdaxis.png)

## What one comparison settles

A simple proposal assigns two numbers $x,y$ between zero and one to each fresh preparation, with any joint distribution. Each visit succeeds independently given those numbers, with chances $x$ at B and $y$ at C. The same source feeds both orders. The mean through a word with $b,c$ visits of each type is $E[x^b y^c]$. Selection of survivors can bias the distribution in the middle. It cannot make the final mean depend on order.

For ideal orthogonal filters in finite dimension choose the initial state $A/r$, with $r$ the rank of A. The following are equivalent.

1. The two final means for BBC and BCB agree exactly.
2. The operators $X=ABA$ and $Y=ACA$ restricted to A commute.
3. A pair of fixed chances reproduces **all** successful visit words of arbitrary length.

Ordinary wave optics propagates each input vector and sums its surviving power. Quantum mechanics uses the same product of projections and the trace rule for successive successful outcomes. For a word with product $W$ in right-to-left time order both give $\|W\|_F^2/r$, with the Frobenius norm. In particular
$$
 D=p(BBC)-p(BCB)
 =\frac{\operatorname{tr}(X^4Y^2-X^2YX^2Y)}{r}
 =\frac{\|[X^2,Y]\|_F^2}{2r}.
$$
Expand the square and cycle the trace to obtain the last equality. Since $X$ is positive it is the unique positive square root of $X^2$, so vanishing implies commutation with X. Simultaneous diagonalization then supplies a uniform draw of one common eigenvector, with $x,y$ the **squares** of its two eigenvalues. This proves sufficiency. The fixed-chance proposal gives equality directly, completing the proof. It concerns visits that returned through A each time.

Both $X^2$ and $Y$ are positive contractions. Subtracting half the identity from each leaves the commutator unchanged while reducing both norm bounds to $1/2$. The operator norm of the commutator is at most $1/2$, giving $0\le D\le1/8$. Equality is possible. If the source is biased, even zero difference can hide noncommutation. Sending only the vector $f_1$ below blocks both words immediately.

## A matched pair you can construct

Use twelve orthonormal directions, real coordinates suffice. A consists of two planes with bases $e_j,f_j$ for $j=1,2$. Call the eight extra axes $g_j,h_j,k_j,l_j$. Let $t=(u,1-u)$, $v_j=\sqrt{t_j}e_j+\sqrt{1-t_j}f_j$ and $0\le s\le1$. Take the spans of these vectors for each j.

| Filter | First direction | Second direction |
|---|---|---|
| B | $\sqrt{s}e_j+\sqrt{1-s}g_j$ | $k_j$ |
| C | $\sqrt{s}v_j+\sqrt{1-s}h_j$ | $s\sqrt{d_j}k_j+\sqrt{1-s^2 d_j}l_j$ |

The first arrangement has $u=1,d=(1/2,1/2)$. The second has $u=1/2,d=(1,0)$. For AB and AC the singular values of the overlap of the two frames are $\sqrt{s},\sqrt{s},0,0$. For BC the multiset is $s\{\sqrt{t_1},\sqrt{t_2},\sqrt{d_1},\sqrt{d_2}\}$, identical for these two choices. The added directions allow matching BC without contributing to excursions from A. By the [two-filter calculation](missingbits.md), **every** outcome history of any ordered pair agrees, starting uniformly in the accepted space of the first. This includes both outcomes at each switch. Repeating the current sharp measurement adds a deterministic outcome. The comparison excludes inputs aimed at a specific named axis.

On each plane the two restrictions are $s$ times the rank-one projections onto $e_j$ and $v_j$. In a nonempty word of $n$ visits with $k$ switches between B and C, every switch contributes a squared overlap $t_j$. Thus
$$
 p(w)=s^{2n}(t_1^k+t_2^k)/4,\qquad
 D=s^6u(1-u)/2 .
$$
Use $t_j^0=1$ even for perpendicular directions. The devices agree for every $k\le1$. At $s=.96$ they separate by .0978447 at BCB. At $s=1$ the rotated pair attains $1/8$. Zero coupling gives zero throughout. The angle sweep tests this formula between the two arrangements. It holds the pair spectra equal only at the specified comparison points.

**A classical alternative survives.** Pick a plane fairly. Give the first visit chance $s^2/2$, a repeat $s^2$ and a switch $s^2t_j$. Remember which visit came last. This reproduces the entire displayed law for the example. The added memory shows exactly which assumption the comparison probes. For general filters ordinary wave propagation is the shorter rule.

## How to check it

Randomize two equal batches of 5,000 independent prepared launches. Count final success, recording all missing outputs as zero. Reject fixed chances if the observed difference exceeds .048922361856. With absolute bias per survival mean at most .005, Hoeffding on the difference gives at most $\exp[-5000(.048922361856-.010)^2]<.000514$ for false rejection and separately for missing the specified rotated alternative. This is one planned comparison. The simulation's controls are diagnostic. Linear intensity measurements need their own noise calibration.

Calibrate the four source weights and coherences, filter axes, path efficiencies and false responses independently. Exchange arms while keeping logical labels. A factor of two loss confined to BCB in the first arrangement duplicates the entire primary signal. Such a device fails the bias requirement. Finite agreement alone cannot prove exact commutation.

The program propagates full frames independently of the reduced calculation, tests every pair in both directions through eight switches, all visit words through length four, a common complex basis change, 700 randomly chosen complex triples, and the perturbed $u=.35$ case. The grid error falls from .00295 to below $10^{-14}$ as the optimum is resolved. The [trial table](thirdaxis-trials.csv) uses 20,000 independent simulated comparisons per case, seed 68018, five standard errors for its means and $10^{-9}$ for algebra. No instrument has been run. Nothing here fixes the amount paid by a detector.
