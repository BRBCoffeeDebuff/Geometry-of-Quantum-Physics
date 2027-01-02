# 84Z · A sharp quarter-turn clock

[Index](README.md) · [Prior work and test design](fastface-protocol.md) · [Program](fastface.py) · [Data](fastface-data.csv) · [Costs](fastface-cost.csv) · [Direct solves](fastface-checks.csv) · [Bins](fastface-trials.csv) · [Replay](README.md#replay)

How early can a wave go dark? The relevant distance is an angle. To erase a component holding half the total intensity takes at least an eighth of a turn, at the maximum allowed angular speed. To erase a component holding nearly everything takes almost a quarter turn.

Now demand **one clock that works for every preparation**, in the sense that the label and time together could come from a fixed measurement of one unknown excitation. We know the fastest possible distribution in this model. The clock already appeared in the [rotation experiment](turnclock.md). Here it follows from the speed bound and the distribution of initial shares.

![The dashed exponential clocks resolve too many launches at very short times. A bounded-speed path to each chosen exit fits the quarter-turn schedule.](fastface.png)

For three channels, at time .20 in units set by the maximum angular speed, at most **7.74%** can finish. The [exponential law](outward.md) would require 32.97%. At an eighth turn, up to 75% can finish. By a quarter turn all can finish almost surely. The clock concerns motion of a prepared residual wave. No conclusion about a shorter route for light in spacetime is involved.

## Exact bound without a prescribed trajectory

Use $s=Vt$ with calibrated upper bound $V>0$ on ray speed, so the dimensionless speed is at most one. Initial intensities $X_i$ come from a uniform normalized complex vector $z$ on $m\ge2$ modes, independently of the gains. Fix $n=m-1$. An eventual label $i$ has probability $p_i$ on every pure input, where $p_i$ is its normalized squared component. Assume a valid joint sharp label and time record, and that the component **of the residual wave** indexed by that label has actually reached zero by declaration. The controls can depend on the draw, including all its phases. No specific winner rule, independence of the path from the gain, fixed occupation or shared clock across labels is needed.

By the [rank-one refinement condition](latebit.md), the joint probability that label $i$ is reported by $s$ is $p_i F_i(s)$ for a distribution function $F_i$ independent of the input. Let $w$ be any unit wave with $w_i=0$. Cauchy–Schwarz gives $|\langle w,z\rangle|\le\sqrt{1-X_i}$. Its ray distance is at least $\arcsin\sqrt{X_i}$, with equality on the normalized projection. Thus for $0\le s\le\pi/2$,

$$
 p_i F_i(s)\le\Pr(X_i\le\sin^2 s)=1-\cos^{2n}s .
$$

Taking $p_i$ arbitrarily close to one yields the sharp bound

$$
 \boxed{F_i(s)\le 1-\cos^{2(m-1)}s}
$$

for **every** label, hence for their mixture. Near zero it grows as $(m-1)s^2$. No positive-rate exponential starting immediately can qualify. The mean decision time in these units is at least $\int_0^{\pi/2}\cos^{2n}s\,ds=\frac{\pi}{2}{2n\choose n}/4^n$ by integration by parts. The three-port value is $3\pi/16$. At one fixed gain with no cross-input consistency assumption, retain the factor $p_i$ on the left. A launch allowed to declare without emptying the specified mode is outside the result.

## Sharpness with a planned shortest path

Use the existing score minimum $R$, winning port $i$, and [face coordinate](outward.md)

$$
 Y=(X-Rp)/(1-R),\qquad T=\arcsin\sqrt R .
$$

Exclude the measure-zero equalities. Given $i$, $Y$ is uniform on that face, independent of $R$ and the gains. The conditional law of $T$ attains the bound since $\Pr(R>u)=(1-u)^n$. Thus even the entire face reading and time together are allowed statistics.

Choose the terminal amplitude $w_j=\sqrt{Y_j}\exp(i\arg z_j)$ and let $\theta$ be its ray distance from $z$. The decomposition $X=(1-R)Y+Rp$ gives

$$
 \cos\theta=\sum_j\sqrt{X_jY_j}\ge\sqrt{1-R},
 \qquad \theta\le T .
$$

At fixed $p$ the stronger bound $\theta\le\arcsin\sqrt{(1-\min p_i)R}$ follows from $p_j\ge(\min p_i)Y_j$. It is sharp as a supremum over face points at a given $R$, by approaching a vertex of minimum weight along a different label's face. A faster schedule based on that minimum would generally disclose the input.

Take the shortest great circle at constant speed $\theta/T$,

$$
 z(s)=\frac{\sin[(1-s/T)\theta]}{\sin\theta}z
      +\frac{\sin[(s/T)\theta]}{\sin\theta}w,\qquad 0\le s\le T .
$$

Both coefficients are positive before contact in the interior of the interval. Matched phases prevent any premature zero. Degenerate zero-length limits use the constant path. This arc minimizes the integrated squared speed for these endpoints and this time by Cauchy–Schwarz and the distance inequality. With $d=(w-z\cos\theta)/\sin\theta$, the constant Hermitian generator is $H=i(\theta/T)(d z^\dagger-z d^\dagger)$. The solution of $i z'=Hz$ is the arc. All displayed distances are in normalized state space.

**What this costs.** The planner evaluates $R$ and $Y$ before it builds the generator. It already knows the winner. It also knows the initial phases. This proves attainable geometry in the allowed control class, without giving an autonomous detector. The gate stopping at $T$ and writing an enduring record require their own mechanisms. A fixed smooth invertible flow on a full complex input ensemble would still fail by [84Y](emptyface.md).

## Why the earlier cost divergence disappears

The occupation law changes. The last intensity on the arc approaches zero quadratically in the remaining time. Less decisively, even the original exponential deadline $T_0=-\log(1-R)$ allows finite **integrated** cost with this change of path. Indeed $\theta^2/T_0\le(\pi/2)^2 R/T_0\le\pi^2/4$, using convexity of arcsine. But the speed $\theta/T_0$ has no finite uniform bound, since $X_i=p_iR$ for the chosen contact, so $\theta\ge\arcsin\sqrt{p_iR}$ while $T_0\sim R$ near zero. The old occupation constraint and an instantaneous speed cap are different restrictions. Neither can be silently dropped.

## Checks and how to try to break it

[Samples](fastface-data.csv) use 131,072 independent complex draws per design with seed 8426. The 60/30/10 clock had mean .58995 ± .00077 (one sampling standard error), versus .58905 predicted. [Individual costs](fastface-cost.csv) show 55.30% of its shortest arcs would require speed above one at the exponential deadline. [Direct Hamiltonian integration](fastface-checks.csv) used two tolerances and 72 trajectories including extremes, with refined state errors below $1.85\times10^{-12}$. The [contact bins](fastface-trials.csv) include near-single-port .999/.001, time and one remaining coordinate where applicable. [Replay](README.md#replay). The anchored endpoint is built in, so these are implementation checks.

A programmable instrument should independently bound $V$ from its generator and record both initial calibration and all terminal powers. For a **declared** label allowed a residual fraction at most $\epsilon$, the triangle inequality relaxes the numerator bound to
$$
 1-\cos^{2n}\left(\min\{\pi/2,s+\arcsin\sqrt\epsilon\}\right).
$$
For a single test of the joint first-label early fraction with $p_1=.999$ in two ports, $s=.2$ and $\epsilon=10^{-4}$, this is below .044. A common exponential would require over .181. With 2,000 independent trials, the one-sided .001 Hoeffding margin is .04156. Reject the speed-and-extinction claim if the lower confidence bound exceeds the conservative angular bound including clock, calibration and readout errors. Count missing or uncertain trials as non-early for a lower bound. This tests an implementation. Ordinary quantum mechanics can attach an independent delay to a sharp label without emptying any such residual mode.

**Decision.** The quarter-turn law has a conditional optimality explanation. The shortest-path planner is circular as a mechanism of selection. Next ask if one common algebraic preparation and rotation can achieve the same clock without comparing the scores first, and what else its final wave would disclose.
