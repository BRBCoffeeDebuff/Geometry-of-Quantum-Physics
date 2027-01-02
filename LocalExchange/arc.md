# 63D · How a deadline bends the least disturbing path

[Index](README.md) · [Prior work and test design](arc-protocol.md) · [Program](arc.py) · [Data](arc-data.csv) · [Broken controls](arc-controls.csv) · [Random systems](arc-tests.csv) · [Steps](arc-steps.csv) · [Path](arc-series.csv) · [Replay](README.md#replay)

For a fixed deadline we can work out the smallest possible area under the missing-mark curve. In the ideal case where two end rotations take no time, the same deadline and the same perfect contrast as the [square cycle](borrow.md) cost **1.00770** instead of **1.17810**. The unlimited-duration lower limit is 1.

The picture is of two possible responses to the same test. Their overlap starts at the right edge of a disk, meaning exact agreement. Perfect discrimination requires reaching the center. A straight line would be cheapest. Near the rim the equations force a turn, so the fastest route is a semicircle. With more time the path straightens. An input rotation gets the trip going. A final rotation puts the mark back.

![Direct evolution follows the curved path to the center. The cost of perfect contrast falls toward one as time increases](arc.png)

**Caveat.** The lower bound applies to arbitrary common controls, including controls with a finite strength limit. The exact construction uses ideal instantaneous rotations at the two ends, a resource the bound does not charge. A finite-strength version gives a nearby imperfect result. No claim about the exact best pulse under a laboratory amplitude limit is needed for the bound.

## A time and disturbance theorem

Use [63C](exposure.md), with the only difference between alternatives the marked bit frequency separation $\Delta>0$. The bit starts up. Include all other systems in a common initial purification. After subtracting scalar marked energies, use dimensionless time $s=\Delta t$. The two generators differ by $-P$ in the order higher minus lower, where $P$ projects onto bit down. A time-dependent common Hermitian term is unrestricted, with well-defined unitary propagation. Permit arbitrary common instantaneous unitaries between intervals in the ideal model. They preserve inner products.

Write $S=\Delta T$, $w=(\|P\psi_1\|^2+\|P\psi_2\|^2)/2$, $C=\int_0^S w\,ds$. The observable $D$ is the absolute probability difference on one agreed final event. Set $U=\arcsin D$.

* $D=0$ needs no exposure. Otherwise $S\ge 2U$.
* For $2U\le S<\infty$ there is exactly one $0\le k<1$ satisfying the first equation below. The second gives the sharp bound with free instantaneous end rotations.
$$
S=2\int_0^U\frac{du}{\sqrt{1-k^2\cos^2u}},\qquad
\boxed{C\ge C_*(U,S)=\int_0^U\frac{1-k\cos^2u}{\sqrt{1-k^2\cos^2u}}\,du .}
$$
For $k=0$ one pays $U$ at the speed limit. As $k$ increases to 1, time increases strictly to infinity and the cost decreases to $1-\cos U$, as in 63C. Monotonicity follows directly by differentiation of the integrands. The cost integrand lies between zero and one. This comparison uses the mean over two possible calibrations. It is dimensionless.

## Where the turn comes from

Let $c=\langle\psi_1,\psi_2\rangle$, $a=\langle P\psi_1,P\psi_2\rangle$. The common dynamics cancel from $c'=ia$. Splitting the inner product into its two sectors and using Cauchy–Schwarz gives
$$
|c'|=|a|\le w,\qquad |c+i c'|=|c-a|\le 1-w.
$$
This is the two-branch [Gram matrix constraint](arc-protocol.md). Its first part makes Euclidean arc length a lower bound on cost. The second limits how fast one can traverse a chosen curve. For $c=r e^{i\theta}$, $v=|c'|$, squaring $|c+i c'|\le 1-v$ gives
$$
2(v-r^2\theta')\le1-r^2.
$$
At the outer circle radial motion cannot start at a nonzero first-order speed. In the interior, writing $ds$ for elapsed time and $d\ell$ for Euclidean length gives the direction-dependent minimum time element $2(d\ell-r^2d\theta)/(1-r^2)$.

A useful first attempt only follows $z=1-\operatorname{Re}c$. With $m=P(\psi_2+\psi_1)/2$ and $y=P(\psi_2-\psi_1)/2$, $z'=2\operatorname{Im}\langle m,y\rangle$, $\|y\|^2\le z/2$. For $h\ge1$, $h z'\le w+(h^2-1)z/2$. Put $h=\coth(s/2)$ and integrate $(hz)'\le w$. The initial term vanishes since $\|\psi_2-\psi_1\|\le s$. Thus $C\ge\coth(S/2)(1-\cos U)$. At $S=2\pi,D=1$ this gives only 1.00374. The imaginary component carries additional information.

### Sharp inequality

For every $\lambda>0$, put $A=1+2\lambda/(1-r^2)$ and $B=2\lambda r/(1-r^2)$. Then
$$
w+\lambda\ge A\sqrt{(r')^2+(r\theta')^2}-B r\theta'
\ge \sqrt{A^2-B^2}\,|r'|.
$$
The last step is the planar Cauchy inequality with vector $(\sqrt{A^2-B^2},B)$. Since the trace distance of the two pure joint states bounds the signal, the radius must get at least as small as $\cos U$. The coefficient satisfies $A^2-B^2=((1+2\lambda)^2-r^2)/(1-r^2)$. Integrate to first arrival at that radius. Backtracking adds nonnegative length. Restrict first to radii below $1-\epsilon$ and above zero and pass to the limit to handle the endpoints. Substituting $r=\cos u$ gives
$$
C+\lambda S\ge\int_0^U\sqrt{(1+2\lambda)^2-\cos^2u}\,du .
$$
Division by $\lambda$ and passage to infinity give the time limit. At $S=2U$ the remaining constant is $U$. Otherwise choose $1+2\lambda=1/k$ with $k$ given above and subtract $\lambda S$. This proves the claimed expression for any number of inaccessible modes. No assumption that the shortest disk curve lifts to an allowed device entered the lower bound.

## Constructing an attaining pulse

Use the probe of 63B. Work on $|1,r\rangle,|0,e\rangle$, keeping a spare marked direction $|1,b\rangle$ available. The excited probe energy is centered between the gaps. Initially rotate into real amplitudes $\sqrt{(1+k)/2},\sqrt{(1-k)/2}$ on the first two directions. This puts probability $(1-k)/2$ into the unmarked sector immediately. Apply the two-state Hamiltonian
$$
H_{\rm high}=g(s)Y-P/2,\qquad H_{\rm low}=g(s)Y+P/2,\qquad
g(s)=\tfrac{k}{2}\sin u(s),\qquad
u'=\tfrac12\sqrt{1-k^2\cos^2u},\quad u(0)=0.
$$
Here $Y$ is the usual imaginary Pauli matrix with upper-right entry $-i$. The schedule is known ahead of time. It can be computed without any observation of the bit. Coupling and detunings in physical angular-frequency units are multiplied by $\Delta$.

The solutions remain complex conjugates. For the higher frequency the Bloch coordinates are
$$
x=\cos u\sqrt{1-k^2\cos^2u},\quad y=\sin u,\quad z=k\cos^2u .
$$
They have the correct initial state, unit length and derivatives $x'=2gz-y/2$, $y'=x/2$, $z'=-2gx$. The low solution has the opposite $y$. Consequently $w=(1-k\cos^2u)/2$ and the integrated cost is exactly $C_*$. In the chosen scalar frames the overlap is $\cos u\,e^{i(1-k)s/2}$, obtained from $c'=ia$ or substitution of the two amplitudes. At $k=0$ it traces the upper semicircle of diameter one.

Finally swap the unmarked amplitude to $|1,b\rangle$ with positive sign. The bit is up for both inputs. Read $Y$ on the two ground directions of the probe. The positive rates are $(1\pm\sin U)/2$, hence the full signal is accessible. This acts on a known set bit. A separate calibration is required for how the operation acts on an unmarked input. There is no proof here of a gate commuting with both bare Hamiltonians on arbitrary inputs. The actual initial and final bare energy distributions match in each model, but timed control and large temporary exchanges are allowed. In particular this construction ends the continuous portion with up to half the mark population missing.

The ideal attainable points are limits of finite-strength protocols in **time, cost and signal together**. For example, implement each end rotation of area $a$ by its constant generator times $a/\epsilon$ during $\epsilon$. The residual detuning gives an operator error at most $\epsilon/2$ per pulse by Duhamel's inequality. The added duration and cost vanish with $\epsilon$, as does the propagated state error at fixed $S$. This argument does not guarantee exact contrast or restoration for a finite pulse.

## Direct checks and possible measurement

Run **python3 -B arc.py** here. The script computes the time integral with elliptic functions and checks it by quadrature. The field uses $\sin u=\operatorname{cn}(K-s/2\mid k^2)$ with $K$ the complete first elliptic integral at parameter $k^2$. It feeds this schedule into DOP853 on three complex amplitudes and integrates occupation independently. It does not impose the solved spin trajectory. All [18 settings](arc-data.csv) agree to $10^{-8}$. [Midpoint matrix exponentials](arc-steps.csv) at 131,072 steps agree at the primary point to $3\times10^{-11}$. [64 six-state examples](arc-tests.csv) at seed 630401 respect the bound at their full pure-state trace distance.

At $S=2\pi,D=1$ the initial rotation moves 0.7784% of the probability and $k=0.9844325$. [Reversing the schedule](arc-controls.csv) changes the signed contrast from 1 to $-0.12743$ at cost 3.34289. Finite end rotations of duration 0.1 each give total time 6.48319, contrast 0.999661, final absence 0.000127 and cost 1.02772. Those numbers belong to a different deadline.

Measure absence at uniformly random stops on copies of each alternative, plus the final sign and final absence on separate copies. Calibrate the gap difference, clocks, rotations, probe detuning, initialization, loss and readout independently. With 100,000 trials per rate and systematic bias at most 0.001, reject a specified realization if any of six event rates differs by more than $0.001+\sqrt{\log(12000)/200000}$, about 0.00786. This bounds the family sampling risk by 0.001. Use finite-pulse predictions for physical pulses. Count every launch. To challenge the lower bound use the smallest allowed contrast and the largest allowed cost and duration including calibration uncertainty. At the ideal deadline the rate allowance corresponds to about 0.0494 in cost. This is smaller than half the 0.1704 advantage over the known square value and larger than the 0.00770 excess over the unlimited-time value. Error in contrast makes resolving the latter harder still.

The disk is geometry of a comparison between two possible quantum evolutions. Its phase is fixed by the common-control convention. The observable is a difference in event rates. Treating this curve as a path of light in spacetime or interpreting its dimensionless cost as an action quantum would add a new premise.
