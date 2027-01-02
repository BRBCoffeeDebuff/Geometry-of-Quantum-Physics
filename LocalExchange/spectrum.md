# 62F · One source mode and an arbitrary receiver

[Index](README.md) · [Prior work and test design](spectrum-protocol.md) · [Program](spectrum.py) · [Data](spectrum-data.csv) · [Cases](spectrum-tests.csv) · [Random tests](spectrum-random.csv) · [Truncation](spectrum-steps.csv) · [Replay](README.md#replay)

Imagine opening a path from one prepared source mode to an enormous receiver. The receiver may have many interacting parts. To put a lower limit on the strength of its connection to the source, we can skip its wiring diagram. We need the fraction back at the source, the mean outgoing energy offset, and the mean **squared** offset. Record zero for both offsets when the pulse is back at the source.

The squared offset matters. Waves at frequencies equally far above and below the source can leave the signed mean at zero even when the whole pulse is gone. The plot uses an infinite chain with this symmetry. From the signed mean alone one could infer no minimum coupling. The spectrum eventually gives a lower bound close to the actual coupling.

![A continuous band on a half-infinite chain. The signed energy change vanishes throughout while its second moment approaches one.](spectrum.png)

There is a price for ignoring the wiring. The instrument must measure the energy of the **whole receiving system with its internal interactions included**. Substituting the energies of uncoupled parts can make the result wrong by an arbitrarily large factor.

## A sharp bound for one initial direction

Use a fixed self-adjoint Hamiltonian $H$ and one pure unit vector $e$ in its domain. Subtract the initial mean energy. Split the Hilbert space into the orthogonal complement of $e$ and the line through $e$. Then
$$
H=\begin{pmatrix}B&g\\g^\dagger&0\end{pmatrix},\qquad
K=\|g\|=\|He\|.
$$
Here $B$ is the compression of $H$ to the complement. This representation is valid in infinite dimension. The projection onto $e$ preserves the domain, and removing the bounded self-adjoint coupling leaves a self-adjoint block diagonal operator, hence a self-adjoint $B$ on its part. The evolved vector stays in the domain. Write it up to phase as $(z,-c)$ with $c\ge0$. Define
$$
d=\|z\|^2=1-c^2,\qquad
\mu=\langle z,Bz\rangle,\qquad
\nu=\|Bz\|^2 .
$$
These are unconditional outgoing moments from the joint alternative of projecting onto the initial direction or measuring the spectral resolution of $B$ in the complement. The measured survival probability is $c^2$. No projection occurs during the free evolution. The offsets are measured relative to the initial mean. This is a specified final observable, distinct from measuring the conserved $H$ itself.

For $0<c<1$ the following bound is sharp over all receivers compatible with the three numbers.
$$
\boxed{
K^2\ \ge\ \frac{\mu^2}{4c^2 d}+
 \frac{\nu-\mu^2/d}{(1+c)^2}
=\frac{\nu}{(1+c)^2}+\frac{(1+3c)\mu^2}{4c^2(1+c)^3}.
}
$$
The first term in the first expression is the mean-energy constraint. The other charges for spread around the outgoing conditional mean. Both have units of energy squared. A classical wave generator in angular frequency units gives the same statement in squared frequency units.

### Two perpendicular components suffice

Resolve both $g$ and $Bz$ along $z$ and perpendicular to it. Write
$$
\gamma=g^\dagger z,\quad g=z\bar\gamma/d+w,\quad
Bz=(\mu/d)z+v,\quad v,w\perp z,\quad
\|v\|^2=\nu-\mu^2/d.
$$
Conservation of the first moment gives $2c\operatorname{Re}\gamma=\mu$. Conservation of the squared norm of $H$ applied to the state gives
$$
K^2=\|Bz-cg\|^2+|\gamma|^2 .
$$
Insert the decompositions and cancel the parallel terms using the first moment. The result is
$$
d\|w\|^2=\|v\|^2-2c\operatorname{Re}\langle w,v\rangle ,
\qquad\text{equivalently}\qquad
\|v-cw\|=\|w\|.
$$
The triangle inequality gives $\|v\|\le(1+c)\|w\|$. Combining this with $|\gamma|\ge|\mu|/(2c)$ and $K^2=|\gamma|^2/d+\|w\|^2$ proves the claim. This shorter proof also recovers [62E](strength.md) by using two offsets $0,1$ with $\mu=\nu=b$.

### Why three directions suffice for the infimum

In the following constructions we can choose the outgoing spectrum. No claim is made about attainability for a given material with fixed levels or a bounded observation time.

* If $\mu\ne0$, use just the outgoing offsets $0$ and $\nu/\mu$, with respective probabilities $a=d-\mu^2/\nu$ and $b=\mu^2/\nu$. These are nonnegative by Cauchy–Schwarz. For $a>0$, [62E](strength.md#why-this-cannot-be-improved) approaches the bound with the probabilities exact. Scale all energies by $|\nu/\mu|$ and reverse the sign of the generator if necessary. For $a=0$ a single detuned pair attains the bound. A zero offset here is a direction orthogonal to the initial state.
* If $\mu=0,\nu>0$, take offsets $\pm E$ with $E=\sqrt{\nu/d}$. Give each link strength $K/\sqrt2$ where $K=E\sqrt{(1-c)/(1+c)}$. At time $\pi\hbar/\sqrt{E^2+K^2}$ the center amplitude is $(E^2-K^2)/(E^2+K^2)=c$ and each other probability is $d/2$. This follows by diagonalizing the three eigenvalues $0,\pm\sqrt{E^2+K^2}$. It attains the bound.
* If $\nu=0$ use a resonant pair with arbitrarily small positive coupling. At $c=1$ there is no outgoing signal and zero coupling suffices. At $c=0$ the first moment forces $\mu=0$ and the second gives $K^2=\nu+|\gamma|^2\ge\nu$. The symmetric pair works there too for $\nu>0$.

The theorem allows all spectral multiplicities. [Rotated examples](spectrum-tests.csv) spread two levels over up to 20 coordinates without affecting the lower limit. The freedom to put weight at either sign of an offset is physical when the source is not the lowest mode.

## Fewer measurements under a spectral assumption

Suppose $B\ge0$. Let $b$ be the joint probability per launch of reaching any mode at offset at least $\Delta>0$. Then $\mu\ge b\Delta$ and $\nu\ge b\Delta^2$. Insert both into the second form of the bound. For given departure $d$ and $b$ this is sharp since the uncounted departure can lie at zero offset and the counted part at $\Delta$.

In a prospective test measure total departure 0.80 and high-band probability 0.16. Keep the entire ensemble of 50,000 independent launches. With bias 0.005 and sampling allowance 0.01 per rate, use lower endpoints 0.785 and 0.145. The bound increases in both rates. It requires $K/\Delta\ge0.29381$ to displayed precision. This would exclude an independently certified ceiling 0.27. For other data apply the same rule with nonnegative lower endpoints and reject only on strict separation. Either sampling interval misses with combined probability at most $4e^{-10}$ by Hoeffding. Include calibration failure separately and bound loss, background, source impurity and energy resolution. The two counts are correlated. The union bound needs no independence between them.

Two ways the inference fails are informative.

* Admit negative offsets. The symmetric pair above can empty the center completely with half the pulse in the upper band. Substituting $b\Delta$ for the signed mean would give an impossible positive mean at $c=0$.
* Measure only local diagonal energies. Take $B$ to be a two-by-two matrix of ones and couple with norm 0.1 to its antisymmetric zero-energy eigenvector. At half departure the true moments vanish. Using the two diagonal entries would give $\mu=\nu=0.5$ in the chosen units and falsely require $K\ge0.5$. The ratio can grow without bound as the coupling is reduced and the duration increased.

## Independent continuous-spectrum check

Take the half-infinite nearest-neighbor chain starting at site zero, unit hopping, no diagonal energy. Launch site zero. The known infinite-chain propagator and its [opposite image](spectrum-protocol.md) at site $-2$ make site $-1$ vanish. For $n\ge0$ this gives $\psi_n=(-i)^n[J_n(2t)+J_{n+2}(2t)]$. Neighboring phases give $\mu=0$. Directly evaluating the norm using $H^2$ conservation yields $\nu=1-|\psi_1|^2-|\psi_0|^2-2\operatorname{Re}(\bar\psi_0\psi_2)$. Independently, the spectral transform on sites $n\ge1$ sums $\sqrt{2/\pi}\,\psi_n\sin(n\theta)$, with frequencies $2\cos\theta$.

[Code](spectrum.py) compares the formula, a truncated chain evolved by tridiagonal diagonalization and numerical integration of the weighted squared sine series. At time 10 the eight-term sine series misses the second moment by 0.855 despite a tiny quadrature error estimate. At 64 sites both calculations agree within $10^{-12}$ at all three test times. [Refinement](spectrum-steps.csv) separates truncation from integration. [Random tests](spectrum-random.csv) use 1,600 dense contacts, seed 620610, tolerance $10^{-9}$. [Plot data](spectrum-data.csv) are analytic samples.

**Decision.** The same two conserved quantities replace a postulated number of receiver modes by a spectral readout. This is an improvement in scope and explanation within established wave mechanics. The initial direction and the receiver energy measurement remain physical assumptions. The [known initial curvature](spectrum-protocol.md) gives $K^2/\hbar^2=\lim_{t\to0}(1-|\langle e,e^{-itH/\hbar}e\rangle|^2)/t^2$. An actual experiment needs a finite-time upper certificate before it can use the comparison.
