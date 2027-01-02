# 85R · Which switches can one fixed interaction make?

[Index](README.md) · [Prior work and test design](fixedaxis-protocol.md) · [Program](fixedaxis.py) · [Data](fixedaxis-data.csv) · [Drive](fixedaxis-drive.csv) · [Trials](fixedaxis-trials.csv) · [Replay](README.md#replay)

A fixed coupling between a photon store and a two-state pointer makes each extra photon change the resonance by the same amount. We have one full turn of relative phase to drive the pointer. Which lists of switching probabilities can one pulse produce?

**Precisely those whose sum is finite.** A drive of finite integrated squared strength can switch the pointer with certainty on vacuum and leave it still at every positive occupation. It can also implement [the optimal early response](saturation.md) by calling a switch **no**. In contrast, a half chance of switching at every occupation exceeds any finite budget in this model. A separate coin could answer that last question effortlessly. This is a restriction on a particular physical implementation.

![A finite drive for the two nonzero no probabilities and the rising cost of a flat response.](fixedaxis.png)

## The model and a testable bound

Set time in units of inverse angular detuning per extra photon. Initialize $(a,b)=(1,0)$, and for each nonnegative integer $j$ use the same complex drive $u$ on $[0,2\pi]$ with

$$
 \frac{d}{dt}\binom{a}{b}=
 \begin{pmatrix}0&-\bar u\\ u&ij\end{pmatrix}\binom{a}{b},\qquad
 p_j=|b(2\pi)|^2,\qquad E=\int_0^{2\pi}|u(t)|^2dt .
$$

The generator is skew-Hermitian. Only the second level shifts with $j$. We exclude instantaneous initial and final rotations, extra probe states, randomization and changes of measurement basis. Thus [85Q](numberturn.md)'s unconstrained-axis synthesis does not settle this question. With detuning $\chi>0$ the physical duration is $2\pi/\chi$ and $E=\int |u_{\rm phys}|^2dt_{\rm phys}/\chi$ for angular-frequency off-diagonal drive. This quantity does not measure the detector's deposited action.

Write $S=\sum_{j\ge0}p_j$. Every achievable profile satisfies $S\le2\pi E$. Conversely $S<\infty$ suffices. If every $p_j<1$, one can achieve

$$
 \frac{S}{2\pi}\le E \le \frac{1}{2\pi}\sum_{j\ge0}-\log(1-p_j) .
$$

The right sum then converges. For the rounded halfway design, $p=(.83225,.55375,0,\ldots)$, these numbers are .220589 and .412555, rounded. The numerical drive approaches .34176. No assertion of minimum cost is needed. These are unweighted sums over distinct calibrations. Thermal probabilities must not weight this inequality.

## Proof using ordinary rotations

For $M$ steps, $h=2\pi/M$, first idealize each interval by a transverse rotation
$$
 R_k=\begin{pmatrix}c_k&-\bar s_k\\s_k&c_k\end{pmatrix},\quad
 c_k=\cos\alpha_k,\quad s_k=e^{i\phi_k}\sin\alpha_k
$$
followed by a delay $\mathrm{diag}(1,z)$ with $z=e^{ijh}$. The two output amplitudes are polynomials. The first, $A$, has degree at most $M-1$ and constant term $\prod c_k$. The second is $zB$ with $\deg B\le M-1$. On the circle $|A|^2+|B|^2=1$. Write angle averages as $\langle\cdot\rangle$.

**Necessary.** Orthogonality on the $M$ roots, the log inequality and Jensen's formula give

$$
 \frac1M\sum_{j=0}^{M-1}|B(e^{ijh})|^2
 =\langle |B|^2\rangle\le\langle-\log |A|^2\rangle
 \le -2\sum_k\log|c_k|.
$$

Use $r_k=\int_{\text{cell }k}u$ as the complex rotation angle, $\alpha_k=|r_k|$, $\phi_k=\arg r_k$. Then $\max\alpha_k\le\sqrt{hE}$ and $\sum\alpha_k^2\le hE$. After multiplying by $M$ the right side is bounded by $2\pi E(1+o(1))$.

For fixed $j$ the split product converges to the physical evolution. Cell averages converge to $u$ in $L^1$ by continuous approximation and the evolution is Lipschitz in that norm by unitarity. Splitting the two constant generators on a cell costs at most $|j|h|r_k|$ by integrating the commutator twice. Summed cost is at most $|j|h\sqrt{2\pi E}$. Pass first to each fixed finite partial sum and then to the whole ladder. This avoids assuming uniform convergence in detuning.

**Sufficient.** Use [85Q's Fourier bins](numberturn.md) with weights $p_0,\ldots,p_{M-1}$ to make the transition function $P(z)=\sum p_k|D_k(z)|^2$. Choose $M$ large enough that some $p_k<1$. Factor $P=|B|^2$ and $1-P=|A|^2$ by Fejér–Riesz with $A(0)>0$ and no zeros in the open disk. Boundary zeros are allowed. The factors have degree at most $M-1$.

To implement them, take the constant coefficient vector of $(A,B)$ and rotate it back to the first axis by $R^\dagger$ of the above form with $c>0$. The second component now has zero constant term, so divide it by $z$. The first component loses its leading degree by orthogonality of the constant and leading coefficient vectors. Its new constant is positive. Recurse to a constant pair. Pad by initial idle steps if needed. This produces exactly $(A,zB)$, with at most $M$ rotations and delays. By the choice of roots Jensen's inequality for the factor is now equality. Therefore

$$
 \sum_k\alpha_k^2\le-2\sum_k\log c_k
 =\langle-\log(1-P)\rangle .
$$

If all samples are below one, convexity with weights $|D_k|^2$ and their circle averages $1/M$ give $M\langle-\log(1-P)\rangle\le\sum_{k<M}-\log(1-p_k)$.

**Unit samples.** The previous upper bound is useless at a certain flip. Let $K$ count all samples above $1/2$, finite because $S<\infty$. Use frequency coordinate $v$ of period $M>K$ with $z=e^{2\pi i v/M}$. On unit cells centered at a sample at most $1/2$ its bin amplitude has magnitude at least $2/\pi$, so $1-P\ge 2/\pi^2$. Here $-\log(1-P)\le(\pi^2/2)P$, and $\int P\,dv\le S$ over one period. On each of the at most $K$ remaining cells there is a sample at most $1/2$ within circular distance $K+1$. Its Dirichlet bin gives

$$
 1-P\ge\frac{\sin^2(\pi v)}{2\pi^2(K+1)^2}.
$$

The log singularities are integrable. Each bad cell costs at most $\log[8\pi^2(K+1)^2]$ using the integral of $\log|\sin(\pi v)|$. Thus $M\langle-\log(1-P)\rangle$ is bounded independently of $M$, including exact unit samples.

**Remove instantaneous rotations.** Apply each complex angle divided by $h$ throughout its cell with the detuning always on. The resulting $E_M=\sum\alpha_k^2/h$ is uniformly bounded. For every fixed $j$ the commutator bound above sends the difference from the exact interpolant to zero. Extract a weak $L^2$ subsequence of drives. For each fixed $j$ the propagators have a common continuity bound $|j|\Delta t+\sqrt{E_M\Delta t}$. Diagonal extraction gives uniform convergence in time on each integer. In the integral equation the uniform propagator error times the bounded drive integral vanishes. The remaining control integrals converge weakly against the fixed limiting propagators. This gives one ordinary drive with every prescribed probability and the stated bound by weak lower semicontinuity. The argument proves existence, without a bandwidth or peak bound on the drive.

## Numerical challenge

[The code](fixedaxis.py) uses two shifted Dirichlet amplitudes in relative quadrature after centering, so their squared magnitudes add. It computes the outer survival factor by Fourier expansion of the log, separately removing the known unit-circle zero for the certain flip. Halving the oversampling checks numerical factorization. It propagates both the split rotations and the simultaneous two-level exponentials, including their relative phase. The [256-interval drive](fixedaxis-drive.csv) uses $u$ in the displayed generator.

| Intervals | Largest error, occupations 0 to 12 | With drive 1% low |
|---:|---:|---:|
| 16 | .006676 | .014167 |
| 64 | .000418 | .008220 |
| 256 | .0000261 | .008220 |
| 1024 | .00000163 | .008220 |

These are the grouped no probabilities. The [data](fixedaxis-data.csv) also test a growing range and a certain vacuum flip. In the failed flat design a single increasingly narrow rotation fakes the first thirteen points within .000236 at 1,024 intervals while the squared drive reaches 100.53 and the error at occupation 1,024 is almost .5. Numerical agreement on any one range is insufficient. No random sampling enters the simulation.

## One way to reject this model

Independently bound the normalized squared drive from above by .35, calibrate the detuning, storage loss, initial state and readout, and prepare each occupation zero through five. With 4,096 independent runs per preparation, simultaneous one-sided 99% bounds subtract $\sqrt{\log(600)/8192}<.028$ per measured transition probability by Hoeffding. Allow a further .02 per setting for calibrated bias. Reject this fixed-axis model if the sum of the six lower bounds exceeds $2\pi(.35)=2.1991$ rounded. Six observed half probabilities would leave a lower sum above 2.71. Use a separate error allocation for stochastic calibration limits. Count missed events conservatively. This tests the preparation, coupling and measurement assumptions together. A different readout, even a rotated final basis, can evade it.

[Inverse scattering and pulse design](fixedaxis-protocol.md) already give the core spectral tools. The lattice criterion ties them to a simple measurable constraint for this detector. Two classical amplitudes with the same supplied detuning give the same power fractions. The quantum interpretation still supplies the integer input, the conversion to probabilities and the pointer record.
