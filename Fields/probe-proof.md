# 26K · Resolving the origin of an integer spectrum with one spin

[Physical picture](probe.md) · [Literature and prior commitments](probe-protocol.md) · [Scripts and data](README.md)

A periodic interrogation can tell whether a hand is pointing north. It cannot tell how many full turns the hand made. A continuous interaction can sample every intermediate direction. The nontrivial question is whether those samples can be weighted to make the **exact two-level evolution** cancel at every occupied level, even when the resonant transition is complete.

## 1. Statement and units

Write $n$ for the calibrated oscillator excitation number and $\chi>0$ for the angular probe detuning per excitation. Use time $t$ in units $1/\chi$, a rotating frame with the known free oscillator rotation removed and dimensionless transverse drive $u$. The probe starts in $g$. On a block of real detuning $x$ the evolution is

$$
i\frac{d}{dt}\binom{a}{b}
=\begin{pmatrix}0&-i\overline u\\iu&x\end{pmatrix}\binom{a}{b},
\qquad (a(0),b(0))=(1,0).
$$

The physical Hamiltonian in this frame is $\hbar\chi$ times this matrix. Denote endpoint amplitudes by $a(x),b(x)$. The physical input has $x=n$. Declare excited probe $e$ to mean empty oscillator. A correct probability test requires $|b(0)|=1$, $b(n)=0$ for every positive integer. It is diagonal on oscillator number. This linear dependence on number for the entire ladder is an idealization, especially in a real dispersive device. The drive is prescribed independently of the unknown input. We allow endpoint jumps but no impulsive rotations for the simultaneous drive theorem.

**Conditional result.**

1. No finite list of fixed rotations separated by dispersive waits solves this unrestricted test. In the simultaneous model even complex integrable drives require $T\ge2\pi$.
2. At $T=2\pi$ a symmetric **real positive Lipschitz** drive on the closed interval exists. It has area $\pi/2$, endpoint height $1/(2\pi)$, and
   $$ b(x)=e^{-i\pi x}\frac{\sin\pi x}{\pi x}. $$
   Its squared drive integral is minimal at this duration among real drives accomplishing the test, and equals
   $$ {\cal E}=\frac{1}{2\pi}\int_{\mathbb R}-\log\left(1-\left|\frac{\sin\pi x}{\pi x}\right|^2\right)\,dx
   \simeq 0.40605475 . $$
   This is normalized control fluence, not oscillator action or thermodynamic work. The time is $2\pi/\chi$ in seconds. No minimum fluence claim for a general complex drive.
3. Correct outcome probabilities do not imply a projection with unchanged occupied coherences. For any nonzero absolutely continuous drive with integrable derivative on the gate, the large-$n$ ground amplitude carries a phase of order $1/n$. A second register and coherent reversal suffice to remove it in the ideal model. A unitary recording operation alone still produces no unique random outcome.

The [screen](probe-protocol.md) distinguishes this result from modular readout, the earlier vacuum passage scheme and the strict-amplitude hypotheses in two compact-support theorems. The proof below is self-contained up to standard Fourier, polynomial factorization and compactness results. It makes no priority claim.

## 2. Lower bounds from the clock

**Separate rotations and waits.** On a finite sequence with wait times $t_j$, the probe unitary depends continuously on the finite vector $(e^{-int_j})_j$. Some unbounded sequence of positive integers makes this vector approach $(1,\ldots,1)$. For example, subdivide the torus into equal small boxes, compare more powers than boxes and take the difference of two nearby exponents. Either the differences grow without bound as the boxes shrink or some fixed difference gives an exact return and so do all its multiples. Hence if the vacuum flips, the supremum false-vacuum probability over occupied levels is one. The same argument works with finite coherent memory and a finite number of fixed phase interrogations. It says nothing about a continuously driven spin, nor does it rule out success on a specified finite ladder.

**Simultaneous drive.** Expand in transitions between the two levels, keeping free detuning evolution exact. Each path ending in $e$ contributes $e^{-ixs}$ where $s$ is the total time it spent in $e$, between 0 and $T$. Ordered integrals at order $j$ have total variation bounded by $\|u\|_1^j/j!$. Pushing them forward to $s$ gives a finite complex measure $\mu$ on $[0,T]$ such that
$$ b(x)=\int e^{-ixs}\,d\mu(s). $$
In fact the terms for $b$ are absolutely continuous since they include at least one transition time and $s$ depends linearly with slope of magnitude one on that time. No weak-drive approximation was made.

