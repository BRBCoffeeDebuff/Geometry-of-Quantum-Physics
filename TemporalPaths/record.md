# 22 · A pointer can settle without explaining why it chose a side

[Study record](README.md) · [Prior work and frozen tests](record-protocol.md) · [Simulation and quadratures](record.py)

Balance a pencil near its tip. A small tilt determines which way it falls. A tinier tilt takes longer to become visible. A perfectly balanced pencil in a noiseless model stays there forever. Adding vibrations helps it fall but can change which way it goes.

A detector built this way can amplify a supplied near tie into a clear signal. The idealized amplifier here **finishes in finite mean time** despite an infinite wait at the exact tie. At one modeled noise strength a nominal 90% chance becomes **81.35%**. The same device can keep a record for a long time *after* making that error.

The price is explicit. The amplifier starts on the side picked by the hidden comparison. It has access to a quantity the original detector has never measured. It draws its energy from a prepared unstable state. It does not move a photon of fixed energy to the winning port.

## How many trials must still be undecided?

Consider a normalized complex pair of residual amplitudes, uniform on its sphere, with the overall phase irrelevant. The ray space is a round sphere with distance $d(z,w)=\arccos|\langle z,w\rangle|$, half the ordinary Bloch angle. Its diameter is $\pi/2$. A cap of radius $a$ has probability $(1-\cos 2a)/2=\sin^2 a$. This is geometry of a *residual* in the model. It is not a physical sphere around a source.

At a fixed time let a real pointer $f$ depend only on this ray and be $L$-Lipschitz in that distance. Commit to plus if $f\ge h$, minus if $f\le-h$ with $h>0$. Every other trial is unresolved. Write $P_+,P_-$ for unconditional masses. If both are positive, then

$$
\boxed{\arcsin\sqrt{P_+}+\arcsin\sqrt{P_-}+\frac{2h}{L}\le\frac{\pi}{2}.}
$$

**Proof.** The two closed sets must be at distance at least $2h/L$. The open neighborhood of the plus set out to that radius therefore avoids the minus set. By the [spherical isoperimetric inequality](record-protocol.md), its area is at least that of the same expansion of a cap of radius $\arcsin\sqrt{P_+}$. Its complement is at most an opposite cap of radius $\pi/2-\arcsin\sqrt{P_+}-2h/L$. If this radius were nonpositive the minus set could have no positive area. This proves the bound. A pointer $h-L\,d(z,A)$ using a closed cap $A$ for plus attains equality whenever both caps fit. The distance to a set is 1-Lipschitz.

For equal masses the unresolved probability is at least $\sin(2h/L)$ in the feasible range. For example $L=10h$ forces at least 19.86% unresolved if both signs are equally frequent. The inequality concerns two *analog margins*. An instantaneous software decision at zero sets $h=0$ and makes the cost invisible. A readout using extra noise outside this ray domain can violate the bound on averaged probabilities. For example an independent fair bit driving a constant pointer to either extreme gives no unresolved trials even though each fixed-bit map is constant. Use the bound only when its input and regularity assumptions are independently justified.

For a deterministic flow whose initial map has Lipschitz constant $B$ and whose expansion rate is bounded above by $\lambda$, Grönwall gives $L(t)\le Be^{\lambda t}$. Thus fixed finite gain and time limit the achievable separation. This argument does not forbid very high reliability or permanently undecided sets of measure zero at infinite time.

## An amplifier that changes the waiting-time conclusion

Let $X=|z_1|^2$ be uniform on $[0,1]$. In the binary race port 1 wins when $X<p$. Use the analog difference directly to bias a bistable pointer,

$$
y(0)=B(p-X),\qquad \frac{dy}{ds}=y-y^3,\qquad s=\lambda t,\quad B=.5,\quad h=.8 .
$$

Here $y,B,h$ are dimensionless and $\lambda>0$ is an independently calibrated inverse time. The initial map is $B$-Lipschitz because $X$ is a squared projection with angular slope at most one. The drift derivative is bounded above by 1. The readout is first arrival at either threshold. Beyond it the noiseless flow keeps the sign and moves toward $\pm1$. The comparator threshold, initialization and resources for this relaxation are new assumptions.

For $0<|y_0|<h$ separation of variables gives

$$
s_*=\log\frac{h}{|y_0|}+\tfrac12\log\frac{1-y_0^2}{1-h^2}.
$$

The sign cannot change. Thus the eventual plus frequency is $p$, exactly as for an ordinary random threshold. The tie $X=p$ never registers unless noise is added. Giving ties positive probability produces a permanent missed fraction and infinite unconditional mean. Setting $\lambda=0$ freezes every trial below the threshold.

