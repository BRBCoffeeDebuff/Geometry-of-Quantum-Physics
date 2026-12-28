# 23C · Did the wave really take the short route?

[Record and reproduction](README.md) · [Literature, assumptions and frozen tests](time-protocol.md) · [How the state space entered](pairs.md)

Imagine watching the hand of a clock in three photographs. You could check whether the second picture lies halfway between the other two. Even if it does, the hand might have made several complete turns. Can we do better with light?

Prepare the same wave many times. On separate trials let it evolve for one interval, another interval, or both, then undo the preparation and check how much returns to the starting port. There is no measurement halfway through the long trial.

**A wave can take a longer route even in the simplest two-mode experiment.** Put 75% of the input power in one mode and 25% in another. Let the relative phase advance by a sixth of a turn per interval. At the first reading 81.25% returns. On a shortest route at constant speed the second reading must be **39.0625%**. Both classical interference and quantum mechanics give **43.75%**.

![A 75/25 wave misses the predicted return. A three-frequency wave passes an evenly spaced test. A sequence of much longer trajectories comes close even at uneven times.](arcs.png)

These are calculations. The distance here measures how distinguishable two **wave states** are, using a geometry unchanged by any reversible mixer. The shortest-route hypothesis in this space fails. It remains possible to choose a different space, limit the allowed motion or give individual controls different costs. Such a proposal needs to say what the new cost measures independently. [Ordinary optical travel time and a local race between light paths](../TemporalPaths/minimum.md) have different tests.

## What the experiment buys us

For the prepared pure state let $P(t)$ be the fraction returning at time $t$, or the probability of the return outcome. Write

$$
a=\arccos\sqrt{P(t)},\quad b=\arccos\sqrt{P(u)},\quad
c=\arccos\sqrt{P(t+u)} .
$$

The three angles are the distances between the three pairs of states at times $0,t,t+u$. We need **one stationary reversible evolution** to infer the middle-to-final distance from a fresh input run for time $u$.

* If $a+b>c$, even the route through the middle state is longer than the direct distance. No estimate of the wave's instantaneous speed is required.
* If $a+b=c$, there can still be hidden turns. For a moving state with $a,b>0$ and $a+b<\pi/2$, **exact** agreement plus $a/t=b/u$ suffices to certify the shortest segment when $t/u$ is irrational. The proof below recovers the two occupied frequency values up to a common shift and interchange.
* A laboratory can never confirm an exact irrational ratio or exact equality. With arbitrary bandwidth even a whole finite set of precise readings can be misleading. We can reject a proposed shortcut with a margin. Close agreement bounds the *sampled phases*, with further information needed about the intervening motion.

A two-mode orbit looks like a circle of latitude on the usual sphere of two-path states. A 50/50 input follows the equator. Away from it, a rotation about the same axis follows a smaller circle. The shortest arc between two of its points cuts across latitudes. Following that shortcut can demand a different physical mixer. If only a fixed phase shifter is allowed, the constrained route need not be shortest among all possible wave states.

## Worked design and the ordinary calculation

Use two lossless modes of an independently calibrated linear oscillator network with angular frequency difference $\Omega$ in radians per second. Set $t=u=\pi/(3\Omega)$ and prepare amplitudes $(\sqrt{3}/2,1/2)$ in the normal modes. The matched analyzer is the inverse preparation followed by a measurement of the starting port. With a one-excitation state and a projective measurement the probability is

$$
P(t)=\left|\tfrac34+\tfrac14 e^{-\mathrm i\Omega t}\right|^2
=1-\tfrac34\sin^2(\Omega t/2).
$$

The identical calculation gives normalized power for classical fields. The shortest-path constraint uses only the first return and stationarity. When $P(t)>1/2$, it requires $P(2t)=(2P(t)-1)^2$. Thus the positive excess is $7/16-(5/8)^2=3/64$. For a balanced input the pair of returns is $3/4,1/4$ and equality holds. If $P(t)<1/2$ a shortest segment of duration $2t$ is already impossible, since its two equal sublengths would exceed the maximum distance.