If $T<2\pi$ the arc $e^{is}$ omits a nonempty interval. The Cauchy integral $F(z)=\int(1-ze^{-is})^{-1}d\mu(s)$ equals the nonzero constant $b(0)$ for $|z|<1$ by the required zeros. Its domain off the arc is connected. This contradicts $F(\infty)=0$. This proof uses positive occupations only. At $T=2\pi$ and for real $u$, conjugation gives $b(-x)=\overline{b(x)}$. All nonconstant integer Fourier coefficients of $\mu$ then vanish. Uniqueness of Fourier coefficients on the circle gives the constant density $b(0)/(2\pi)$, with no endpoint atoms. Reversing drive sign if needed yields the stated sinc response. A constant drive with the correct area need not have this nonlinear response.

## 3. Building the pulse without assuming inversion at a spectral singularity

Let $m\ge2$, $h=2\pi/m$, $z=e^{-ixh}$. Start with a finite *instantaneous* sequence as a design device. Choose

$$
B(z)=\frac1m\sum_{j=0}^{m-1}z^j,\qquad |A(z)|^2=1-|B(z)|^2\quad (|z|=1).
$$

Use the real polynomial factor with $A(0)>0$ and no open-disk zeros, of degree $m-1$. Fejér–Riesz gives this choice and the boundary zero at 1 causes no difficulty. The sign of the nonconstant coefficients is useful. We give details since a singular reflection ratio $B/A$ is unnecessary.

Write $A(z)=\sum a_j z^j$ and $c_j=(m-j)/m^2$ for $0\le j<m$. Replace $|B|^2$ temporarily by $\lambda|B|^2$ for $0<\lambda<1$. The logarithm of $1-\lambda|B|^2$ has nonpositive Fourier coefficients, by expanding its logarithmic series and using the nonnegative autocorrelations. The analytic log of the factor takes half the constant and the full positive modes. Therefore the Taylor coefficients $d_k$ of its reciprocal are nonnegative. From $A=(1-\lambda |B|^2)/\overline A$ on the circle, for $j>0$,

$$
a_j=-\lambda\sum_{k=0}^{m-1-j}c_{j+k}d_k .
$$

The coefficients converge as $\lambda\uparrow1$ by integrability of the boundary logarithm and the analytic log formula at the origin. This gives the same finite identity at $\lambda=1$ and $a_j\le0$ for every $j>0$.

**Size and slope.** The quantities
$$
m\int_{-\pi}^{\pi}-\log(1-|B(e^{i\theta})|^2)\,d\theta
$$
stay bounded. Indeed put $\theta=2\pi x/m$ on $|x|\le m/2$. Then $|B|=|\sin\pi x|/(m|\sin(\pi x/m)|)\le1/(2|x|)$ for $|x|\ge1$. For $|x|\le1$, the denominator increases with $m\ge2$, so $|B|\le|\cos(\pi x/2)|$. These provide an integrable majorant, logarithmic at zero and quadratic in inverse distance at infinity. Consequently $a_0=1-O(1/m)$ and every nonconstant coefficient of $\log A$ is bounded in magnitude by $C/m$. Exponentiating the reciprocal log at $r=e^{-1/m}$ shows $\sum_{k=0}^{m}d_k\le e/A(r)=O(1)$. The finite identity for $a_j$ now gives

$$
|a_j|=O(1/m),\qquad |a_{j+1}-a_j|=O(1/m^2)\quad (j\ge1),
$$

including continuation by zero at the high end. The jump from $a_0$ to $a_1$ is excluded.

**Strip one rotation at a time.** Write $R_\theta$ for a real counterclockwise rotation. For the current polynomial pair $(A,B)$, set $\theta=\arctan(b_0/a_0)$, $c=\cos\theta$, $s=\sin\theta$, and replace it by

$$
\widetilde A=cA+sB,\qquad \widetilde B=(-sA+cB)/z .
$$

This is inversion of one chronological rotation preceded by a wait. With $d$ the common degree bound, the last coefficient of $\widetilde A$ vanishes by orthogonality of the first and last coefficient vectors for $d>0$. There is no pole in $\widetilde B$. The new constant of $\widetilde A$ is $\sqrt{a_0^2+b_0^2}$. After the last rotation one has $(1,0)$. Reversing the list therefore synthesizes $(A,B)$ exactly. Its instantaneous version has unit response at every multiple of $m$.

At each step $a_0$ increases or stays fixed and is at most one. All coefficients of $B$ stay nonnegative, and all positive-index coefficients of $A$ stay nonpositive. Indeed for $j>0$ unitarity gives
$$
a_0 a_j+b_0 b_j=-\sum_{k\ge1}(a_k a_{k+j}+b_k b_{k+j})\le0.
$$
This is precisely the required sign for the new $A$ coefficient. Each retained $b_j$ is strictly positive. At $z=1$ the pair begins at $(0,1)$, stays in the closed first quadrant under the inverse rotations, and ends at $(1,0)$. Hence $\sum\theta=\pi/2$ without any extra turns.

