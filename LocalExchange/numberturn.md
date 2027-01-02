# 85Q · One turn suffices on the photon ladder

[Index](README.md) · [Prior work and test design](numberturn-protocol.md) · [Program](numberturn.py) · [Data](numberturn-data.csv) · [Controls](numberturn-controls.csv) · [Trials](numberturn-trials.csv) · [Replay](README.md#replay)

An early detector can answer yes with three different probabilities using one pointer. Suppose each extra photon simply makes the pointer turn faster. Is that enough?

**A full turn of available phase spread is exactly sufficient** for the idealized early test, if the coupling axis can vary freely in time. Any smaller spread fails for an exact response on the entire ladder. A finite sequence of constant-axis pushes can reproduce an arbitrarily long initial list but always comes back near the starting response at some higher occupations. The distinction is experimentally large on a suitable input.

![The first repeated response occurs at six and twelve photons. The error on an ordinary thermal test can be tiny.](numberturn.png)

For example, the eleven-push instrument says yes with probability .16775 on vacuum, .44625 on one photon and 1 for every count from two through eleven. On **twelve** it says yes with probability .16775 again. In the [85N](softalarm.md) experiment the early contrast still rounds to .096 and the late one to .384566. These averages scarcely see that failure.

## Exact question and cost

With the early mode stored and occupation conserved, let a finite-dimensional probe evolve for each early photon number $j$ by

$$
 i\dot U_j(t)=[H_0(t)+jB(t)]U_j(t),\quad U_j(0)=I,\qquad
 W=\int[\lambda_{\max}(B)-\lambda_{\min}(B)]\,dt .
$$

Hermitian coefficients are integrable. The probe preparation and binary test are independent of $j$. There is no intermediate occupation record. Units are radians per second for the generators and radians per extra photon for $W$. Spectral width counts relative phase. Common scalar shifts drop out of the probabilities. Work, precision and switching costs are separate.

For **any** prescribed $0\le e_j\le1$ there is a two-state probe with measurable bounded $B$ and $W\le2\pi$ giving early yes probabilities $e_j$ at every nonnegative integer. If the probabilities are eventually 1 but some are below 1, $W\ge2\pi$ is necessary even for any finite probe. Complement the bit for an eventual zero. This includes every exact maximizing diagonal profile of [85P](saturation.md) in its interval. The theorem concerns probabilities. It permits a known occupation-dependent phase in each branch. With the retained mode this can be absorbed into the unrestricted later test, since each branch acts as a diagonal matrix with the prescribed magnitudes. Extra restrictions on late processing could change performance.

## Why the lower bound counts a whole turn

Subtract the scalar spectral midpoint of $B$ as in [38O](../OpticalStates/pulses-proof.md). At complex occupation $z$ the propagator is entire by its iterated integral series. Differentiating its squared norm on a vector gives

$$
 \|U_z\|\le\exp(W|\operatorname{Im}z|/2).
$$

For a probe initially in $\rho$ with no effect $F$, take an entry of $F^{1/2}U_z\rho^{1/2}$. The sum of squared entry magnitudes on real inputs is the no probability. Every entry vanishes at all integers from some $J$ on. Translate by $J$ and apply [Carlson's theorem](numberturn-protocol.md) to each entry. For $W<2\pi$ each has exponential type strictly below $\pi$, hence vanishes identically, contradicting a nonzero no probability. Applying the theorem directly to probabilities would lose a factor of two. The prior continuous-quadrature Gaussian obstruction uses an open interval and does not settle this discrete question.

## How to attain the bound

First choose $M\ge2$. Put $z=\exp(2\pi i u/M)$ and $\omega=\exp(2\pi i/M)$. Spread a pointer over $M$ equally weighted phase samples. A Fourier transform gives bin amplitudes

$$
 D_k(z)=M^{-1}\sum_{\ell=0}^{M-1}(z\omega^{-k})^\ell .
$$

By unitarity $\sum_k|D_k|^2=1$. At integer input $u$ all weight lands in bin $u\bmod M$. So $p(z)=\sum_{k=0}^{M-1}e_k|D_k(z)|^2$ is between zero and one everywhere on the circle and interpolates the required first $M$ responses.

**Compress to one qubit.** By the [known finite synthesis theorem](numberturn-protocol.md), factor $1-p,p$ as squared magnitudes of polynomials of degrees at most $M-1$. Stack the two polynomials into a unit vector on the circle. To see the construction directly, the constant and leading coefficient vectors are orthogonal by the highest Fourier coefficient of its norm squared. Project onto the leading direction with $P$. Multiplying by $I-P+z^{-1}P$ lowers the degree with no negative power. Iterate, then reverse. This gives a unit initial vector and at most $M-1$ factors $I-P+zP$. Each is one push of duration $2\pi/M$ with $B=-P$, or equivalently $I/2-P$ up to scalar phase. Thus $W\le 2\pi(1-1/M)$.

**Take the limit without increasing dimension.** Pad by zero on $[0,2\pi]$ and center every push. Initial unit vectors have a convergent subsequence. The Hermitian controls with norm at most $1/2$ have a weak-star convergent subsequence in the same ball of $L^\infty$ since $L^1$ on this interval is separable. For each integer $j$, propagators are unitary and $j/2$-Lipschitz. Extract uniform convergence for all fixed $j$ by diagonal subsequences. In the integral equation, replacing the propagator by its uniform limit costs vanishing error, and integrating the control against this fixed limit on any subinterval passes to the weak-star limit. Hence a single admissible measurable control realizes the limiting evolutions. Every fixed integer is eventually in the first period. Its probability is exact. This argument gives existence with no finite switching or smoothness guarantee.

## Why finite pushes fail

For any finite product of fixed unitaries and $\exp(-ijB_k t_k)$ the amplitudes are finite sums of exponentials in $j$. Simultaneous approximation of all their phases gives unbounded integer shifts with all factors approaching the identity. For example, take a convergent subsequence of the phase vectors on the finite torus and subtract widely separated indices. Thus every response is a limit of responses arbitrarily far out. An eventually constant response must be constant throughout. This argument does not cover a noncommuting drive active throughout a push.

There is no contradiction with the limit construction. Each finite approximation has an order-one error far out, although each fixed input becomes correct. In the optical calculation the remaining early error is bounded by $.192\sum_{j\ge M}(4j-1)5^{-j}$. For the later contrast one can charge the entire unrestricted tail $\sum_{m\ge M}1.2288\,5^{-m}\sum_{k=m,m-2,\ldots>0}k$. Neither justifies dropping high-number trials.

## Reproduction and a small experiment

The [program](numberturn.py) factors the two responses, strips the projectors and directly propagates complex amplitudes. [Controls](numberturn-controls.csv) list the initial ray at step zero followed by the rank-one projectors. It independently evolves an $M$-bin pointer using an FFT, including 2,049 off-lattice grid positions per case. Across both targets the largest discrepancy was below $3\times10^{-13}$. Occupation-sector cutoffs 20 and 28 agreed within $2\times10^{-11}$ on both contrasts. A 1% error on the first push at period twelve changed the half-target response by up to .000346 in its first period. Grid checks are deterministic. The [replay](README.md#replay) includes the held-out five-probability example at one quarter. Printed agreement to thirteen digits can mask residual aliasing.

For a single discrimination test, preselect **period six** and independently prepare the early six-photon state. Thermal attenuation belongs upstream of the probe. Calibrate the actual occupation at its input, phase per photon, storage loss, nonlinear frequency shifts and bit errors independently. With total probability bias at most .05 the finite sequence predicts at most .21775 yes and the ideal grouping at least .95. With 64 independent trials, threshold .58, either wrong-side probability is below $6\times10^{-8}$ by Hoeffding under those bounds. Include missed readouts in the error budget. A low result rejects the ideal grouping for this device, a high result rejects the specified pulse train. Intermediate results can reject both with confidence intervals. No finite trial certifies the infinite ladder. This is an apparatus proposal.

A classical wave with two components and an externally supplied integer drives the same matrix calculation for power. Quantum mechanics gives the bit probabilities. The integer ladder, available phase rate, measurement and ability to keep the mode were all supplied. A turn of relative phase measures control strength here. **It does not derive $\hbar$ or explain why one answer becomes actual.**
