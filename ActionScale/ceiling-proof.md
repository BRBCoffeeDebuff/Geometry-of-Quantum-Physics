# 33J · The sharp ceiling for a fixed past

[Physical picture](ceiling.md) · [Protocol and related results](ceiling-protocol.md) · [Exact symmetry](blind-proof.md)

## A distance defined by comparisons

Use the one real coordinate $q$ of 33I. Divide it by the square root of the source action budget. Now $\|q\|\le1$ and one unit of credit is the entire budget. Write $x=P_-q$ for a past. A **single-deadline** assignment $f(x)$ must obey

$$
0\le f(P_-q)\le\|q\|^2,\qquad
|f(P_-q)-f(P_-Jq)|\le\epsilon
$$

on the whole real $L^2$ unit ball. Causality is built into the argument $x$. There is no differentiability or additivity requirement. Setting the future to zero makes $\|x\|^2$ the strongest direct bound from possible completions. No irreversible detector dynamics or consistency between different deadlines is assumed.

Connect pasts $x,y$ by one undirected edge when some allowed input realizes the two pasts in the second inequality. For every $n$ let $V_n(x)$ be the infimum of $\|x_n\|^2$ over paths of exactly $n$ edges from $x$. Include the empty path. The greatest possible assignment, simultaneously on every past, is

$$
\boxed{f_*(x)=\inf_{n\ge0}\{n\epsilon+V_n(x)\}.}
$$

Each path bounds every permissible assignment by telescoping. The right side itself is nonnegative, is at most $\|x\|^2$ by the empty path and changes by at most $\epsilon$ on an edge since that edge can be prepended in either direction. This is the [Pasch–Hausdorff envelope](ceiling-protocol.md) on the comparison graph, independently on each connected component. It is sharp as a rule, with no claim of material realization. For $\epsilon>0$ there is no need to try $n\epsilon$ larger than the best bound found. For zero error 33I gives zero, even without continuity. For each fixed $x$, the limit as $\epsilon\downarrow0$ is zero by first fixing a finite path ending arbitrarily close to zero.

## From the wave to a control problem

In the log-time coordinates of 33I the map from future to past is $-m(w)=-\operatorname{sech}(\pi w)$. Let $A$ be the past-to-past block of $J$. It commutes with log-time translations and is skew-adjoint. Its multiplier is imaginary, of modulus $a(w)=|\tanh(\pi w)|$ by orthogonality of $J$. The sign is $+i\tanh(\pi w)$ with the transform of 33I. Indeed the reflected kernel is the principal value $1/[2\pi\sinh((v-u)/2)]$ on integration variable $v$. Its positive-frequency sine integral follows by expanding $1/\sinh(t/2)$ on $t>0$ and summing the partial fractions of $\tanh(\pi w)$. Alternatively differentiate the product for $\cosh(\pi w)$ to get the same sum. Only the phase used to reconstruct a waveform needs this sign.

An edge out of $x$ applies $J$ or $J^{-1}=-J$ to $x$ plus an arbitrary future. Choosing either sign only changes overall signs at later steps, without changing any cost. At successive steps remove powers of $i\,\mathrm{sgn}(w)$ from the past amplitudes. More explicitly, write the Fourier past at step $j$ as $i^j z_j$ and the Fourier future as $i^{j+1}u_j$ on $w>0$, with conjugate values on negative frequencies. Include the Plancherel weight of the paired frequencies in the norm. The positive-frequency recurrence becomes

$$
z_{j+1}=a z_j-m u_j,\qquad
\|z_j\|^2+\|u_j\|^2\le1,\qquad
V_n=\inf\|z_n\|^2 .
$$

The future in the next comparison is freely chosen. No single wave executes all the steps. Treating this as repeated rotations of one wave would merely cycle through four states.

One can align every control with the current component at each frequency and avoid overshooting zero. For any complex strategy start with the initial modulus, then use $\min(|u_j|,a|z_j^{\rm new}|/m)$ in the aligned strategy. The reverse triangle inequality proves inductively that the new amplitudes are never larger and every action constraint still holds. The argument also proves monotonicity under reducing $a$ and increasing $m$. If all angles are equal with $a=\cos\theta,m=\sin\theta$, the exact optimum for a unit direction with initial length $r$ is

$$
V_n=\cos^2\left(\min\{\pi/2,\arccos r+n\theta\}\right).
$$

One spends the available orthogonal amplitude $\sqrt{1-r^2}$ until zero can be reached, then stops. For unequal angles the budget is shared across frequencies.

## Upper and lower checks

Attach nonnegative prices $\lambda_j$ to the constraints. Working backward with $p_n=1$ and strictly positive prices, complete the square at each frequency,