Each nonconstant $|a_j|$ can only decrease at its retained index. A retained $b_j$ moves one index left, multiplying by $c$ and adding at most $C s/m$. Since $\sum s\le\pi/2$, the $b_j$ stay $O(1/m)$. They are at least the initial $1/m$ times the product of previous cosines, which telescopes to at least the original $A(0)$. All $\theta$ are thus $O(1/m)$, with $\theta\ge\sin\theta\ge A(0)/m$ using the original factor.

The maximum of the internal first differences of $b_j$ and the first differences of $a_j$ for $j\ge1$ grows by at most $c+s$ per step. Only differences of retained entries are needed, and the $a_0$ jump is never used. The total factor is bounded by $e^{\pi/2}$. Thus consecutive stripped $b_0$ values differ by $O(1/m^2)$, since $\widetilde b_0=c b_1-s a_1$. The same order holds for consecutive $a_0$ values and hence consecutive angles. The list is symmetric. In fact reversing the sequence conjugates its transpose by $\operatorname{diag}(1,-1)$, retaining $A$ and replacing $B$ by the coefficient reversal $z^{m-1}B(1/z)=B$. The stripping angles in this range are unique.

## 4. Fill each time cell

Replace each instantaneous angle $\theta_j$ by a constant real drive $\theta_j/h$ during its whole cell, with the detuning always on. The preceding bounds give uniformly bounded heights and uniformly Lipschitz linear interpolants through their midpoints. Extend the first and last heights constantly to the edges. The piecewise constant drives differ from these interpolants by $O(1/m)$. Compactness therefore gives a uniformly convergent subsequence, with a positive symmetric Lipschitz limit $u$ of area $\pi/2$. The first and last height tend to $1/(2\pi)$ from the first stripping angle $\arctan(1/(m A(0)))$.

For fixed real $x$, the exact cell evolution differs from a rotation and one pure wait by at most $C |x|h|\theta_j|$ by the unitary product formula, or by integrating the commutator on the time triangle. The extra first wait acts on the ground state only. Summing bounds gives an error tending to zero. The instantaneous answer $B(e^{-ixh})$ tends to the stated integral of the constant density. Evolution is continuous in the drive's $L^1$ norm by variation of constants. The single limiting drive therefore gives the response for **every** real offset. We need no uniqueness of the limiting drive for this existence proof.

**Uniform control of escaping levels.** There is also an $O(1/m)$ bound on the largest false flip *amplitude* over all positive integers for the spread drives. This assertion concerns the whole sequence.

* For $n\ge m/2$, use $b(T)=\int_0^T e^{-in(T-t)}u(t)a(t)dt$. The spread drives have uniformly bounded variation by the consecutive-angle estimate, and $a(t)$ has variation at most $\int|u|$. Integration by parts gives $|b(T)|\le C/n$ uniformly.
* For $1\le n<m/2$ move to the interaction picture of $\operatorname{diag}(0,n)$. On each cell the integrated generator is a rotation about the axis at the midpoint with angle $\lambda\theta_j$, where $\lambda=\sin(nh/2)/(nh/2)$. Replacing the cell by the exponential of that integral costs at most $C\theta_j^2$ by the ordered series. Total error is $O(1/m)$. With $\lambda=1$ the midpoint rotations yield zero flip by the polynomial construction. The half waits at both ends affect only phase.
* To bound the change with $\lambda$, differentiate the product of midpoint rotations. Each differentiated term has one generator with off-diagonals proportional to $\theta_j e^{\pm in(j+1/2)h}$ between two unitary partial products. The remaining matrix weights, including $\theta_j$, have maximum norm $O(1/m)$ and total variation $O(1/m)$. Indeed consecutive partial products differ by at most $|\theta_j|$ or $|\theta_{j+1}|$, and $\sum|\theta_{j+1}-\theta_j|=O(1/m)$. This holds for all $0\le\lambda\le1$. Summation by parts using the geometric sum bounds the product derivative by $C/(m|\sin(nh/2)|)\le C'/n$. Multiplying by $1-\lambda\le C(n/m)^2$ gives at most $C'/m$.

The probability bound is $O(m^{-2})$. No asymptotic equality or numerical prefactor for the supremum is inferred from the finite scans.

## 5. Fluence check at complete inversion

