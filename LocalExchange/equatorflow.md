# 80H · A speed measurement on one circle

[Index](README.md) · [Prior work and test design](equatorflow-protocol.md) · [Program](equatorflow.py) · [Data](equatorflow-data.csv) · [Profiles](equatorflow-control.csv) · [Trajectories](equatorflow-trials.csv) · [Risk](equatorflow-risk.csv) · [Replay](README.md#replay)

**Watch the equator.** To forget a balanced first answer the wave must move a quarter of its states from north to south. No matter what happens near the poles, all of those states have to cross one circle. Moving the same states back and forth uses up crossings without helping the final count.

This suggests a more sensitive measurement than the [stretch test](equatorgap.md). Calibrate the speed across the equator and how fast that speed changes as one moves around the circle. With a simple restriction on that variation, a 60° budget now guarantees **at least 32.15% AA**. Independent excitations give 25%. These are different apparatus assumptions. The stretch limit alone does not imply the new calibration.

![Three speed profiles with bounded angular slope and minimum expected AA rates as a function of the integrated speed ceiling.](equatorflow.png)

## One circle and one total

Use the same two independent balanced inputs and binary records as [80D](angularbudget.md). The competing mechanism is an incompressible memory on the uniformly populated unit sphere, with A read in the northern hemisphere each time. Use a fixed physical axis. Let $u(\phi,t)$ be signed southward angular speed across the equator at longitude $\phi$ **in radians**, with the time variable in seconds or specified calibrated units. Incompressibility implies $\int_0^{2\pi}u\,d\phi=0$ at each time. Define

$$
 J(t)=\frac1{4\pi}\int_0^{2\pi}u_+(\phi,t)\,d\phi
     =\frac1{8\pi}\int_0^{2\pi}|u(\phi,t)|\,d\phi.
$$

Initially half of the whole area is A. The outgoing rate of that paint is at most $J(t)$, since only some of the outgoing flow may be carrying it. Incoming paint adds to the remaining area. Equivalently, every AB path contributes at least one southward crossing. Either the continuity equation for the transported indicator or [the flux formula](equatorflow-protocol.md) gives

$$
 \boxed{\Pr(AA)\ \ge\ \tfrac12-\int J(t)\,dt.}
$$

This uses only the normal motion on the equator and preservation of area. Arbitrary fast motion elsewhere is allowed. If a threshold changes with time the normal velocity must be taken relative to that moving boundary. No such change is made here.

## A sharp instantaneous estimate

At a fixed time let $|u|\le\Omega$ and $|\partial_\phi u|\le D$. Take positive constants for now. The positive and negative parts have equal integrals. At least one sign occupies total length at most $\pi$. On each interval of that sign of length $b$ the magnitude is bounded by $\min(Dx,D(b-x),\Omega)$, since it vanishes at the ends. The integral of this upper envelope is

$$
 A(b)=
 \begin{cases}
 Db^2/4 & Db\le2\Omega,\\
 \Omega b-\Omega^2/D&Db\ge2\Omega.
 \end{cases}
$$

Its slope is nondecreasing and $A(0)=0$, hence $\sum A(b_i)\le A(\sum b_i)$, including a countable union by passage to the limit. It follows that

$$
 J\le \frac{A(\pi)}{4\pi}.
$$

Equality as a Lipschitz profile follows by using the clipped tent on one semicircle and its negative on the other. Periodic smoothing preserves the two ceilings and zero mean and approaches the integral. Any smooth zero-mean trace can be realized instantaneously by a Hamiltonian. Integrate $u/(4\pi)$ with respect to $\phi$ at the equator for the convention $\dot x=\partial_f H$, $x=(1-s_z)/2$, $f=\phi/(2\pi)$, and extend with a cutoff constant near the equator and zero near the poles. This proves sharpness for the **instantaneous estimate**, without requiring the transported first color to remain on the outgoing side for a whole gate.

With zero amplitude or zero slope the rate vanishes. With unbounded slope the estimate tends to $\Omega/4$. If $D\le\Omega$ numerically per radian, the rate is at most $\Omega(\pi-1)/(4\pi)$. The budget $L=\int\Omega\,dt$ required by this estimate for independence is at least $\pi/(\pi-1)=1.46694$ radians, about 84.05°. The independent [middle cap bound](middlecap.md) also applies if the whole sphere speed is limited, a stronger premise than the local peak alone.

## When a single sine suffices

For $u=A(t)\sin(\phi-\delta(t))$ the exact gross rate is $|A|/(2\pi)$. Independence needs at least a right angle of integrated absolute amplitude. The usual uniform rigid rotation about a transverse axis attains it. This lower limit still holds for any added Hamiltonian term that does not change the equatorial normal trace. For example the field

$$
 \dot s=(e_x+\kappa s_z e_z)\times s
$$

has the same equator flux at every $\kappa$ in its dimensionless time unit. It twists trajectories around the vertical axis away from the equator. It cannot send more total material through the equator per unit time. A pure third-harmonic distortion of the shape need not obey the unit slope condition. The example $u=1.5\sin\phi-.5\sin^3\phi$ has peak one and slope bound 1.5, giving $J=7/(12\pi)=.18568$ instead of the unit-slope ceiling .17042. This breaks any attempt to infer the latter from peak alone.

## Checks and a predeclared design

Run `python3 -B LocalExchange/equatorflow.py` in the [replay environment](README.md#replay), seed 80008.

1. An independent family of linear programs optimizes circular samples without imposing a tent. In sorted order two ranks apart cannot differ by more than one allowed node step. Otherwise there could be at most one intermediate node, yet each of the two disjoint routes around the circle would need one. Conversely placing the even ranks ascending and odd ranks descending around the circle realizes those constraints. Maximize each upper-tail sum and take the best to obtain the positive sum. The largest absolute rate difference at 96 nodes was .000089 or less. Discrete nodes are quadrature, with no statistical power.
2. Integrate the nonlinear wave by symmetric splitting into an exact twist and an exact rotation, with shared points for 24 and 48 steps. On 160,000 uniform initial points, AA changed by at most .000138 on refinement, with norm error below $8\cdot10^{-15}$. At a right angle of drive, AA was .25045 for the rigid turn and .34964 for $\kappa=9$, even though the latter had .25053 downward crossings per initial state. An intentionally reversed 60° drive returned the initial labels, giving .499225 AA with .16666 downward crossings per state. A large flux alone cannot predict the final rate.
3. For a device with $D\le\Omega$ and $L\le\pi/3$, the AA floor is .321534 to displayed precision. Independently certify the time integral and angular variation from physical control bounds or validated phase and time derivatives. A sparse scan alone cannot exclude hidden peaks. Record all pairs as in [80D](angularbudget.md), allowing a total absolute AA error of .01 including detector, control and preparation errors. At 5,000 independently initialized identically distributed pairs, reject this restricted memory at 1,424 or fewer AA pairs. The worst binomial false rejection probability is below .000021 and the missed rejection probability at the adverse independent rate .26 is below .000035. These are conditional risks in a proposed comparison, without hardware data. This is an alternative design, not a selection among observed tests.

**Decision.** This is a useful limit for a calibrated wave simulator. It is simpler to constrain one circle than a full deformation. For an unobserved detector memory, the calibration remains a substantial assumption. The next experiment design should estimate the flux itself without assuming a particular angular waveform.