Define $c(s)=h/[B\sqrt{h^2+(1-h^2)e^{2s}}]$. Inverting the time formula gives

$$
P_+(s)=(p-c(s))_+,\quad P_-(s)=(1-p-c(s))_+,\quad
\Pr(s_*>s)=\min(p,c(s))+\min(1-p,c(s)).
$$

The last expression is bounded by $2h e^{-s}/(B\sqrt{1-h^2})$. Every polynomial moment is finite. The waiting time diverges only logarithmically in the inverse distance to the tie. At $p=.7$ the mean is $2.575711/\lambda$. The [earlier sweep](../PhaseRouting/FollowUp/README.md) demands that a port actually receive over 75% of the action. Near a tie that takes at least a time proportional to the inverse gap, with divergent mean. The new pointer merely resolves the sign and uses nonlinear gain. It does not meet that earlier deposit requirement.

| Deadline in units of $1/\lambda$ | Plus | Minus | Still unresolved |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 1 |
| 2 | .344842 | 0 | .655158 |
| 3 | .567526 | .167526 | .264948 |
| 5 | .682033 | .282033 | .035934 |
| 8 | .699105 | .299105 | .001789 |

Dropping undecided trials at time 2 would report a 100% plus rate. [Deadline table](deadlines.csv) includes grid refinements and the available and required angles. [Direct stopping tests](first-hit.csv) integrate to the threshold with two ODE methods.

## Noise, stability and reset

Put the pointer in potential energy $E_0 V(y)$ with $V=(1-y^2)^2/4$. For constant overdamped mobility $\mu$, set $\lambda=\mu E_0$. A heat bath at temperature $\Theta$ gives the illustrative thermal model

$$
dy=-V'(y)\,ds+\sqrt{2D}\,dW_s,\qquad D=k_B\Theta/E_0 .
$$

$W_s$ is standard Brownian motion. The barrier height is $E_0/4$. This classical Langevin law assumes thermal equilibrium noise and a separation of bath and pointer timescales. It supplies no microscopic quantum reservoir.

Write $m(y)$ for the probability of first hitting $+h$ before $-h$. The generator is $\mathcal L=D\partial_y^2-V'\partial_y$. Solve $\mathcal L m=0$ with endpoint values 0 and 1 by an integrating factor. The result agrees with [Berglund, §3.1](https://arxiv.org/pdf/1106.5799#page=9) after exchanging the target ends,

$$
m(y)=\frac{\int_{-h}^y e^{V(z)/D}\,dz}{\int_{-h}^h e^{V(z)/D}\,dz},
\qquad P_+(p)=\frac1B\int_{B(p-1)}^{Bp}m(y)\,dy .
$$

**Why the noise always matters here.** Symmetry gives $P_+(.5)=.5$. The derivative is $m(Bp)-m(B(p-1))$, strictly between zero and one at positive $D$ because both starting endpoints lie strictly inside the decision interval. Thus every other probability is drawn toward half. Even the settings 0 and 1 are imperfect in this model. More generally for any fixed measurable response $0\le m\le1$ on this initialization range, exact $P_+(0)=0$ and $P_+(1)=1$ already require $m=0$ almost everywhere on $[-B,0]$ and $m=1$ on $[0,B]$. An exact sign test has returned as an assumption. Varying the response with $p$ or changing the seed law escapes this conclusion and requires independent justification.

**Waiting and forgetting are different processes.** Solve $\mathcal L u=-1$ with zero values at $\pm h$ for mean first registration, using symmetry $u'(0)=0$. The maximum is

$$
u(0)=\frac1D\int_0^h e^{V(z)/D}\int_0^z e^{-V(y)/D}\,dy\,dz .
$$

It is finite for every tested positive $D$. By Markov's inequality and the strong Markov property the probability of no registration by $2k u(0)$ is at most $2^{-k}$, starting anywhere inside. For retention, let the pointer continue after $+h$. First reaching zero means loss of the safety of the sign. The natural boundary at positive infinity gives [Berglund, Eq. 3.14](https://arxiv.org/pdf/1106.5799#page=9),

$$
v(h)=\frac1D\int_0^h e^{V(z)/D}\int_z^\infty e^{-V(y)/D}\,dy\,dz .
$$

This is a mean first sign-loss time. It is neither a bound on early failure probability nor the time until the other threshold is reached. A first-hit logger is an additional memory if the observer wants the initial sign after the pointer has wandered.

