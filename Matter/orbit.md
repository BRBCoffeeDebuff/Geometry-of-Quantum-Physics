# 25B · Can one moving wave reveal an energy ladder?

28 December 2026 · [Research record](README.md) · [Sources and frozen tests](orbit-protocol.md) · [Free particle](free.md) · [Why counting turns was insufficient](../TemporalPaths/action.md)

Picture a small wave in a trap. Push it off center, let go and watch its position and momentum on fresh copies. In a harmonic trap they go round a circle. The width in each direction stays at the minimum allowed for that particular circular packet.

**One perfectly observed moving packet can be enough to fix every energy spacing.** This needs a closed system obeying the same law at every starting time, the usual wave geometry on a line and a calibrated pair of position and momentum measurements. It works because the displaced packet contains a little of every spatial pattern of the oscillator. As it moves, each pattern cycles a different number of times. Their relative turning rates tell us the spacings. Watching just the center would miss the crucial test that the packet keeps its shape.

There is a limitation with experimental consequences. The high patterns contribute very little. We can move one of their energies substantially and barely disturb the observed motion. And if we look at regularly spaced times, an extra whole turn between readings can make even a large error invisible.

![A simulated shifted level passes all regular checks. A separate graph shows what could be inferred from a hypothetical error-free randomized run.](orbit.png)

**Worked example.** In the left panel the blue dots are the expected positions and momenta at 16 equally spaced times. The orange curve results from raising the energy assigned to just the second excited pattern by 16 spacings. At each dot even the whole wave is correct. In between, an analyzer looking for the expected wave fails up to 79% of the time. The random schedule below gives **39.48%** failures on average. Moving instead the twelfth level by half a spacing gives only about **2.31 failures per million**.

The right panel answers a separate question. Suppose 100,000 independently timed checks all passed and we could limit measurement bias to ten parts per million. With the assumptions below we could then put at least 95% of the energy distribution for each of the first six prepared patterns inside its expected band, up to a common shift. This is a prospective confidence statement. We have no such data.

## What follows for the amount exchanged?

An exact orbit rules out missing steps in the **spectrum** in this model. The earlier argument from periodicity alone allowed skipped integers. In energy units the spacing is $\kappa\Omega$ for measured angular frequency $\Omega$ and the same action conversion $\kappa$ as in [25A](free.md). The argument leaves its numerical value and any energy added equally to all levels free. It also cannot say which transition a detector will accept. An interaction linear in position can connect adjacent levels. A quadratic interaction connects levels two apart or leaves the index unchanged. Readout and irreversible registration remain separate questions.

The ordinary derivation is shorter if we grant the Hamiltonian from the start. Insert $H=P_{\rm phys}^2/(2m)+m\Omega^2 X^2/2$, put $a=(Q+iP)/\sqrt2$ in dimensionless variables, and obtain $H=\kappa\Omega(a^\dagger a+1/2)$. The same algebra gives the ladder and the half step. The value here is the reverse direction. What can the observed motion force when we have **not supplied the potential**?

## Technical appendix

### 1. A single orbit and a complete set of spatial patterns

Let $Q=X/\ell$, $P=\ell P_{\rm phys}/\kappa$, on the scalar line with $P=-i\partial_Q$. Choose the length $\ell$ from independent width calibration. For the ordinary oscillator $\ell=\sqrt{\kappa/(m\Omega)}$. Write time in angle units $u=\Omega t$, $\Omega>0$. Define $a=(Q+iP)/\sqrt2$ and $N=a^\dagger a$. Here $N$ labels Hermite modes, unrelated to the continuous intermediary action in Note 12. No energy meaning is assigned to $N$ yet.

The normalized Gaussian $\pi^{-1/4}e^{-Q^2/2}$ is killed by $a$. The functions $|n\rangle=(a^\dagger)^n|0\rangle/\sqrt{n!}$ are orthonormal by $[a,a^\dagger]=1$ on Schwartz functions. They span because polynomials times this Gaussian are dense. Indeed a vector perpendicular to every one has an entire bilateral Laplace transform after multiplication by the Gaussian, with all derivatives zero at zero. Fourier uniqueness then gives the zero vector. The closure of $N$ on their finite span has eigenvalues $n=0,1,\ldots$.

