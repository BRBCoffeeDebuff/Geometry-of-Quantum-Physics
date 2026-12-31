# 29M · The sharp guessing curve on a clock

[Reader's guide](arrival.md) · [Prior work and design](arrival-protocol.md) · [Implementation](arrival.py)

The measured contrast of adjacent arrivals restricts the sharpness of any separate time record. The proof below allows the observer to have an arbitrarily large auxiliary system and to optimize the measurement. The input choice is secret. All preparations encounter the same fixed linear quantum channel.

## 1. A vector estimate, without symmetry

Start with the [intensity-preserving case](overlap-proof.md). For $j=0,\ldots,n-1$, $n\ge2$, the returning wave is in slot j while its environment has conditional unit vector $v_j$. Include any purification with the environment to bound the information available to an observer with less access. The probability of guessing the uniform input j correctly with a POVM $\{M_j\}$ is

$$
P=\frac1n\sum_j\|M_j^{1/2}v_j\|^2,\qquad M_j\ge0,\quad\sum_j M_j=I.
$$

The derivation actually needs only $\sum_j\|v_j\|^2=n$. Define

$$
e=\frac1{4n}\sum_j\|v_j-v_{j+1}\|^2,\qquad
c_m=\frac1n\sum_j e^{-2\pi imj/n}v_j,\qquad
q_m=\|c_m\|^2,\qquad d_m=\sin^2(\pi m/n).
$$

Indices wrap at n. Parseval gives $\sum q_m=1$ and $\sum d_m q_m=e$. Regard the guessed components as a single vector in the direct sum over j. The triangle inequality applied after Fourier inversion gives

$$
\sqrt{nP}
\le \sum_m\sqrt{\sum_j\|M_j^{1/2}c_m\|^2}
=\sum_m\sqrt{q_m}.
$$

The phases disappear inside each norm. The standard alternative is [Tomamichel and Renner, Theorem 1](arrival-protocol.md), applied to $n^{-1/2}\sum_j|j\rangle v_j$ in the time and Fourier bases with no second memory. The conditional min-entropy is $-\log P_{\rm opt}$ and the Fourier max-entropy is $2\log\sum_m\sqrt{q_m}$. This is the same bound.

For any $x>0$ apply Cauchy–Schwarz with weights $x+d_m$ to obtain

$$
P\le B_n(e)=\inf_{x>0}\frac{x+e}{n}\sum_{m=0}^{n-1}\frac1{x+d_m}.
$$

Here e may be an upper bound on the error. The envelope of these increasing affine functions is increasing in the weak sense and concave. At zero its value is $1/n$. At or above $1/2$ it is 1, using the uniform spectrum with mean $1/2$ and the limit $x\to\infty$. We make the sharp claim for an **error budget**, without asserting that every exact error above $1/2$ permits perfect guesses.

For $0<e<1/2$ choose $q_m\propto(x+d_m)^{-2}$ and solve $\sum d_m q_m=e$. This mean increases continuously from 0 to $1/2$ as x grows. Its derivative is the covariance of d with $-2/(x+d)$, strictly positive for this nonconstant spectrum. Thus exactly one x works. It saturates Cauchy–Schwarz. To saturate the first inequality too, use

$$
v_j=\sum_m\sqrt{q_m}\,e^{2\pi imj/n}|m\rangle,\qquad
f_j=n^{-1/2}\sum_m e^{2\pi imj/n}|m\rangle,\qquad M_j=|f_j\rangle\langle f_j|.
$$

These are unit markers, and every right guess has amplitude $\sum_m\sqrt{q_m/n}$. The input isometry $|j\rangle\mapsto |j\rangle v_j$ exists since its outputs are orthogonal, regardless of marker overlap. The construction uses standard symmetric state discrimination [Eldar and Forney, Theorem 4](arrival-protocol.md). Symmetry is used for attainment alone.

**Limits.** For two bins the ceiling is $1/2+\sqrt{e(1-e)}$ up to $e=1/2$, the ordinary binary tradeoff. At fixed interior e and large n, the average reciprocal converges to $1/\sqrt{x(x+1)}$ by integration, substituting the tangent of the angle on each half-period. The limiting optimum $x=e/(1-2e)$ gives $2\sqrt{e(1-e)}$. The finite roots converge by bracketing the monotone means on either side of the limiting root, where the Riemann sums converge. This is [Ilyin et al., Theorem 2.1](arrival-protocol.md) with first-difference energy $4e$. At zero error a finite clock always retains the chance probability.

## 2. Loss and mixing without throwing away trials

Take any isometry from the input into the retained output and an auxiliary system E,

$$
V|i\rangle=\sum_a|a\rangle |u_{ai}\rangle,\qquad v_i=u_{ii}.
$$

The retained basis includes every named bin and other orthogonal modes, including a possible vacuum. The observer receives E alone. The probability of successful identification is

$$
P=\frac1n\sum_{ia}\langle u_{ai}|M_i|u_{ai}\rangle.
$$

Let $R=\sum_i\|v_i\|^2/n$ be the mean survival in the correct named bin. It can be measured with separate single-bin probes. The observer can get at most $1-R$ from all unmatched components. No feedback carrying the analyzer result to E is permitted.

On edge $(i,j=i+1)$ send $(|i\rangle+z|j\rangle)/\sqrt2$. The measured bright and dark amplitudes in E are

$$
\frac{u_{ii}+z u_{ij}\ \pm\ \bar z u_{ji}\ \pm\ u_{jj}}{2}.
$$

The mean bright probability minus dark probability over four equally frequent quarter-turn phases is $\operatorname{Re}\langle v_i|v_j\rangle$. Terms linear and quadratic in z average to zero. Let $\gamma$ be this contrast averaged over edges. Giving an out-of-pair result half an error yields the **unconditional** score $e=(1-\gamma)/2$. Thus $|\gamma|\le R$. For $R>0$, the vectors $v_i/\sqrt R$ have average squared norm one and difference budget $(1-\gamma/R)/2$. The first result now gives

$$
P\le 1-R+R B_n\left(\frac{1-\gamma/R}{2}\right)
\le B_n\left(\frac{1-\gamma}{2}\right).
$$

The last inequality is concavity with $B_n(1/2)=1$. At $R=0$ use the trivial ceiling one. For $\gamma\in[0,R]$ the first inequality is tight. Use the extremal channel with weight R and otherwise replace the output by vacuum and an orthogonal auxiliary record of i. An orthogonal flag separates those parts of E. The second ceiling without measuring R is attained at $R=1$. Consequently adding loss or misrouting to the admissible models does not raise the optimum at fixed unconditional error.

This is a statement about the statistics of a channel. It requires no hidden actual path on a superposition trial. A deterministic phase $(-1)^j\arcsin\sqrt{.01}$ on even n leaves the observer a common ray. Every neighboring pair has error .01. The optimal guessing probability is $1/n$. Thus a reduction in interference is compatible with zero information about j.

**Failed assumptions.** Copying an X-basis result of a two-level input into a register and retaining its eigenstate gives perfect contrast on the two real signs only. The four-phase contrast is .5. The two-sign statistic cannot directly recover the inner product above. This control alone does not disprove all alternative two-sign bounds. Changing devices between single-bin and pair inputs defeats the inference completely. The device can copy every single-bin label while preserving all pair states in the other setting. Extraneous time tags that encode which preparation was used must be excluded. [Failure table](arrival-failures.csv).

## 3. Why a single shortest direction misses the optimum

Measure the symmetric markers in the Fourier basis. For a displacement of j bins the amplitude pattern X is the unitary Fourier transform of $\sqrt{q_m}$. Let S be the one-bin shift and $L=(2I-S-S^\dagger)/4$. Its eigenvalues are $d_m$. Therefore $(xI+L)X$ is a multiple of the delta at zero. Away from zero,

$$
X_{j+1}+X_{j-1}=(2+4x)X_j .
$$

For $x>0$ the smaller characteristic root is $r=1+2x-2\sqrt{x(1+x)}$. It lies between zero and one. The other root is reciprocal. The even periodic solution with positive central value is

$$
X_j\propto r^j+r^{n-j},\quad 0\le j<n .
$$

This equivalent form of the [discrete-circle Green function](https://doi.org/10.1016/j.jmaa.2024.128454) follows directly from the recurrence and normalization. Compare [Jorgenson et al., Prop. 7, Eq. (35)](https://arxiv.org/abs/2305.00202) at zero twist and $s=2x$. More windings give the same normalized shape since they add a common geometric factor.

Test $\widetilde X_j\propto a^{\min(j,n-j)}$ at the same squared difference cost, allowing its own decay a. This also defines a physical marker family by cyclic shifts of the normalized positive vector. No alternative readout can improve its central success probability. In fact, applying $(1+a^2)I-a(S+S^\dagger)$ to the unnormalized pattern gives $1-a^2$ at zero, and for even $n=2k$ gives $-(1-a^2)a^k$ at k. For odd $n=2k+1$ it gives $-(1-a)a^{k+1}$ at both k and $k+1$. All other entries vanish. For $0<a<1$ the central term exceeds the combined magnitudes of the others. The Fourier transform is real positive, since the operator multiplier is strictly positive. The same triangle inequality in §1 is therefore saturated by reading the shifted coordinate directly.

For $n\ge4$ the magnitudes at distances 0, 1 and 2 in the optimum fail the geometric progression test. Their unnormalized difference $X_0X_2-X_1^2$ is $r^{n-2}(1-r^2)^2>0$. Thus the shorter-direction exponential cannot attain equality in the interior. For n = 3 only two distances occur and the fitted profile can coincide. The [numerical fits](arrival-distance.csv) match the same error, with one decay parameter in each model. Tiny negative gaps at roundoff are zero within tolerance. This excludes a specific profile, not all rules that use a distance. One can even write the optimum as a hyperbolic cosine of a function of the shorter distance. The inference is about the shape, not a travel mechanism.

## 4. Rejection rule and numerical audit

At 32 slots the root $B_{32}(e_*)=1/2$ is $e_*=.06698729140174$. Under the null of at least half correct, the measured error probability is at least $e_*-.002$. Under the design case it is at most .012. Direct binomial lower tails at 5 out of 198 give [size .0098266 and power .9666794](arrival-cost.csv). This assumes independent fixed probabilities, randomized phase and edge settings, and fair independent coding outside the analyzed subspace. The bias budget covers all deviations from the ideal mean on the actual stream. The rule is preassigned to one comparison. It does not certify a particular guess rate on a particular shot. For a general upper confidence bound use an upper binomial limit for the error rate plus the calibration allowance, capped at one, then apply the increasing $B_n$.

The [20,000 synthetic batches](arrival-trials.csv) per setting give .0102 rejection at the worst null and .9677 at the worst alternative. Their Monte Carlo standard errors are approximately .00070 and .00125. Exact binomial tails set the test, regardless of those fluctuations.

The [solver](arrival.py) works as follows.

1. Solve the monotone multiplier equation. Construct actual vectors and measurement matrices. Propagate single and paired inputs through the isometry using all four phases. Form the discrimination dual $Y=\sum_j |v_j\rangle\langle v_j|M_j/n$. The [data](arrival-data.csv) check that Y is Hermitian, $Y\ge|v_i\rangle\langle v_i|/n$ for each i, and its trace equals the claimed success. Any such trace bounds every POVM by summing the operator inequalities against its elements.
2. Use a separate [position-space constrained optimizer](arrival-position.csv) maximizing the central amplitude at fixed norm and bounded difference energy. One SLSQP call at $n=3,e=.49$ returned a non-success status. Its squared-amplitude discrepancy was $2.56\,10^{-10}$ and its norm constraint was off by $2.61\,10^{-10}$. The table keeps this row. The analytic result and the matrix certificate do not depend on SLSQP convergence.
3. Compare 200 [asymmetric and mixing checks](arrival-random.csv) using explicit candidate measurements, plus loss, analytic limits and wrong-model controls. A nonoptimal measurement can stress a bound but cannot establish it. At $R=.8$ and zero surviving error, subtraction of nearly equal numbers first produced a spurious $3.51\,10^{-8}$ disagreement. The solver now measures squared differences and outside-mode norms directly. It treats errors below $10^{-29}$ as zero at the tested sizes. The near-zero sensitivity is physical for the inverse problem and should be included in a confidence interval. No oscillatory time integration or grid sampling is involved.

Run with seeds 2912131 and 2912132. Algebra tolerance $10^{-8}$, root tolerance $10^{-14}$. See [replay](README.md). All rates are dimensionless. No energy, laboratory delay or action scale has been inferred.