The discrete factor has $A(0)=\prod_j\cos\theta_j$. With the coefficient bounds and the majorant in §3,

$$
\begin{aligned}
\int_0^{2\pi} u_m(t)^2dt
&=-\frac{2}{h}\log A(0)+o(1)\\
&=\frac{1}{2\pi}\int_{-m/2}^{m/2}
-\log\!\left(1-|B(e^{-ixh})|^2\right)\,dx+o(1)
\ \longrightarrow\ {\cal E}.
\end{aligned}
$$

Uniform subsequence convergence transfers the equality to the constructed drive. The logarithmic singularity at $x=0$ is included.

For minimality, take any competing real $L^2$ drive at this duration. As a function of complex detuning $z$, $a(z)$ is analytic and bounded by one in the lower half-plane. A negative imaginary detuning damps the excited amplitude, and the squared spin norm has derivative $2\Im(z)|b|^2$. At $z=-iy$, $y>0$,

$$
a(T)=1-\int_0^T\overline{u(t)}
\int_0^t e^{-y(t-s)}u(s)a(s)\,ds\,dt .
$$

The intermediate $a(s)$ differ uniformly from one by at most $\|u\|_2^2/y$ by the convolution inequality. The one-sided kernels $y e^{-yt}{\bf1}_{t>0}$ form an approximate identity. Thus $y\log|a(-iy)|\to-\|u\|_2^2$. The subharmonic Poisson inequality, obtained for example by mapping the half-plane to the disk centered at $-iy$ and using Jensen's inequality, gives

$$
-y\log|a(-iy)|\ge\frac1{2\pi}\int_{\mathbb R}
\frac{y^2}{x^2+y^2}\big[-\log(1-|b(x)|^2)\big]\,dx .
$$

For the disk argument apply the mean inequality on radii tending to one and Fatou to $-\log|a|$. Isolated boundary zeros are allowed. The real-drive uniqueness of the response from §2 and monotone convergence yield the desired lower bound. This argument avoids assuming a regular scattering ratio at complete inversion.

## 6. What remains after the binary answer

Every drive above preserves the full distribution of oscillator number since the Hamiltonian commutes with that number. Ideally the outcome operators on the oscillator have the form

$$
K_e=b(0)|0\rangle\langle0|,\qquad
K_g=\sum_{n\ge1}a(n)|n\rangle\langle n|,\qquad |a(n)|=1 .
$$

Consider any nonzero absolutely continuous $u$ with integrable derivative on $[0,T]$. Write $a(t),b(t)$ at large real integer detuning $n$. Integration by parts in the $b$ equation first gives $\sup|b|=O(1/n)$, since $u a$ has bounded variation uniformly. Hence $\sup|a-1|=O(1/n)$, $\|a'\|_1=O(1/n)$. A second use of the same identity gives
$$
b(t)=\frac{u(t)a(t)-e^{-int}u(0)}{in}
-\frac{1}{in}\int_0^t e^{-in(t-s)}(ua)'(s)ds .
$$
Here $(ua)'$ converges in $L^1$ to $u'$. Substitute in $a'=-\overline u b$ and use Fourier decay for the boundary and derivative terms, with dominated convergence for the time integral. It follows that
$$
a(n)=1+\frac{i}{n}\int_0^T |u|^2dt+o(1/n).
$$

The phase cannot be a common phase on all occupied levels. Even $a(n)=e^{i(\phi+n\gamma)}$ would force $e^{i\gamma}=1$ and $e^{i\phi}=1$ by convergence, contradicting the nonzero coefficient. This is a failure of the **unchanged-state** version of the ideal measurement for one regular pulse with this fixed-sign detuning. It does not forbid a number-dependent correction by a different interaction.

**Coherent recovery.** Add a blank two-state flag, copy the probe basis label into it, then apply the inverse probe operation without acting on the flag. For the real drive, $X H_n X=nI-H_n$ in normalized units. Applying $X$, the time-reversed drive with the same detuning, then $X$ implements $e^{-inT}U_n^\dagger=U_n^\dagger$ at $T=2\pi$. This step assumes separate instantaneous probe gates or their calibrated implementation with coupling off. On the ideal discrete inputs there is just one probe label per $n$. Reversal resets the probe and removes all occupied phases, leaving
$$
|g\rangle\left(|0\rangle\langle0|\psi\rangle|1_f\rangle+
(I-|0\rangle\langle0|)|\psi\rangle|0_f\rangle\right).
$$
The oscillator is written first inside the parentheses. More generally if the flip probability is $p$ in a number block, the final ground amplitudes for flag zero and one are $1-p,p$. Residual excited probability is $2p(1-p)$. The flag marginal is unchanged. This is a reversible correlation with an additional system. The full state has not selected one outcome.