| $D$ | Plus when $p=.70$ | Plus when $p=.90$ | Max mean decision | Mean first loss from $h$ |
|---:|---:|---:|---:|---:|
| .010 | .693645 | .859450 | 3.1741 | $1.625\times10^{11}$ |
| .025 | .669788 | .813484 | 2.6557 | 51,048 |
| .050 | .638447 | .760828 | 2.2149 | 360.48 |

Times are in units of $1/\lambda$. The large number in the first row is a model extrapolation from an integral. Actual retention would be sensitive to nonthermal disturbances and barrier uncertainty. [All mesh sizes](thermal.csv).

**Energy.** With no noise the drop in potential energy to first registration, $E_0[V(y_0)-V(h)]$, dissipates into the frictional environment. It varies per trial. Reinitialization requires work to prepare a high-energy, precisely biased state. For a separate symmetric memory with equal internal well free energies, local equilibration, no usable side information and a cyclic isothermal reset to one definite well, the ideal free-energy cost is at least $k_B\Theta[-q\log q-(1-q)\log(1-q)]$ for prior logical probability $q$. This follows from losing the entropy of mixing at equal internal energy. It is $k_B\Theta\log 2$ for a fair bit. A third timeout record must be included in the entropy if stored. Finite-time control can cost more [Proesmans et al.](record-protocol.md). This bound covers neither preparation of the analog seed nor the full circuit. A memory reset is different from erasing the intermediary phase in the original sweep. No universal ratio of dissipated energy to optical frequency follows.

## What the apparatus would establish

**Numerical check.** Two ODE event methods agreed with exact times within $2.46\times10^{-10}$ in $s$ units. Fourth-order time stepping on independent midpoint grids through 65,536 points gave unresolved masses within one grid cell. An independent centered finite-difference solution of both backward equations, refined from 320 to 20,480 intervals, had final probability error below $7.2\times10^{-9}$ and maximum mean decision error below $7.1\times10^{-8}$. Retention was checked by separate composite quadrature with the upper boundary moved to 2. The omitted inner tail is at most $D e^{-V(2)/D}/V'(2)$ by convexity there. After outer integration its contribution is at most $h e^{(1/4-V(2))/D}/6$. No finite set of trajectories was treated as evidence for the very long lifetime.

**Test an engineered comparator.** Prepare the pointer at a calibrated displacement from a random analog voltage. Calibrate $B,h,\lambda$ with separate fixed offsets and estimate $D$ from short-time increments. Check initial loading noise, drift, amplifier asymmetry, reference jitter and missed threshold crossings, especially if the readout samples discretely. Fit no parameters to the held-out $.9$ setting. Record the first sign and time, timeout flag and later sign separately. A continuous comparator needs enough bandwidth to resolve first passage. Use independent restarts after verified reset. At nominal $D=.025$ a deadline $s=64$ covers ten blocks of length $2u(0)$, so unresolved probability is below .001. Verify $u(0)\le3.2$ over the calibration band.

For 5,000 independent trials and one prespecified held-out plus fraction, the two-sided 99% Hoeffding radius is .02302 or less. Allow .010 absolute systematic error including calibration and another .001 for censoring. Reject a predicted probability if the all-launch fraction differs by over .03402, using worst-case intervals for ambiguous readouts. The predictions .81348 and .90000 are separable at this precision. Other settings and retention tests are exploratory. No digital threshold record is evidence for a literal split of action. An ordinary noisy comparator with the same preparation follows the same calculation. A quantum model with a calibrated noisy instrument also needs its input-to-meter coupling before predicting errors. This example rejects only a specified comparator response, with no fundamental quantum discrimination.

## Why a single record is still missing from the quantum reconstruction

A linear calibrated measurement can correlate two orthogonal input states with two nearly orthogonal, long-lived pointer and environment records. Acting on $\alpha|0\rangle+\beta|1\rangle$ then gives $\alpha|0,A_0,E_0\rangle+\beta|1,A_1,E_1\rangle$. Tracing out the environment multiplies interference terms by $\langle E_1|E_0\rangle$. Orthogonal environment records erase local interference. The global vector still contains both terms. This observation about linear evolution does not decide an interpretation. The classical pointer picks one side because its initial point and forcing are a single realized sample.

**Decision.** Keep the geometric margin bound and the distinction between deciding and transferring. Retire this noisy difference amplifier as an exact derivation of the event probabilities. It adds an input transducer, a bias, a gain time, a resolution threshold, thermal parameters and reset resources. It neither simplifies the conventional probability calculation nor accounts for the state update, physical origin of the hidden sample or quantized exchange.