Fix $\lambda>0$, with $p_n=e^{-\lambda}\lambda^n/n!$. Define

$$
|\theta\rangle=\sum_{n\ge0}\sqrt{p_n}\,e^{-in\theta}|n\rangle,\quad
z_\theta=\sqrt\lambda\, e^{-i\theta},\quad R_u=e^{-iuN}.
$$

These are eigenpackets of $a$ with eigenvalue $z_\theta$. Their means are $(\sqrt2\,\mathrm{Re}\,z_\theta,\sqrt2\,\mathrm{Im}\,z_\theta)$ and their variances are both $1/2$. Here $|0\rangle$ with a number index denotes the ground pattern. To avoid confusion write $|\theta{=}0\rangle$ for the *displaced* initial packet. The predicted motion $R_u|\theta\rangle=|\theta+u\rangle$ is a clockwise rotation with our convention.

**Observable.** For an output state $\sigma$ at angle $\theta$ let $f=1-\langle\theta|\sigma|\theta\rangle$. A displacement to the origin and a test for the original Gaussian measures $f$ as failure probability. Alternatively, with finite second moments,

$$
 f\ \le\ \mathrm{Tr}\,\sigma (a-z_\theta)^\dagger(a-z_\theta)
 =\frac{\langle(Q-\sqrt2\,\mathrm{Re}\,z_\theta)^2\rangle+
 \langle(P-\sqrt2\,\mathrm{Im}\,z_\theta)^2\rangle-1}{2}.
$$

The displaced number operator is unitarily equivalent to $N$ by spatial translation and modulation. It dominates the projection outside its unique null vector. This is the [standard fidelity witness](orbit-protocol.md). It uses independent measurements of the two quadratures. The binomial design below uses direct projection, since unbounded second moments need additional tail controls.

**Exact converse.** Suppose the autonomous unitary group $U_u=e^{-iuG}$ takes the same prepared packet to the predicted ray at every time in a nonempty open interval. For any sufficiently small lag $s$, $V_s=R_s^\dagger U_s$ fixes the rays $|\theta\rangle$ for an open subinterval by the group law. Their pairwise overlaps have magnitude $\exp[-\lambda(1-\cos(\theta-\phi))]>0$. Preservation of inner products forces a single common phase. These rays span densely even on the subinterval. Orthogonality would give the entire function $\sum_n\overline{c_n}\sqrt{p_n}w^n$ vanishing on an arc and hence identically. Thus $U_s=e^{i\gamma(s)}R_s$. Subdivision extends this to all times. A continuous scalar character has the form $e^{-ics}$, proving

$$
G=N+cI .
$$

No differentiability of the observed ray was needed. An alternative proof on a full period Fourier-projects the coherent circle onto each $|n\rangle$. The nonorthogonality and circle facts are [prior results](orbit-protocol.md). The finite-error case below uses the full circle, since analytic continuation from a short arc can be very unstable.

* A centered vacuum $\lambda=0$ tests only one vector. An extra internal sector can remain unseen if the position representation is reducible.
* A time-dependent generator $G(u)=N+B(u)$ with $B(u)=b[I-|u\rangle\langle u|]$, real constant $b\ne0$ and $|u\rangle$ the target moving packet, produces the same orbit. In the rotating frame the extra operator is constant, so this example has a well-defined propagator. Autonomy does real work.
* Even perfect centroids and variances have this implication only with the stated quantum measurement geometry. An ordinary classical density rotating rigidly in a harmonic potential gives the same means and covariance with continuous energies. The complex wave and its spatial projections supply more structure than a phase-plane drawing.

### 2. A sharp error conversion on a circle

For any unitary $V$ on this space let $\rho=\sum_n p_n|n\rangle\langle n|$ and set

$$
d=1-\int_0^{2\pi}|\langle\theta|V|\theta\rangle|^2\frac{d\theta}{2\pi},
\qquad F=1-|\mathrm{Tr}(\rho V)|^2.
$$