## 7. What happens to the actual 26J input?

For $0\le z<1$, $(1-z)z^N$ is a thermal state with quadrature variance $(1+z)/(2(1-z))$. Replace the final ground-state covariance in [26J §6](approx-proof.md#6-what-a-counter-would-report) by this variance and divide its overlap by $1-z$. Let $V_i$ and $M_i$ be the diagonal normalized mode variances and transition amplitudes before attenuation in that note. Define

$$
D_i(z)=1+(1-z)\eta(V_i-1/2),\quad
G_0(z)=\prod_i D_i(z)^{-1/2},\quad
G_1(z)=G_0(z)\left[1-(1-z)\eta\sum_i |M_i|^2/D_i(z)\right].
$$

These are the final number generating functions for an empty incoming line and for the specified one-photon input. Use $N$ here only for the receiver number operator. Its action is distinct from the earlier classical intermediary scale. Parity gives the odd probability $(1-G(-1))/2$. For a general probe the reported occupied probability is $\sum_n [z^n]G(z)\,|a(n)|^2$, including any nonzero contribution from empty runs. The generating functions are analytic past radius 100 in the two tested cases, checked directly from the affine factors. Since the coefficients are probabilities, the omitted mass from $n=16$ on is at most $G(100)/100^{16}$, below $7\times10^{-32}$ with the computed inputs. This bound concerns truncation only. Input model and floating-point errors are much larger.

**Action accounting.** For a laboratory description take $H_{\rm free}=\hbar\omega N+\hbar\omega_p |e\rangle\langle e|$ with a number-diagonal shift $\hbar\chi N|e\rangle\langle e|$ and the prescribed resonant probe drive. Turn controls off at both endpoints and assume the stated rotating-frame law. No energy leaves the oscillator number degree of freedom. The expected free probe gain is $\hbar\omega_p\Pr(e)$ supplied by the controls, largest for vacuum. The control fluence of §5 has no fixed conversion to that work without specifying a source. After the echo the probe is reset. A flag with nondegenerate states needs its own energy supply. Amplification, flag erasure, and any reservoir receiving a photon require separate models. Nothing in the readout derives $\hbar$.

**Numerical checks.**

* [Synthesis](probe.py) divides $1-|B|^2$ by $|1-z|^2$ using the removable value $(m^2-1)/12$ at zero angle. It samples the real log of the quotient at $32m$ and $64m$ points, exponentiates the analytic part by coefficient recursion, then restores $1-z$. [Polynomial checks](probe-design.csv) reassemble the rotations chronologically. Over $m=4$ through 4,096 in powers of two, all coefficient and integer-residue errors are below $10^{-13}$. The limiting fluence is checked by [independent integration](probe-energy.csv) with $x=y^2$ on the first panel, unit panels thereafter and the leading tail $1/(2\pi^2 K)$ for the positive half integral above integer $K$. The next terms are $O(K^{-3})$ by the log expansion and twice integrating the cosine term by parts. The estimates from the largest mesh and the integral differ by less than $5\times10^{-9}$.
* [Propagation](probe.py) uses the full simultaneous matrix exponential on each cell, independent of the target spectrum. [ODE check](probe-ode.csv) integrates the probe equations by DOP853 split at each boundary with two tolerances for seven detunings, maximum complex error below $2\times10^{-11}$ at the tighter setting. [Samples](probe-samples.csv) include detunings 0.37 and 2.25, occupations 7 and 31 and levels increasing with the mesh. The [scan](probe-errors.csv) explicitly includes every integer from 1 to $3m+1$. At every studied resolution the largest false flip there is at $m-1$. No inferred global finite maximum. [Echo check](probe_check.py) applies the copied flag and the physical reverse sequence by four-dimensional matrix exponentials, yielding [joint amplitudes](probe-echo.csv). [Perturbations](probe-controls.csv) include a constant pulse, gain and frequency errors, and a deliberately compressed spectrum $x=n/(1+0.002n)$ with no device fit.
* [Number solver](probe_rates.py) obtains the two inputs from the 26J physical-domain calculation. It expands the generating functions by the binomial series, verifies the sum, ground component and parity independently, and applies the finite pulses to the [sector weights](probe-number.csv). For [both examples](probe-rates.csv), at 4,096 cells the difference from the ideal projection rate is at floating-point scale. This is numerical agreement on these inputs. Near-zero probabilities and very high frequency detunings are sensitive to rounding. The proof of exact selection is for the limiting control. No stochastic samples or observations were used.
