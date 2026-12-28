# 31O · Minimum number of independent responses at the surface

[Reader's explanation](surface.md) · [Prior work and protocol](surface-protocol.md) · [Implementation](surface.py) · [Research record](README.md)

## 1. Fixed ray and an operational definition

Fix a free stationary unpolarized electron, one incident ray, one outgoing direction and the tree approximation. The incident energy in rest-energy units is $x$. Angles and kinematics are those of [31N](cone-proof.md). In both transverse planes order the axes perpendicular to the scattering plane first, then in the plane. Fix a common limiting plane at either endpoint. Put

$$
z=\cos\theta,\quad r=[1+x(1-z)]^{-1},\quad
h=\frac{x^2(1-z)^2}{4[1+x(1-z)]}.
$$

Remove the common positive differential cross-section factor $r_e^2 r^2$. This leaves a relative response, **not** a success probability. A finite detector requires integration or a separate scale. The zero-energy case denotes the limiting response.

A coherent polarization response is one complex $2\times2$ matrix $A$. When paths $j$ have mutually orthogonal unread labels, the measured operation is

$$
\mathcal E(\rho)=\sum_j A_j\rho A_j^\dagger,\qquad
J=\sum_j \mathrm{vec}(A_j)\mathrm{vec}(A_j)^\dagger ,
$$

where vectorization lists entries in row order, output index first. Here $J$ denotes a Choi matrix, unrelated to the real quarter-turn of earlier notes. A pure input $u$ and analyzed output $v$ give $\mathrm{tr}[J(vv^\dagger\otimes(uu^\dagger)^T)]$. The same formula applies to a classical coherency matrix and averaged intensities. Quantum probabilities with an external reference require a physical quantum operation. We do not infer them from classical intensities.

Each term contributes rank one or zero. Conversely diagonalizing a positive matrix and reshaping its eigenvectors weighted by square roots of eigenvalues constructs that many responses. Thus the least number of mutually incoherent complex amplitudes is the **rank** of $J$ when all its entries are known. For partial data, minimize over all compatible positive matrices. This is the standard optical decomposition and Kraus rank correspondence. A mixed initial environment or correlated classical randomness changes what physical system size the count represents.

## 2. Four for full information

In this convention the established electron operation has the real matrix

$$
J=\begin{pmatrix}
1+h&0&0&z(1+h)\\
0&h&-zh&0\\
0&-zh&h&0\\
z(1+h)&0&0&z^2+h
\end{pmatrix}.
$$

One way to obtain the entries is to apply the [Fano transfer matrix, Eq. (3.2)](https://arxiv.org/pdf/2210.14669) to intensity, axis difference, real coherence and imaginary coherence. For input $\rho$ the diagonal outputs are $\rho_{00}+h\,\mathrm{tr}\rho$ and $z^2\rho_{11}+h\,\mathrm{tr}\rho$. The off-diagonal is $z(1+h)\rho_{01}-zh\rho_{10}$. For real inputs this recovers the previous calculation. The coefficient on the imaginary part is $z(1+2h)$, which was invisible to the previous real measurements. The signs depend on the handedness convention for the transverse basis. The [2026 instrument calculation](https://arxiv.org/pdf/2611.09738), Eqs. (23)–(35), gives the full map in another basis. Here the two blocks simplify the minimum-count question.

For $x>0$ and $-1<z<1$, the blocks on indices $(1,4)$ and $(2,3)$ in one-based notation have determinants $h(1+h)(1-z^2)$ and $h^2(1-z^2)$. Both are positive with positive trace. Thus four amplitudes are necessary and sufficient. The smaller eigenvalue of the second block is $h(1-|z|)$. Subtract it from the diagonal of the first block. Both diagonal entries remain nonnegative and the determinant becomes $h|z|(1-|z|)^2$. Hence

$$
\lambda_{\min}(J)=h(1-|z|).
$$

Near forward scattering this decays as $x^2\theta^6/32$ for fixed $x$. Exact rank is a poor guide to the precision required there. At $z=-1$, $h>0$ both blocks have rank one, for total rank two. At $z=1$ or $x=0$ only the ordinary transverse projection remains, of rank one as an operation even if its Jones matrix is invertible. Real rotations of either transverse basis preserve these counts. Averaging over unresolved directions with nonnegative weights can produce rank four even from simpler responses that vary across the bin. The result then describes the pooled operation.

## 3. Two for exclusively linear settings

A linear preparation and a linear analyzer use real vectors up to overall phases. They determine the real biquadratic polynomial on product vectors. Let $G$ be the real part of a positive Choi matrix consistent with these readings. It is real positive semidefinite. Matching all polynomial coefficients fixes the four diagonal entries to those above and sets the four single-index off-diagonal pairs to zero. Only the two remaining off-diagonal entries are confounded, since both multiply $2v_0 v_1 u_0 u_1$. Thus $G_{14}=t$ and $G_{23}=z-t$.

One complex amplitude would give $G=aa^T+bb^T$ from its real and imaginary parts. This has rank at most two. With $h>0$ both real blocks have positive trace, so both would have to have zero determinant. This requires simultaneously

$$
|t|=\sqrt{(1+h)(z^2+h)},\qquad |z-t|=h .
$$

But $(1+h)(z^2+h)-(|z|+h)^2=h(1-|z|)^2>0$ in the interior. This contradicts the triangle inequality. No single complex coherent response can fit the linear data there.

Two suffice. Starting with $G=J$, in each real block $\begin{pmatrix}a&b\\b&c\end{pmatrix}$ replace the upper right entry with $b+i\sqrt{ac-b^2}$ and the lower left with its conjugate. This positive block now has rank one and the same real part. This is a direct block version of the [two-component completion](https://arxiv.org/pdf/2510.06305) in Eqs. (10)–(12). At backscatter the two real blocks already have rank one. Write their lifted contributions as $aa^T,bb^T$ and take the single vector $a+ib$. The linear readings stay unchanged. That last completion is allowed to break mirror symmetry in unmeasured components. Imposing a microscopic symmetry as extra information can restrict completions.

| Regime | Minimum for all linear pairs | Minimum for complete polarization |
|---|---:|---:|
| Forward or zero-recoil limit at fixed angle | 1 | 1 |
| Interior angle, positive energy | 2 | 4 |
| Exact backscatter, positive energy | 1 | 2 |

The rank-two construction even keeps the same circular-to-circular transmission, since its change is imaginary antisymmetric within the blocks while the corresponding products there are real. Mixed linear and circular probes expose it. For $x=1$ at 90° with the .20 throughput below, input at 45° and the circular analyzer $(1,i)/\sqrt2$ give **.075** for the target and **.025** for this completion. This one comparison separates the named alternatives. It cannot certify rank four against every alternative.

## 4. What every polarization measurement still misses

With a small fixed positive scale, the operation has $\sum A_j^\dagger A_j\le I$. Stack the $A_j$ and add a failure path $F=(I-\sum A_j^\dagger A_j)^{1/2}$. The resulting two columns are orthonormal. Extend to a unitary by completing the basis. This passive network with unused inputs in vacuum implements the same single-photon success operation after the path is forgotten. For an inaccessible failure output and an explicit failure flag, the residual state of any reference on failure depends only on $F^\dagger F$. The device matches that too. The construction conserves total probability across all paths. The optical emulator tests polarization and throughput only. It does not reproduce a target recoil, a frequency change or the target's energy balance.

For a normalized maximally entangled input and retained partner, the unnormalized successful joint state is $J/2$ in our convention, including any chosen throughput. For an arbitrary reference, equality follows by applying the map to every polarization matrix unit. Consequently the specified boundary access cannot identify the internal spin, even with an entangled reference. Access to recoil, the environment, joint coherences between separate rays or the output on failure would change the experiment. The equivalent network already uses quantum input and output rules. A purely random classical Jones model justifies only the coherency predictions.

## 5. Missing one independent probability

Consider a successful branch on polarization with unknown loss and $J>0$, $\mathrm{tr}J\le1$, in unnormalized Choi units. This is a sufficient weak-throughput condition. Any positive matrix with trace at most one has output partial trace bounded by the identity and so represents a possible success branch. Trace at most one is stronger than general trace nonincrease. Count only independent **linear** readings of this branch. If a failure counter or calibrated flux supplies another constraint, include it in the list. The model class here allows arbitrary polarization responses.

With fewer than 16 independent real functionals on Hermitian $4\times4$ matrices, there is an invisible nonzero Hermitian $H$. Choose its sign so $\mathrm{tr}H\le0$. Then $H$ has a negative eigenvalue. Set

$$
m=\lambda_{\min}(J^{-1/2}HJ^{-1/2})<0,\qquad K=J-H/m .
$$

By congruence $K\ge0$ with a zero eigenvalue. Its trace is no larger, and it agrees with $J$ on every reading. Consequently an incomplete linear record cannot certify rank four here. This is the interior-state argument of [Carmeli et al., Proposition 3.3](https://arxiv.org/pdf/1611.04388) adapted to a weak unnormalized operation. It concerns independent scalar constraints, not a count of settings or photons. A single many-outcome instrument can give several constraints. Known normalization, a trusted symmetry, a restricted model class or joint operations nonlinear in the tested map change the count.

**Removing one probability at a time.** Use outputs and inputs from the four projectors $P_0,P_1,P_+,P_R$ onto $|0\rangle,|1\rangle,(|0\rangle+|1\rangle)/\sqrt2,(|0\rangle+i|1\rangle)/\sqrt2$. Let $X,Y,Z$ denote Pauli matrices in this order of axes. A trace-dual basis is

$$
D_0=(I+Z-X-Y)/2,\quad D_1=(I-Z-X-Y)/2,\quad D_+=X,\quad D_R=Y .
$$

If $p_{ab}$ is the transmission probability to output $a$ under input $b$, then $J=\sum_{ab}p_{ab}D_a\otimes D_b^T$. For each missing reading use that signed dual tensor as $H$. At $x=1,\theta=90^\circ$, scale .20, the target is $\mathrm{diag}(.225,.025,.025,.025)$. All [16 alternatives](surface-remove.csv) had rank three with maximum residual below $7\times10^{-17}$ in the 15 retained readings. Dropping the circular-to-circular reading, for example, allows .10 there instead of .075 while preserving the other 15.

## 6. Precision and simulations

An engineered **single-photon polarization emulator** provides a calibrated launch, preparation, hidden path network, photon counter after one analyzer, and an independent trial clock. For a specified input and analyzer count the fraction of launches transmitted. The other outcome includes rejection, no arrival and losses. Record vetoes and monitor source, loss and backgrounds separately. An artificial branch with the .20 scale is feasible in the ideal matrix description because its largest success probability is .25. It is not the cross section or expected throughput of a physical Compton sample.

For the 16 unconditional fractions at 30 million independent launches per pair, write $\hat J$ for raw linear inversion. Hoeffding and a union bound give

$$
\Pr(\max|\hat p-\mathbb E\hat p|>.0004)
\le32\exp[-2(30\,000\,000)(.0004)^2]<.00217 .
$$

Allow a further .0001 total systematic bias per probability. On the simultaneous event,

$$
\|\hat J-J\|_{\rm op}\le.0005\left(\sum_a\|D_a\|_{\rm op}\right)^2
=.0005(3+\sqrt3)^2<.01120 .
$$

The smallest eigenvalue changes by at most that much. Reject rank at most three when $\lambda_{\min}(\hat J)>.012$. The target has .025, enough margin on both sides. Conditional on calibration, size and miss are each below .00217. This is a conservative plan costing 480 million scheduled attempts. The lower-exposure run checks sampling only. The preceding bound is the only predeclared inferential test.

Independent source characterization must bound multiphoton and vacuum error, and independent polarization standards must bound both preparation and analyzer drift. Use calibrated through-path, blocked and time-shifted gates to check flux, timing, dark counts and recovery, and randomize settings throughout the run. Any fixed known inefficiency must be included in the target operation or explicitly corrected with an error budget. The .0001 allowance covers the total residual in probabilities, not one allowance per defect. No such calibration was performed. A joint failure allowance under .0078 on those bounds would still leave size below .01. Correlated memory, changing devices or hidden input labels require another analysis. A failure to reject with the promised sensitivity would challenge the specified scaled operation. It could not prove a particular smaller rank.

**Replay.** Follow the [environment instructions](README.md#replay) and run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B Retention/surface.py
MPLBACKEND=Agg python3 -B Retention/surface_plot.py
~~~

[Resolved rays](surface-data.csv) compare the full transfer matrix against the spin calculation of [31N](cone.py), with zero energy tested by its analytic limit. The unitary extension acts numerically on one member of a Bell pair. Errors in these identities were below $10^{-9}$ including the held-out energy and angles. No time or angular integration enters the resolved-ray calculation. Tiny negative eigenvalues near zero are rounding. The proof supplies the endpoint ranks.

[Probe probabilities](surface-probes.csv), [design](surface-design.csv), [counts and 99% simultaneous ranges](surface-count.csv), [inversions](surface-test.csv). Seeds 3115001–2, exact binomial ranges with .01 allocated across 64 simulated cells. The full run gave .024872 for the electron emulator and −.000084 for the linear-only completion. The small negative estimate is possible in raw noisy inversion. No positivity correction or data selection was applied. No real quantum hardware or target has been measured.