**Prospective test.** Prefer calibrated wave power to photon counters for this comparison. Randomize the one- and two-interval runs and retain all trials. Measure the initial power and the selected output, record the other port and loss separately, and retain low and zero readings. Check preparation fractions with the analyzer bypassed, $\Omega$ with an independent beat measurement, and time, phase drift, linearity, leakage and matched readout with known reference signals. A reference phase drift or time-dependent loss can mimic a changed return. A no-evolution run and a balanced run are controls. This test uses no adjustable spectral fit to the second reading.

Use one primary contrast, 100,000 independent readings in $[0,1]$ per duration, with a deterministic systematic bound 0.002 on **each** ideal fraction, including timing and departures from identical preparation and stationarity. Simultaneous 99% Hoeffding intervals have common half-width

$$
\epsilon=\sqrt{\log(400)/(2\cdot100000)}+0.002 \simeq 0.00748 .
$$

If the lower endpoint for the first mean exceeds $1/2$, reject a shortest segment when the lower endpoint for the second exceeds the squared expression evaluated at the first upper endpoint. At the conventional means there is still a margin above 0.020. An interval entirely below the allowable triangle bound instead calls the common model or readout into question. Use these sample counts only if the support, independence and calibration bounds hold. An inferred statistical calibration needs its own share of the error budget. Do not clip detector noise or condition on survival. The remaining simulated cases are controls and explorations. They do not add experimental significance.

An observed result consistent with 43.75% would challenge this invariant shortest-path prescription for the specified coherent preparation. It would establish no preference between quantum and classical wave propagation, no timing rule for a click and no faster path for light.

## Mathematical appendix

### 1. What forces the equation of motion?

The [preceding theorem](pairs.md) identifies preparation states with complex density matrices in finite dimension $n\ge2$. Add an elapsed clock in seconds with continuous affine reversible evolution $F_{t+u}=F_t F_u$, $F_0=I$. By the affine version of Wigner's theorem, every such symmetry is implemented by a unitary or an antiunitary. The two types are disjoint compact sets on states in these dimensions. Continuous motion from the identity stays in the unitary component. This is the Lie group $PU(n)$ of unitaries modulo scalar phase. Its continuous one-parameter subgroups are exponentials, hence

$$
F_t(\rho)=e^{-\mathrm iKt}\rho e^{\mathrm iKt},\qquad
\dot\rho=-\mathrm i[K,\rho].
$$

Here $K$ is Hermitian with units of angular frequency. The kernel consists of scalar matrices, so use the traceless representative. A lift of a pure state obeys $\mathrm i\dot\psi=K\psi$ after choosing its common phase. The spectrum, norm, trace and expectation of $K$ are conserved. Any Hermitian $K$ is allowed mathematically. Reversibility removes dissipative dynamics and stationarity excludes changing drive laws. The formula alone selects no frequencies, Hamiltonian or state reduction. A generic traceless generator has $n^2-1$ real parameters in either description.

### 2. What makes the generator an energy?

Conservation under one evolution is too weak. Every spectral function of $K$ is conserved. Impose the stronger, known [energy assignment premise](time-protocol.md). To every traceless $K$ assign a Hermitian energy observable $E(K)$, real-linear in $K$, with conserved mean on every state under its own evolution. Assume at least one observable has nonconstant mean across states. Take the energy zero out by subtracting its trace part. Then

$$
[E(K),K]=0,\qquad E(K)=\kappa K+\ell(K)I
$$

