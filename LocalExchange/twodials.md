# 90H · Two phase dials and a counter with a reference

[Index](README.md) · [Prior work and test design](twodials-protocol.md) · [Program](twodials.py) · [Data](twodials-data.csv) · [Interpolation](twodials-invert.csv) · [Vertices](twodials-vertices.csv) · [Failures](twodials-failures.csv) · [Angles](twodials-angles.csv) · [Power](twodials-power.csv) · [Replay](README.md#replay)

**Turning the two outputs together can destroy the test.** A counter can listen for one quadrature of the wave. With a shared phase dial it can fire just when its partner falls silent. For the classical inputs below, half the dim trials give doubles and none of the mixed trials do. Two independent dials remove that coordination. The counters may still share a power supply, prior history and noise.

![Two sets of six phases and a classical response that fools shared rotations](twodials.png)

The price of this repair matters. An exact phase pattern gives a strong count test. The first finite-error version below has only **13%** forecast power for the same number of triggers. It would be a poor experiment.

## What changes

Use the three [90G](threequiet.md) mixtures and one direct control. After the mixer rotate each output independently and uniformly through one of six angles. They are multiples of $60^\circ$ in the direct case and those same angles plus $30^\circ$ in a mixed case. Write $D,C_j$ for double probabilities averaged over these choices. They are estimated using **all** triggers of each type.

Condition on the past, classical fields and all underlying counter randomness as before. Each port has its own fixed set of fields on which it stays silent. Assume only ordinary **real convexity** of this set. No invariance under phase change is required. This includes signed quadrature thresholds and displaced energy thresholds. Changing an output dial must affect its detector solely through rotation of the whole incident signal. It cannot rotate that detector's internal reference too. Current choices are independent of the conditioned variables. Neither detector can read the other output or its setting.

## Why six phases suffice

For a single conditioned port let $d$ be the fraction of direct angles causing a click and $f_j$ the fraction at mixer setting $j$. Then at transmission $t\le3/8$,
$$
f_j+f_l\ge d\quad(j\ne l).
$$

First suppose zero is silent. In either [two-row inversion](threequiet.md#two-inversions-and-a-count), the complex coefficients have phases equal to odd multiples of $30^\circ$ and lengths summing to at most one. Absorb their phases into the mixed signals. For any direct angle the two required mixed angles are on the specified grid. If both are silent then real convexity with zero makes the rotated direct signal silent. As the direct angle runs around its grid, each of these two lists is a permutation of the mixed grid. Counting gives the inequality. The $t=0$ case here has $d=0$.

If zero would fire, two antipodal rotations cannot both be silent since their midpoint is zero. Thus $f_j\ge1/2$ for every mixture and again the pair inequality holds. This removes the initial zero-response assumption.

With independent uniform angles on the whole circle the same proof works by rotation invariance of **the choice distribution** for measurable responses. Arbitrary phases of the inversion coefficients are then allowed, provided their magnitudes still sum to at most one. A source of common phase noise alone does not implement two independent choices.

### From one port to doubles

Write $e,g_j$ for the other port. For $de>0$ divide $f$ by $d$ and $g$ by $e$, clipping entries above one to one. Each vector lies in the unit cube with each pair summing to at least one. A linear objective is minimized at a vertex. The vertices are the permutations of $(0,1,1)$, the all-ones vector and $(1/2,1/2,1/2)$. Indeed a zero forces the others to one, a one leaves a triangle, and an interior vertex requires all three pair bounds tight. Minimizing the dot product first over one vector then the other gives at least $3/4$. Clipping can only decrease it.

The independent choices make the conditional double fractions $de$ and $f_jg_j$, including when $de=0$. Average over all earlier variables, with their correlations intact. Hence
$$
\boxed{\sum_{j=0}^2 C_j\ge\tfrac34D.}
$$
The factor is sharp for the pair inequalities alone. Attainment by a physical counter is a separate question. The **transmission** ceiling is sharp by the phase-insensitive example in 90G.

### Broken controls

Use $A=1,B=-0.1,t=0.33$. At the first counter fire if the rotated real part exceeds 0.1 and at the second if it falls below $-0.01$. With a common phase index, three direct angles work for both counters. At mixed angles the two large contributions from $A$ have the same sign, or are both in quadrature with the readout. In quadrature the first counter cannot fire from the weak $B$ contribution alone. Thus $D=1/2,\sum C_j=0$. With independent dials these numbers become $1/4,4/9$. A rule requiring all three bins separately to pass still breaks the independent comparison. So does increasing $t$ to 0.3751 with the critical [90G filters](threequiet.md#a-limiting-input-and-two-broken-controls).

## A first bound for imperfect angles

Use 12 angles 30 degrees apart per port and offset the mixed grid by 15 degrees. Allow mixer angle errors at most 0.02 radians and each output rotation error at most 0.01, with a scalar mask for each local choice. At $t=0.33$ the exact inversion costs at most $\sqrt{2t}/\sin(\pi/3-0.02)$. Each coefficient phase moves by at most 0.02 because the phase of a difference of two unit phasors follows their midpoint up to a fixed quarter turn. For the first port the numerator phase cancels one of those half contributions with the opposite sign. The intended ray stays between the same two neighbouring rotations since $0.02+2(0.01)<\pi/12$.

Resolve each coefficient into a positive combination of those neighbours. A chord spanning at most $\pi/6+0.02$ has radial distance at least $\cos(\pi/12+0.01)$. The total cost is at most
$$
\frac{\sqrt{0.66}}{\sin(\pi/3-0.02)\cos(\pi/12+0.01)}<1 .
$$
Each mixed rotation now participates at most twice. This gives $2(f_j+f_l)\ge d$ for a port silent at zero. If zero fires, each triple of nominally 120-degree-separated rotations still contains zero in its convex hull and at least one must click. Four disjoint triples suffice. Apply the same dot-product argument with $d/2,e/2$ to obtain $\sum C_j\ge3D/16$. This covers no other distortion. A frequency-dependent rotation or gain needs a different analysis.

## Count forecast and replay

Use the [90G incident photon pair, all count probabilities, losses and gate controls](threequiet.md#proposed-comparison). Phase shifts after mixing leave photon numbers unchanged. The ordinary matched prediction remains $D=0.053397$ and $C_j=0.000091$ at 70% efficiency and 0.0001 dark probability per detector. Count a direct double as $Y=0.75$, a mixed double as $-1$ and any other outcome as zero. Choose the four main settings uniformly and record both rotations. Require $200$ in the running product of $(1+Y/2)/(1+0.00005/2)$ within 4,000 trials. This spends 0.005 error alongside 90G under the conditional bias budget. Independently check the distribution and timing of the two phase drives, reference isolation, recovery, unrecorded trials, source occupation and transfer across the pulse spectrum.

| Input | Power with exact six rotations | Sensitivity analysis with weight 3/16 |
|---|---:|---:|
| Matched | above 0.99999 | 0.13068 |
| 1% loss of squared overlap | 0.98123 | 0.00022 |
| 1% extra $(2,1)$ input | 0.99826 | 0.00246 |

These are [fixed-end forecasts](twodials-power.csv) at the stated parameters. The right column is a different statistic and cannot be selected after seeing counts. In particular a finite angular tolerance cannot be inserted into the left column without a proof.

Run **python3 -B LocalExchange/twodials.py** in the [pinned environment](README.md#replay), seed 90008. Direct real interpolation on 180 phase tables, vertex and integer enumeration, 3,600 random convex-response trials, broken controls and 20,000 simulated repetitions per input check the calculation. Tolerance $10^{-9}$ for algebra and six sampling errors plus one count for simulated frequencies. The initial development run failed on array dimensions in the threshold comparison. The corrected comparison broadcasts over rotations separately for each port.

**Decision.** Phase-sensitive receivers can be included conditionally. Independent controlled phase rotations replace a symmetry assumption. They supply no explanation for the single-photon preparation or the action of an individual count.