$d$ is the average failure to retain the input. $F$ is the entanglement infidelity for a purification of $\rho$. For actual dynamics compared with a rotation use $V=R_s^\dagger U_s$. We claim

$$
 F\le d/g,\qquad
 g=1-\sum_{n\ge0}\frac{2p_np_{n+1}}{p_n+p_{n+1}}>0 .
$$

For a general positive summable distribution use $g=1-\sup_{j\ge1} C_j$ with $C_j=\sum_n 2p_np_{n+j}/(p_n+p_{n+j})$. The nearest-neighbor formula holds for unimodal probabilities. The constant $1/g$ cannot be decreased even arbitrarily close to the identity.

**Proof.** The Fourier coefficient at signed mode difference $j$ of $\langle\theta|V|\theta\rangle$ is $b_j=\sum_{m-n=j}\sqrt{p_m p_n} V_{mn}$. These identities hold by finite truncation and uniform convergence of the packets in norm. Write $E_j=\sum_{m-n=j}(p_m+p_n)|V_{mn}|^2/2$. Row and column normalization give $\sum_j E_j=1$, and $E_0\ge|b_0|^2$ by Jensen. Weighted Cauchy gives $|b_j|^2\le C_{|j|} E_j$ for $j\ne0$. By Parseval,

$$
 F-d=\sum_{j\ne0}|b_j|^2
 \le (1-g)(1-E_0)\le (1-g)F .
$$

Each $C_j$ is at most $1-\sum_{n<j}p_n/2$ by the arithmetic mean bound. To see monotonicity for a unimodal sequence, extend it by zero to negative indices. Write $2xy/(x+y)$ as the integral of $4ab/(a+b)^3$ over $0<a<x,\ 0<b<y$ by two differentiations and zero boundary values. At fixed $a,b$ the sum counts the intersection of two nested integer intervals of superlevel indices after shifting the second by $-j$. Starting nested, the intersection length stays constant or decreases as $j$ increases. Integrate the nonnegative weights. This proof also works for a finite truncated Poisson distribution.

For sharpness take a real symmetric tridiagonal $A$ with zero diagonal and $A_{n,n+1}=2\sqrt{p_np_{n+1}}/(p_n+p_{n+1})$. It is bounded by 2 in norm. For $V=\exp(-i\xi A)$ the first-order terms on the adjacent diagonals attain the two Cauchy equalities. The variance across entries of the zero diagonal is $O(\xi^4)$ and all more distant diagonals together carry $O(\xi^4)$ squared weight by the operator norm expansion. Thus $F=\xi^2\mathrm{Tr}(\rho A^2)+O(\xi^4)$ and $d=gF+O(\xi^4)$. For a different worst shift use the same entries on that pair of diagonals. This sharpness concerns a fixed unitary comparison, without a claim of simultaneous sharpness for the entire trajectory.

For Poisson weights, $1-g=2\lambda e^{-\lambda}\int_0^1 x^\lambda e^{\lambda x}\,dx$. At $\lambda=2$ this gives **$g=e^{-2}$**. The [simulation](orbit-sharp.csv) gives ratio 7.389042 at $\xi=0.002$ against the limiting $e^2=7.389056$. The two other means yield limiting ratios 2.22441 and 31.07289. Using a larger orbit can worsen this error conversion even while increasing the weight of particular high modes.

**Loss breaks this statement.** A pure attenuator of power transmission $\eta$ maps a coherent state to one of amplitude $\sqrt\eta z$. Then $d=1-e^{-\lambda(1-\sqrt\eta)^2}$. Its entanglement infidelity is $1-e^{-2\lambda(1-\sqrt\eta)}$, since only the no-loss Kraus operator $\eta^{N/2}$ has nonzero weighted trace. One error is quadratic in small loss, the other linear. At $\lambda=2,\eta=0.999$, [the true error](orbit-loss.csv) is 0.001999 against a spurious upper bound of 0.00000370. One cannot extend the result to a general channel by ignoring this distinction.

### 3. How to get energy intervals from one launch setting