$$
p_j=\lambda_j+\frac{a^2 p_{j+1}\lambda_j}{\lambda_j+m^2p_{j+1}},
\qquad
u_j=\frac{a m p_{j+1}}{\lambda_j+m^2p_{j+1}}z_j .
$$

The first expression gives the lower bound
$\int p_0|z_0|^2-\sum_j\lambda_j\le V_n$
using the weighted frequency integral. Indeed this is the infimum of the terminal cost plus the priced excesses, which are nonpositive on feasible paths. Maximizing the lower bound over prices is convenient. **No duality equality is needed.** Forward application of the second expression with each control shortened to fit the remaining norm produces an actual path and an upper bound. Numerical prices minimize the negative lower bound with derivative one minus the load at each step. Zero prices are approached by a positive floor. Optimizer status alone is never a certificate.

[Data](ceiling-data.csv) use the past $g_k/\sqrt2$ of 33I. For $w>0$ its action density is
$$
\frac{(e^{-2(w-k)^2}+e^{-2(w+k)^2})^2}{\sqrt\pi(1+e^{-4k^2})}.
$$
It integrates to $1/2$. The hypothetical one-step control wiping out the past costs a total load $\int |z_0|^2/m^2$, half the inverse cost in 33I. This exceeds one for every case here. Unlimited inversion is an invalid shortcut.

For the primary pulse the best numerical answer is .13292614. With no comparisons the limit is .5, with one it is .16537351, and three or more already cost at least .15. The primary continuous integral was checked independently of midpoint quadrature by [monotone brackets](ceiling-bracket.csv). Integrate the exact Gaussian mass of each bin through $w=4$ by error functions. For the lower bound use $a,m$ at the left endpoint and discard the tail, which makes every control task easier. For the upper bound use the harder right endpoint and reserve the entire tail mass as uncancellable. When the multipliers are constant on a bin, projecting every control in the bin onto the initial shape cannot increase the cost or loads. Hence one amplitude per bin suffices. The last mesh gives .1329258967 to .1329263920 including the turn cost. These are floating-point evaluations of analytic inequalities, without directed rounding. The much smaller price gap on a fixed mesh is a separate error.

The [direct check](ceiling-check.csv) optimizes the intermediate pasts without prices or the recurrence for $p$, and tests the equal-angle solution. Maximum discrepancy below $1.5\times10^{-9}$. Refined [mesh and window checks](ceiling-grid.csv) differ by at most $4\times10^{-9}$ from the reference. The [full step scan](ceiling-scan.csv) has maximum numerical gap below $8\times10^{-9}$. Tiny signed differences can reflect roundoff. The other table entries are estimates, without the separate monotone bracket.

## A simpler admissible competitor

Use $B$ of 33I with $g=g_k$ and let $s=\|P_+Jg\|^2$. Its exact unit-ball phase defect is
$$
d=\frac{s+\sqrt{s(4-3s)}}2 .
$$
Indeed the difference form $B(q)-B(Jq)$ is the sum of $gg^*-(Ja_0)(Ja_0)^*$ and $a_0a_0^*-(Jg)(Jg)^*$ with $a_0=P_-Jg$. The two supporting planes are orthogonal. The first block has trace $s$ and determinant $-s(1-s)$ on its two-dimensional span, with the other block giving opposite eigenvalues. Degenerate endpoints follow by continuity. Scaling $B$ by $\min(1,\epsilon/d)$ gives a concrete feasible rule, with the unscaled rule allowed at $d=0$. It gives only .03551 on the primary pulse, far from sharp. For $k=3$ it already gives **.5** even at .01 tolerance. In contrast the unscaled running credit $\|x\|^2$ has supremum defect one since $m$ approaches one at low frequency.

## What the programmed pairs require

The [primary coefficients](ceiling-path.csv) include square-root bin weights for spacing .025. The [loads](ceiling-design.csv) give the two prices. The second design multiplies the two previously optimized futures by .96 without rescaling the incoming past at either step. Its later past is recomputed from the first pair. This leaves margin for finite preparation error. In the continuous version use the analytic spectrum and recurrence at those prices before multiplying the futures by .96.

The sharp envelope uses the action completion. Arbitrary log-frequency controls need not have finite ordinary field energy. To approximate the margin design start with the smooth prescribed past. Approximate each future in action norm by smooth compactly supported future coordinates. At the following step retain the entire rotated previous waveform and modify its future by a smooth compactly supported future addition approximating the desired replacement. This preserves the past exactly and keeps finite field energy since $J$ preserves the finite-energy domain. Orthogonality bounds accumulated waveform error by the sum of approximation errors. Strict margin then suffices. For the final short completion approximate cancellation of the last future in the same way. No exact band limit, hardware cost or bounded input power is claimed. Action-norm approximation alone does not guarantee a small output error of an arbitrary instrument. Independent calibration of the resulting report error or exact prefix and turn preparation is necessary.
