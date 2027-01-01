# 80D · A minimum distance for forgetting

[Index](README.md) · [Prior work and test design](angularbudget-protocol.md) · [Program](angularbudget.py) · [Data](angularbudget-data.csv) · [Assignment](angularbudget-grid.csv) · [Samples](angularbudget-trials.csv) · [Risk](angularbudget-risk.csv) · [Replay](README.md#replay)

**A memory can give away its last answer by moving too slowly.** Picture a sphere with the northern half painted. After the first reading, the paint moves. To give two independent balanced answers, one quarter of the entire sphere must be painted and still in the north. So a quarter of the sphere has to cross the equator. The nearest quarter reaches up to latitude 30°. Even if every point starts in the right direction, some paint has to move at least that far in the sense of a worst-case bound.

The picture describes two possible states of a detector memory at two readings. The angle is on its unit sphere of wave states. A speed calibration can turn it into a duration. It gives no length for a path through a laboratory.

![Minimum possible AA frequency at bounded angular travel for equal and unequal detector settings. Discrete assignments check the curves.](angularbudget.png)

## A comparison one could make

Use the [two-mode memory](fixedmenu.md) reinitialized uniformly before each pair, with the same axis at both readings. Each gate labels A by a threshold on one population. For the standard comparison send two independent one-excitation inputs, each through a lossless balanced mixer with vacuum in the other input and two live exclusive counters. The product state predicts AA in .25 of pairs. Fresh independent classical random ranks do too. Classical intensities alone give no such labels.

Suppose the physical memory can travel at most .25 radians from the first reading to the second, including the readout response. The minimum AA frequency is then **.376298**. Even without watching the private wave, one can count how often the first and second answers are both A. A uniformly random new state would evade the prediction by violating the travel restriction.

## Exact result for the two endpoints

Let $x,y$ be the initial and final normalized cap coordinates $(1-s_z)/2$. Both are uniform on $[0,1]$. The first A is $x\le q$, the second $y\le p$, and $r=\Pr(AA)$. Define

$$
 a(u)=\arccos(1-2u),\qquad
 P(v)=\sin^2\left(\tfrac12\operatorname{clip}(v,0,\pi)\right),\qquad
 m=\min(q,p),\quad M=\max(q,p).
$$

Here $a$ is colatitude and $P$ is normalized cap area. If almost every state moves by spherical distance at most $L\ge0$, then

$$
 \boxed{r\ \ge\ \min\big\{m,\ \max\{P(a(M)-L),\ q+p-P(a(m)+L)\}\big\}.}
$$

This is sharp over arbitrary couplings of uniform endpoint areas. It gives a necessary condition for the more restricted [smooth resets](latitude.md). It permits singular or discontinuous rearrangements and optimizes separately for each specified pair of settings.

**Necessity.** Suppose $q\le p$. All points starting with $x\le\min(q,P(a(p)-L))$ remain in the second cap. Also all first A points end within the enlarged cap of area $P(a(q)+L)$. The union of the first and second A events has probability $q+p-r$, at most the larger of that enlarged area and $p$. These two inclusions give the bound. Reversing the two endpoints proves the other ordering. At zero travel the overlap is $m$. At $L=\pi$ it is bounded below just by $\max(0,q+p-1)$. Complementing both labels changes $r$ to $1-p-q+r$ as required.

Equivalently, for $\max(0,q+p-1)\le r<m$, the smallest possible essential supremum of angular displacement is

$$
 L_*(q,p,r)=\max\{a(M)-a(r),\ a(q+p-r)-a(m)\}.
$$

At $r=m$ the identity works at zero cost. For unequal thresholds even an arbitrarily small reduction from maximal overlap must bridge the angular gap. Substituting $r=qp$ gives the independence test, with $L_*=\pi/6$ at $q=p=.5$.

**Sharpness.** Use the familiar exchange of adjacent intervals underlying the [one-point copula bound](angularbudget-protocol.md). Keep longitude fixed, let $b=q+p-r$ and send

$$
 y=\begin{cases}
 x+p-r & r\le x<q,\\
 x-(q-r) & q\le x<b,\\
 x & \text{elsewhere}.
 \end{cases}
$$

The pieces exchange the two intervals preserving their lengths and produce the stipulated overlap. On either piece the angular travel is an increment $a(u+c)-a(u)$ over a fixed positive length $c$. Its maximum occurs at an end, because $a'(u)=1/\sqrt{u(1-u)}$ decreases toward the midpoint then increases symmetrically. Taking the four endpoint increments gives the displayed maximum, with limiting values allowed at the poles. A meridian realizes exactly that distance. This calculation specializes prior probability bounds to the angular metric. Moving the two intervals through each other this way need not preserve uniform density during motion.

## From angles to time

For a unit spinor obeying $i\dot\psi=h\psi$ in angular frequency units, write its Hermitian two-mode generator as $h=h_0I+\mathbf b\cdot\boldsymbol\sigma/2$. The scalar term drops out and the unit sphere velocity is $\dot s=\mathbf b\times s$. Thus $|\dot s|\le|\mathbf b|$, the spectral diameter in radians per unit time. The projective distance in the convention $\arccos|\langle\psi,\phi\rangle|$ is half the sphere angle. A nonlinear memory also qualifies if its actual speed is independently bounded at every state. With $|\dot s|\le\Omega(t)$, $L=\int\Omega(t)\,dt$ bounds displacement. A constant bound gives $\tau\ge L_*/\Omega$ for an independent pair, with no conversion from detector delay to hidden adjustment assumed. At zero speed only the unchanged cap relation survives.

A single state-independent linear Hamiltonian can do much less than the interval exchange. It produces a rigid rotation. For two hemispheres whose axes differ by $\alpha$, two opposite spherical lunes give disagreement $\alpha/\pi$, hence AA rate $(1-\alpha/\pi)/2$. Independence takes a right angle. The 30° calculation is an endpoint lower bound, not a proposal for a 30° linear gate.

## Rejection rule and checks

Use an engineered analogue with a measured speed limit. Independently bound the drive throughout both gates and the intervening time, check for kicks and external inputs, and calibrate axis offsets, initial area, marginal preservation and threshold errors. A changed axis adds its tilt to the travel allowance. A few observed trajectories cannot certify a worst-case bound for an unknown nonlinear device. For optical hardware log both channels, neither and both, with fixed gates and recovery intervals. Use the [independent loss, dark event and photon-number checks](twowindows.md) to account for bias. Classify AA only when A alone is recorded at both readings. Count all launched pairs in the denominator.

For the registered balanced design assume $L\le .25$ and total absolute AA bias at most .01. With 1,500 independently initialized identically distributed pairs, reject this calibrated memory at 469 or fewer AA pairs. The exact binomial upper bound on false rejection is $7.41\cdot10^{-6}$ at the least favorable rate .366298. At the adverse independent rate .26 the missed rejection probability is below $2.21\cdot10^{-6}$. These are conditional on calibration, for one fixed comparison. Lack of a speed certificate leaves the experiment inconclusive. Failure would reject that memory model alone.

Run `python3 -B LocalExchange/angularbudget.py` in the [replay environment](README.md#replay), seed 80004. Minimum-cost matching counts AA while forbidding long jumps, with no interval rule in its objective. Largest discrepancies at 100, 200 and 400 polar bins were .00766, .00371 and .00222 or less. A separate grid of 40 heights and six longitudes used full great-circle distances and differed by at most .02371. At the balanced .25-radian setting, 200,000 direct draws gave .377235 for the interval exchange, .46106 for rotation and .251345 for unrestricted refresh. Shared points across settings are dependent. These simulations supply no physical evidence of a speed bound.

**Decision.** The private memory, threshold and speed limit remain assumptions. The angular picture supplies a conditional test even for a single pair of settings. The next question is whether requiring uniform area throughout the reset raises the required time.