For each fresh copy choose $\theta$ uniformly from $[0,2\pi]$, and a lag $s$ uniformly from $[0,L]$, independently. Measure once, at $\theta$ or $\theta+s$ by fair coin, always starting from $|\theta{=}0\rangle$. Let $f(t)$ be the failure probability for the predicted packet at time $t$ and $q=\mathbb E[f(\theta)+f(\theta+s)]/2$. There is no intermediate disturbance. Neither a clock inferred from the outcome nor postselection is involved.

The trace distance between two pure states is the square root of their infidelity. By the triangle inequality through the actual trajectory and preservation of distance by $U_s$,

$$
\sqrt{1-|\langle\theta+s|U_s|\theta\rangle|^2}
\le \sqrt{f(\theta)}+\sqrt{f(\theta+s)} .
$$

Squaring, integrating and applying the circle inequality gives $\mathbb E_s F_s\le 4q/g$. This replaces preparing an entire circle of different inputs by one starting packet and a range of times.

**Turn this into a spectral statement.** Draw an index $n$ with weights $p_n$, then sample a value $E$ from the spectral measure of $G$ on $|n\rangle$. This defines a mathematical distribution, with no physical energy measurement required in the protocol. For $Z=E-n$ the characteristic function at $-s$ is exactly

$$
 \mathbb E e^{-is Z}=\sum_n p_n e^{ins}\langle n|U_s|n\rangle=\mathrm{Tr}(\rho R_s^\dagger U_s).
$$

This is the two-energy construction in the [literature record](orbit-protocol.md). It remains true for continuous spectra or off-diagonal interactions. It does not presume $G$ commutes with $N$. With an independent copy $Z'$ and $\mathrm{sinc}(x)=\sin(x)/x$ continued by 1 at zero,