where the second equality restores the removed trace part. Here is the reason. Differentiation gives the first condition because states separate Hermitian operators. Multiplication by $-\mathrm i$ identifies the traceless spaces with $\mathfrak{su}(n)$. The traceless assignment is a commuting linear map there. Its complexification on $\mathfrak{sl}_n(\mathbb C)$ is also commuting by polarization. [Brešar & Zhao, Corollary 3.3](https://arxiv.org/pdf/1801.01109#page=11) puts it in the centroid, so it commutes with every adjoint action. This Lie algebra is simple, making the adjoint representation irreducible. Schur's lemma gives a scalar. Preservation of the real form makes it real. The discarded scalar functional $\ell$ is linear.

Therefore energy differences are proportional to frequency differences **within this system** under the assignment premise. The real nonzero $\kappa$ has units of action. Its sign relative to the clock, magnitude and universality across different systems require independent input. Calling it $\hbar$ supplies a calibration. This argument does not quantize any individual exchange. [Note 21](../TemporalPaths/action.md) shows why a phase winding cannot do this alone.

Dropping linearity permits $E(K)\propto\mathrm{tr}(K^2)K$ with a coefficient of suitable units. Restricting to diagonal generators permits arbitrary linear maps within the traceless diagonals. The [direct rank tests](energy.csv) solve the polarized equations $[E(A),B]+[E(B),A]=0$ with unrestricted traceless output. Full controls leave one free scalar for $n=2,3,4$. Diagonal-only inputs leave 1, 4 and 9 free coefficients respectively. This checks a known theorem's application.

### 3. Which distance, and why is it unique here?

Assume lengths are integrals of continuous local norms on tangent vectors to pure rays, invariant under every reversible unitary. Choose a unit representative $\psi$ and a tangent vector perpendicular to it in the complex inner product, removing the common phase direction. The subgroup fixing that ray acts transitively on the ordinary unit sphere of its tangents. Thus any invariant norm is a multiple of the ordinary norm there. Transitivity on rays fixes the same multiplier everywhere. Set the multiplier to one. We obtain the Fubini–Study length and distance

$$
ds^2=\langle d\psi|d\psi\rangle-|\langle\psi|d\psi\rangle|^2,
\qquad D(\psi,\phi)=\arccos|\langle\psi|\phi\rangle|.
$$

Indeed along a curve choose the phase so $\langle\psi|\dot\psi\rangle=0$. Its length on the real unit sphere is at least the spherical angle between the lifted endpoints, which is at least $D$. Choose the final phase for nonnegative real overlap. A great arc $\cos r\,\psi+\sin r\,\eta$ with $\eta$ the normalized orthogonal component of the endpoint is perpendicular to the phase direction and attains $D$. The zero-distance case is constant. This argument includes nonquadratic candidate norms. It does not cover constraints on admissible velocities or a distinguished apparatus direction.

At fixed $K$, the speed is the constant $\Delta K=\sqrt{\langle K^2\rangle-\langle K\rangle^2}$. In the horizontal lift the acceleration is $-(K-\langle K\rangle)^2\psi$. For motion along a shortest arc at this speed it must equal $-(\Delta K)^2\psi$, the great-circle equation. Thus every occupied frequency differs from the mean by $\pm\Delta K$. If $\Delta K>0$ each sign carries half the weight by the mean condition. Conversely such a state gives the great arc and stays minimizing until $\Delta K\,t=\pi/2$. A stationary ray has $\Delta K=0$. This is the [known survival-bound equality condition](https://arxiv.org/pdf/0804.4618#page=4). A generator moving **every** ray along even locally minimizing arcs must be scalar, since otherwise we can choose a biased superposition of two eigenvectors.

The same tangent geometry gives the Robertson–Schrödinger inequality. For finite Hermitian observables $A,B$, apply Cauchy–Schwarz to $(A-\langle A\rangle)\psi$ and $(B-\langle B\rangle)\psi$. Their squared norms are the variances and the inner product has real part $\langle\{A,B\}\rangle/2-\langle A\rangle\langle B\rangle$ and imaginary part $\langle[A,B]\rangle/(2\mathrm i)$. The variance product bounds the sum of the squares of these parts. This step does not justify an unbounded position or momentum operator.

### 4. A three-return converse

**Claim.** Let $t,u>0$, $a,b>0$ and $a+b<\pi/2$ for a single stationary pure orbit. If $c=a+b$, the sampled spectral phases fall in exactly two classes with equal total weight. If $t/u$ is irrational, exactly two distinct frequencies are occupied. With this irrational ratio the orbit over $[0,t+u]$ is minimizing **if and only if** $c=a+b$ and $a/t=b/u$.

Draw a frequency $\omega$ with probability equal to its occupied spectral weight. The return amplitude is its characteristic function $\mathbb E e^{-\mathrm i\omega t}$. Multiply the two phase factors at $t,u$ by separate constants of modulus one making their means real and positive. Call the resulting random variables $X,Y$, and put

$$
C=\cos a,\quad D=\cos b,\quad S=\sin a,\quad H=\sin b.
$$

Then $\mathbb E X=C$, $\mathbb E Y=D$ and $|\mathbb E XY|=\cos c$. The standard three-state lower bound follows from

$$
|\mathbb E XY|\ \ge\ \Re\mathbb E XY
\ \ge\ CD-SH=\cos(a+b).
$$

The second inequality is Cauchy–Schwarz on centered variables. With $k=H/S$, the residual $R=Y-D+k(\bar X-C)$ satisfies

$$
\mathbb E|R|^2=2k(\Re\mathbb E XY-\cos(a+b)).
$$

If $c=a+b$, $R=0$ on every occupied frequency. Write $\lambda=D+kC$. The two unit-modulus conditions now require

$$
1=|\lambda-k\bar X|^2,\qquad
\Re X=\frac{\lambda^2+k^2-1}{2\lambda k}=C .
$$

Hence $X=e^{\mathrm i\sigma a}$ and $Y=e^{\mathrm i\sigma b}$ for the **same** sign $\sigma\in\{+1,-1\}$. The real mean of $X$ gives both signs equal weight. Two frequencies with identical phase pairs differ by whole turns at both times. Irrational $t/u$ forces their difference to vanish.

Necessity of both equalities for a shortest segment follows from constant speed and subarc minimality. For sufficiency choose the oriented frequency difference $\Delta$ from the minus class minus the plus class, so $\Delta t=2a+2\pi m$ and $\Delta u=2b+2\pi n$ for integers $m,n$. Equal angular speeds give $m/t=n/u$. Irrationality forces $m=n=0$. The speed is then $\Delta/2=a/t$ and the full length $a+b=c$. Degenerate cases with a zero sine or an orthogonal endpoint are excluded from this inference. In particular a zero return angle can hide any number of full turns at that spacing.

### 5. What is stable under finite precision?

Let $\delta=\cos c-\cos(a+b)\ge0$ in the same open angle range. Fix $\sigma$ to select the closer of $e^{\pm\mathrm i a}$ to $X$, using either at equality. With $A=(1+\lambda+k)/(\lambda k S)$,

$$
\begin{aligned}
\mathbb E|X-e^{\mathrm i\sigma a}|^2 &\le 2k A^2\delta,\\
\mathbb E|Y-e^{\mathrm i\sigma b}|^2 &\le 2k(1+kA)^2\delta,\\
|\Pr(\sigma=+1)-1/2| &\le A\sqrt{2k\delta}/(2S).
\end{aligned}
$$

To see this, let $Y_*=\lambda-k\bar X$. The reverse triangle inequality gives

$$
2\lambda k|\Re X-C|=\big||Y_*|^2-1\big|\le (1+\lambda+k)|R|.
$$

The product of distances from $X$ to the two candidate points is $2|\Re X-C|$ and the larger distance is at least $S$ by the separation of the points. Thus the nearer distance is at most $A|R|$. Comparing $Y_*$ with the corresponding second point gives the bound $(1+kA)|R|$ for $Y$. Use the residual identity and $\mathbb E\Im X=0$ for the weight estimate. The constants degrade near the endpoints. In a real uncertainty interval maximize the right sides over all feasible readings and clock calibrations. A bound above the trivial maximum carries no information.

To convert this into a frequency statement, suppose independent calibration bounds the occupied spectral diameter by $B$. For $0<r\le B$ define

$$
\mu(r,B)=\min_{r\le v\le B}2\sqrt{\sin^2(vt/2)+\sin^2(vu/2)}.
$$

It is positive for exactly incommensurate steps by compactness. More generally one needs a verified positive lower bound over the clock uncertainty set. For instance if $Bt\le\pi$ then $\mu\ge 2\sin(rt/2)$. Choose any $\eta$ with $0<2\eta<\mu$. Except for weight at most $2k[A^2+(1+kA)^2]\delta/\eta^2$ by Markov's inequality, the phase pairs are within Euclidean distance $\eta$ of their assigned pair. Each retained class has frequency diameter below $r$ by the triangle inequality and the definition of $\mu$. Even a tiny discarded weight can matter to a speed estimate if its frequency is very high.

### 6. Failed inferences and why they matter

**Equal steps.** Take frequencies $(0,1,2\pi)$ and weights $(1/4,1/2,1/4)$, with $t=u=1$. The first and third frequencies agree at every integer time. The returns coincide with the balanced two-level model on that grid. The actual length over two units is 4.9321 while the shortest arc has length 1. Changing $u$ to $\sqrt2$ gives angle slack 0.42357. Two steps sharing a common clock lattice can be fooled by adding whole revolutions per tick.

**Angle equality without the speed check.** With $t=1,u=\sqrt2$, take equal weights at $0$ and $10\pi+0.2$. The half-gap times are $5\pi+0.1$ and $7\pi+0.364687\ldots$. Thus $a+b=c=0.464687\ldots$ exactly but the traveled length is $12\pi+c$. The measured speeds differ by about 0.15787 per time unit. This is a geodesic continued past its minimizing segment. The speed check was added [after this failure](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/65e7cf0ffe613b65136b0e6b338ea27f094d5d2e).

**Any finite fixed list with noise and no bandwidth limit.** Start with a short two-level arc with equal weights at $0,\omega_1$ for the times of interest. In a chosen time unit take the actual frequencies to be $0,\omega_1,2\pi q$ with weights $1/4,1/2,1/4$. For any finite list $t_j$ there are arbitrarily large integers $q$ making every $qt_j$ as close to an integer as desired. Indeed partition the unit cube of dimension $m$ into $L^m$ equal small cubes and place the fractional vectors of $k(t_1,\ldots,t_m)$ for $k=0,\ldots,L^m$. Two in one cube give a positive difference $q$ with all errors below $1/L$. If some fixed $q$ recurs at unbounded $L$, all its multiples work exactly.

The amplitude change at each reading is $(e^{-2\pi\mathrm i q t_j}-1)/4$, so the return probability error is at most $\pi/L$. Meanwhile the speed diverges, since the new component has weight $1/4$ and a growing gap. Every finite schedule with positive error allowances admits indistinguishable examples of unbounded length. This is a use of [simultaneous approximation](time-protocol.md), with times and frequency interchanged relative to quantum recurrence. It does not cover random continuously distributed observation times with a prior fixed generator, or independent analog bandwidth monitoring.

At $t=1,u=\sqrt2,\omega_1=1$ and $q=2378$, the [simulation](wrapping.csv) differs from the short wave by at most 0.000231 in return at the three observation times. The actual length exceeds 15,618 radians. Its phase-pair root-mean-square error is about 0.000330, within the conservative 0.002166 bound. The huge frequency is a deliberate counterexample, with no claim about the spectrum of a real source.

## Computational audit and decision

[First design](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/0fb4130e279768e67af72a1043496b131164bbb6) · [Direct evolution](orbits.py) · [Follow-up and figure](arcs.py) · [Examples](arcs.csv) · [Rate comparison](rates.csv) · [All trials](orbit-tests.csv)

The seeded 480 cases cover 2, 3, 5 and 8 dimensions. Direct complex propagation agreed with an independently evaluated spectral sum to $3.20\times10^{-14}$ and with a real quadrature exponential to $3.23\times10^{-13}$. The latter uses a different representation and the same exponential library. All 365 cases in the tested interior angle window met the phase and weight bounds. The excluded cases remain in the table with empty bound fields. Floats close to equality are numerical checks only. The exact examples use algebra. The count of simulated systems has no bearing on an experimental confidence level.

**Assessment.** The ordinary amplitude calculation takes a single line. The geometric picture explains the failure of the shortcut and identifies a measurable three-return constraint, with no new prediction beyond coherent mechanics. Shortest distance has a valid role as a lower bound on travel in state space. Replacing motion with the minimizing arc loses correct predictions. The energy correspondence saves free coefficients only if its linearity is supplied. The measured clock, the control frequency and a universal action unit remain distinct. No part of this result selects a single detector record.

**Next unresolved step.** An exact canonical position–momentum commutator is impossible on every finite matrix space, since a commutator has zero trace. Screen how a continuum of positions, a translation law, operator domains and a common action scale enter the passage to unbounded observables. Preserve the distinction between a finite camera's readouts and a mathematical continuum.
