# 62W · A disk bounds hidden disturbances of a detector

[Index](README.md) · [Prior work and test design](disk-protocol.md) · [Program](disk.py) · [Data](disk-data.csv) · [Speed checks](disk-tests.csv) · [Refinement](disk-steps.csv) · [Controls](disk-controls.csv) · [Replay](README.md#replay)

Watch only two components of the detector bit. On a flat drawing they are a point inside a unit circle. Start the point on the rim. The gap we want to measure turns the point around the circle. A transverse disturbance must first bring it inside to move its projection appreciably. Over a brief interval the wanted turn grows in proportion to time, while the largest displacement due to the disturbance grows as time squared.

This remains true if the disturbance couples the bit to an unknown quantum system. A geometric speed bound replaces fitting the direction of the interaction in [62V](axis.md). The [disk geometry itself is established control theory](disk-protocol.md). The test here uses only the observed projection.

![Eight quantum environments give trajectories that start slowly from the edge. For a short wait the gap signal exceeds a guaranteed error ceiling](disk.png)

## Projection speed with hidden modes

Write the spin first. In angular-frequency units assume
$$
H(t)/\hbar= \omega B\otimes I+I\otimes F(t)+
V(t),\qquad V=X\otimes C_x(t)+Y\otimes C_y(t),\qquad \|V(t)\|\le g .
$$
Use the Pauli conventions of [62U](slope.md). The coefficients are Hermitian and may fail to commute. Take bounded measurable generators with a unitary propagator, a constant gap frequency and arbitrary ancillary dimension. There is no unknown longitudinal coupling. Work in the rotating frame of $\omega B$, which preserves the transverse form and the norm.

Let $r=(\langle X\rangle,\langle Y\rangle)$ in this frame. For any unit planar vector $v$, the derivative of $v\cdot r$ is the expectation of $2Z\otimes C_\perp$ for a signed transverse combination with $\|C_\perp\|\le g$. This follows from the Pauli commutators and $\|[V,v_x X+v_yY]\|\le2g$. For $r\ne0$ take $S=(r_xX+r_yY)/|r|$. The contraction $Z\otimes C_\perp/g$ anticommutes with $S\otimes I$. The squared expectations of two anticommuting Hermitian contractions sum to at most one, since every unit real linear combination has square at most identity. Therefore, also at the origin by the trivial norm bound,
$$
\boxed{\|\dot r\|\le 2g\sqrt{1-|r|^2}.}
$$
This proof uses neither purity nor a Markov approximation. At $g=0$ the point in this frame is constant.

### Why an extra environment cannot increase this speed

For any absolutely continuous path obeying the bound put $z=\sqrt{1-|r|^2}$. Lift it to the pure Bloch vector $(x,y,z)$. Where $z>0$, use a scalar-spin Hamiltonian with coefficients
$$
u_x=-\dot y/(2z),\qquad u_y=\dot x/(2z).
$$
Then $|u|\le g$ and $\dot{\boldsymbol r}=2(u_x,u_y,0)\times\boldsymbol r$ for the lifted vector, including its third component. The lift is absolutely continuous. Indeed on the open intervals where $z>0$ its derivative has magnitude at most $2g$ and it goes continuously to zero at the other endpoints. This gives a global Lipschitz bound by joining through the zero set. On that set the derivatives vanish almost everywhere, and we can set the controls to zero there. Rotating the controls back preserves their norm. Thus every such projected path can already occur with a single spin. This concerns its two mean components, with no implication that the environment or the other observables have been reconstructed.

In units of speed $2g$, the time cost is the [known Grushin metric](disk-protocol.md)
$$
d\ell^2=\frac{dx^2+dy^2}{1-x^2-y^2}.
$$
Zero motion on the rim costs zero. This is a geometry of allowed changes of detector state. It gives no additional spatial direction for light.

## One short wait

Start along positive $X$. Put $\theta=\arccos |r|$. Then $|\dot\theta|\le2g$ in the interior, with the boundary estimate obtained by continuity or regularizing the inverse cosine. Up to $2gT=\pi/2$, the speed is bounded by $2g\sin(2gt)$. Integrating gives
$$
|r(T)-r(0)|\le1-\cos(2gT).
$$
The constant transverse field $gY$ attains the displacement by rotating toward the pole. A diagonal frequency offset is a [counterexample](disk-controls.csv) to dropping the transverse assumption. It turns the point along the rim at first order.

For $\omega=0.25$ or $1.25$, $g=1$ and $T=1/8$, measure the signed $Y$ component in the frame of the midpoint frequency 0.75. This is a single fixed laboratory analyzer at the reading time. In the absence of disturbance the means are $+\sin(T/2)$ and $-\sin(T/2)$. A bounded transverse coupling can shift either by at most $1-\cos(2T)$. This leaves a guaranteed magnitude 0.03137 before bias. Use positive for the lower gap, negative for the higher and decline to decide at a tie. For total signed bias 0.003, Hoeffding's one-sided bound gives error below 0.001 for each hypothesis using **17,164** independent launches. The two candidate frequencies and the ceiling on $g$ must be supplied beforehand. Absolute gap estimation over a continuum is a different task.

If the initial transverse mean is $(\cos\theta_0,0)$, the corresponding displacement bound is $\cos\theta_0-\cos(\theta_0+2gT)$ as long as $\theta_0+2gT\le\pi/2$. The undisturbed signal is multiplied by $\cos\theta_0$. An initial direction error needs a separate allowance. Purity loss can consume the margin. Check preparation, longitudinal fields, time, analysis axis, contact norm and loss independently. The comparison uses a fresh preparation, not a count of events on the original unprobed wave.

## Numerical checks

Run **python3 -B disk.py** here. The [36 tests](disk-tests.csv) use seed 621236, hidden dimensions 2 through 5, oscillating noncommuting interactions and larger hidden-only terms. The derivative is evaluated from the full Schrödinger equation. [Refinement](disk-steps.csv) compares time-ordered midpoint exponentials with DOP853 and independently follows a spin driven by the lifted controls. The latter comparison starts at time 0.01 inside the disk to avoid a numerical division by zero. The refined spin errors stayed below $10^{-11}$. An initial real array in the differential solver discarded imaginary derivatives and failed the speed check. The complex initialization corrects that numerical fault. The first 640-step check missed the $10^{-8}$ target at $1.19\times10^{-8}$, so the table retains it alongside refinements to 5,120 steps. The accuracy guarantee follows from the inequality, independent of these examples.