$$
 \mathbb E_s F_s= \mathbb E[1-\mathrm{sinc}(L(Z-Z'))].
$$

For any half-width $a>1/L$, the probability that $|Z-Z'|\ge a$ is at most

$$
 B=\frac{4q}{g(1-1/(La))}.
$$

This follows from $|\sin x|\le1$ outside the central region and nonnegativity everywhere. Averaging over $Z'$ shows that **one common offset** $c$ exists with $\Pr(|Z-c|\ge a)\le B$. Therefore simultaneously for every $n$,

$$
\langle n|\mathbf1_{\{|G-(n+c)|<a\}}|n\rangle
\ \ge\ \max(0,1-B/p_n).
$$

The projection means spectral weight in the open interval of radius $a$ centered at $n+c$. Even for $G$ of unknown spectral type the inequality concerns probabilities for the prepared **Hermite patterns**. It does not establish one eigenvalue per band, exclude extra levels, identify the offset, or force discreteness at finite precision. For $a<1/2$ these intervals are disjoint. The quantitative result degrades for rare modes and short lag windows. The right side can then be zero.

### 4. What an instrument could report

Use a trapped motional mode with separately calibrated displacement and a binary projection onto the motional ground pattern after undoing the predicted displacement. Calibrate that reference pattern independently of the tested trap sequence. Fresh preparations, a common initial displacement $\sqrt2$, an external time reference for $\Omega$, length and momentum scale, and a phase-stable analyzer are required. The largest elapsed time is five turns. Record a success only for a confirmed target-mode event and count other outcomes including missing reports as failures. Calibrate false positives, preparation bias, losses, detector recovery and phase drift separately. With correct Gaussian probes an input displacement error $\Delta z$ alone causes $1-e^{-|\Delta z|^2}$ mismatch in an otherwise perfect target test. A systematic budget for the full protocol must also cover its interference with dynamical error.

An optical spatial-mode analogue with the same unitary and intensity rule can report the same failure fractions. Direct power readings require a separate error model. A classical point orbit alone supplies no probabilities for those projections. Photon counts in two ports and their timing are not predicted by this motional test.

**Timing is an assumption.** A finite timing grid cannot approximate every unknown generator uniformly. The alias example defeats that inference. Use independently randomized continuous timing with a verified distribution, or supply a bandwidth bound and include timing error in the budget. Total variation distance of the actual setting distribution from the specified continuous one bounds the error for any bounded failure probability. A purely discrete scheduler has total variation distance one. A small clock tick alone gives no such guarantee. More seriously, open dynamics or a time-varying trap infringe the theorem's premises. A small error on the orbit does not independently certify unitarity.

**Preselected confidence rule.** For $k$ failures among $M$ independent trials at identical randomized design, use the one-sided 95% Clopper–Pearson upper bound $u$ solving $\Pr_{\mathrm{Bin}(M,u)}(K\le k)=0.05$, with $u=1$ for $k=M$. Add the independently validated absolute systematic allowance $S$ and cap at one. Exclude only specified models predicting larger $q$ than that upper limit. This is a test against excessive predicted failure, with no lower-tail inference about perfection. If systematic bounds or the sampling model fail, make no exclusion.

At $M=100000,k=0,S=10^{-5}$, $q\le1-0.05^{1/M}+S=0.000039957$ rounded upward. With $L=8\pi,a=1/8$, $B\le0.001733$. Dividing the unrounded budget by each $p_n$ gives the [conditional guarantees](orbit-bands.csv). Modes 0 through 5 each have at least 95% inside their band, mode 6 at least 85.59%, and mode 8 no nontrivial lower bound. One common probability statement covers all indices, so no separate searches for the most favorable mode are involved. The zero-count case would exclude the stated Kerr and mixing examples, while allowing the displaced level 12. These are planning numbers. No ten-part-per-million calibration or physical trial is claimed.

## Attempts to break the comparison

[Direct exponentials and spectral calculation](orbit.py) · [Trajectory](orbit-path.csv) · [Lag integration](orbit-accuracy.csv) · [Spectral results](orbit-time.csv)

| Change to $N$ | Randomized failure $q$ | Actual probability of offset pairs differing by at least 1/8 |
|---|---:|---:|
| $+I/2$ | 0 | 0 |
| $+0.002N(N-1)$ | 0.02244835 | 0.00041905 |
| Raise level 12 by 1/2 | 0.000002315 | 0.000002315 |
| Couple patterns 1 and 3 with strength 0.03 | 0.00019480 | 0.00020285 |
| Raise level 2 by 16 | 0.39481602 | 0.39481602 |

The last line follows independently from $f(t)=2p_2(1-p_2)(1-\cos16t)$. The half-step leaves the entire orbit of rays unchanged. A path-dependent scalar would be a relative phase and is a separate controlled experiment requiring a calibrated reference. In particular, selecting a specific lift of rotations or taking the quadratic Hamiltonian with fixed zero can give a minus sign on a whole turn. The observed ray alone cannot fix it.

The non-diagonal simulation uses a real symmetric generator with mixing between two modes. Eigensystem sums over energy differences give the exact integrals in each truncation. Checks use separate quadratures of propagated states, dense matrix exponentials on a trajectory grid, and displaced occupation. In the alias case the coarse integration missed $q$ by 0.0568. Final absolute probability discrepancies are below $10^{-9}$. For these examples the truncated sector is invariant and the omitted Poisson probability at dimension 40 is below $2\times10^{-37}$. For an arbitrary coupled infinite system that truncation argument would fail. Small negative signed values at zero are rounding residuals.

[Angular checks](orbit-grid.csv) use direct phase sampling against sums along matrix diagonals. The low-resolution test can fail badly on a permutation reversing the order of modes. For dimension $D$, $2D-1$ equally spaced phases suffice for exact integration in exact arithmetic by Fourier degree. This finite basis result does not extend to an unrestricted physical time grid. [Random matrices](orbit-random.csv) and the near-saturating family test the analytic inequality separately. Numerical grids supply no experimental trial counts.

## Assessment

The same two measured quadratures that give a simple picture of rotation, together with repeated coherent evolution, constrain an entire ladder of relative phases. One displaced input suffices in place of testing every mode separately in the exact converse. The price is a scalar canonical wave space, a trusted preparation and measurement geometry, autonomy and unitarity. Those assumptions are stronger than the existence of a shared quarter-turn. The conventional prediction uses the same state, one trap frequency, one oscillator length, a displacement and a clock origin. For predicting forward motion it is simpler. The inverse result makes a new comparison possible inside that theory. It supplies no distinction from ordinary quantum physics, no numerical value of action and no mechanism for choosing one record.
