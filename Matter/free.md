# 25A · What makes a free particle spread?

28 December 2026 · [Index and reproducibility](README.md) · [Prior results and original tests](free-protocol.md) · [One-image follow-up](focus-protocol.md)

Imagine throwing a cloud of identical atoms into an empty tube. Record the center and the width of the cloud on fresh trials at different times. Now divide each atom's wave into two paths, give one path a few precisely timed pushes and bring them back together. Its interference pattern tells us how fast the two parts have turned in phase relative to one another.

**Even perfect results in both experiments can miss a different law of motion.** Suppose all the pushes come in multiples of one size. An extra contribution to the frequency that repeats at exactly this interval gives both arms the same extra phase. It drops out of the comparison. We can also arrange for some components to spread faster and others more slowly so the width comes out exactly right at every time. The construction even works with a smooth energy curve bending upward everywhere, with the ordinary mass at rest.

Try a more direct question. If we give each component a head start equal to the phase it should lose in flight, does the wave come back into focus? A single well-calibrated image can answer this in the ideal model.

![Simulated densities at equal time. Three waves have equal widths. The ordinary wave refocuses exactly. Faint side peaks reveal the smoother alternative.](free.png)

For the green curve, after compensation the mean squared distance from the intended focus is 0.25717. The expected value is 0.25000. A camera spanning positions −2 to 2 sees **99.927%** of the atoms yet records only 0.24959 when summing squared distances per atom launched. The few outside carry more than the discrepancy. [Simulated full and cropped images](focus.csv). Any claimed confirmation needs a separate limit on those tails.

This is a test of a free propagation law. We constructed the green and orange examples to fool particular observations. We have no evidence that real particles obey either one. A classical dispersive wave with the same phase evolution gives identical pictures. Ordinary quantum mechanics gets the blue prediction immediately by multiplying each momentum amplitude by $\exp[-it\hbar k^2/(2m)]$ and taking the squared modulus after a Fourier transform.

## What became simpler?

* **Motion.** If a change of inertial frame carries every wave rigidly with it, the kinetic law follows from the composition of shifts. Position geometry alone leaves a whole function free.
* **Measurement.** A phase plate that attempts to cancel the expected evolution turns a complicated comparison into a focusing test. An alternative using two more prepared shapes estimates the best quadratic law without preselecting its coefficient.
* **The time-space idea.** The straight path between fixed endpoints in fixed time minimizes the classical free action. Indeed $\int_0^t \dot x^2\,du\ge (x_f-x_i)^2/t$ for $t>0$, with equality at uniform speed. That statement supplies neither a distribution of velocities nor relative phases. Even the fixed-endpoint action phase $m(x_f-x_i)^2/(2\hbar t)$ needs a scale and a superposition rule. A unique shortest trip alone does not predict the expanding image. Phase cancellation is useful here as an operation an instrument can perform.

## Technical argument

### 1. Which symmetry fixes the kinetic law?

Use the scalar line representation of [23D](../StateGeometry/pixels.md). $X=i\partial_k$, $K=k$, $T(a)=e^{-iaK}$, physical momentum $\kappa K$. $x$ is length, $k$ inverse length, $\omega$ angular frequency, $\kappa$ action. Assume an autonomous strongly continuous unitary group $U_t$ commuting exactly with all spatial translations. The spectral projections of $K$ generate the whole diagonal multiplication algebra, with multiplicity one. The generator of $U_t$ has spectral projections in that same algebra. Hence

$$
(U_t\phi)(k)=e^{-it\omega(k)}\phi(k)
$$

for some measurable real $\omega$. Take it locally absolutely continuous for what follows. Additional internal bands, external forces, nonunitary propagation or a discrete lattice require a fresh argument.

**Extra symmetry.** Initial boosts $B_u$ fix all sharp position tests, act unitarily, compose by addition up to phase and commute projectively with translations. Assume continuous parameters. In position space each boost is multiplication by a phase. Translating that multiplier through any distance changes it by a scalar, a continuous character of the distance. Removing that exponential leaves a translation-invariant multiplier, constant almost everywhere. The character frequency is additive and continuous in $u$. Thus, up to global phase, $B_u=e^{i\mu u X}$. This argument uses the position tests and the boost group separately.

Require also the active Galilean relation

$$
U_t B_u=e^{-it c(u)}B_u T(ut)U_t .
$$

The scalar is a character of time by the group law, since $T$ and $U$ commute. A component at $k$ then requires

$$
\omega(k+\mu u)-\omega(k)=uk+c(u).
$$

The relation is for all times, removing whole-turn ambiguity. Equality of continuous representatives extends the result from almost every $k$ to every $k$. Nonzero $u$ excludes $\mu=0$. Subtract $k^2/(2\mu)$ from $\omega$. The remaining function has increments independent of $k$. For all boosts it is continuous affine, by additivity. A lower bound on energy with $\kappa>0$ forces $\mu>0$. Reflection symmetry in the rest frame removes the linear drift. Thus

$$
\omega(k)=\frac{k^2}{2\mu}+b_0 k+d,\qquad
m=\kappa\mu,\qquad E=\kappa\omega .
$$

The last two physical identifications use the same independently supplied positive energy and momentum calibration. $\mu$ has units time per length squared. Neither its numerical value nor $\kappa$ is derived. For one allowed nonzero shift $h=\mu u$, subtract also the linear term matching its increment. The remainder may be any $h$-periodic function. A second exact incommensurable shift removes it, since a bounded periodic function cannot acquire a nonzero constant increment on repetition, and the resulting periods are dense. Even constant *second* differences at two such steps, after subtracting the same quadratic, suffice by [Montel's theorem](free-protocol.md). Both require identities at every $k$. A few measured fringes cannot establish them.

### 2. What one kick size misses

An ideal kick of size $r$ multiplies the spatial wave by $e^{irx}$. Prepare equal arms. One flies freely throughout time $t$. The other gets kicks $r,-2r,r$ at times $0,t/2,t$. Both end with the original wave number. For normalized input density $\rho=|\phi|^2$ the complex interference term and port fraction are

$$
Z=\mathbb E_\rho\exp\!\left[-\frac{it}{2}
(\omega(K+r)+\omega(K-r)-2\omega(K))\right],\quad
P_+(\chi)=\tfrac12[1+\mathrm{Re}(e^{i\chi} Z)] .
$$

The quadratic gives $Z=e^{-itr^2/(2\mu)}$. The same experiment detects a periodic correction poorly if $r$ is its period. In fact it misses it exactly.

**Stronger version.** Add any real $h$-periodic frequency to both arms and allow any sequence of instantaneous conditional integer-$h$ kicks, momentum-diagonal path rotations and equal elapsed free time. The extra unitary commutes with each operation and factors out at the end. Every final effect commuting with that multiplier has the original statistics, including path readout integrated over position and momentum-resolved path tests. Spatially selective readout, externally driven evolution that mixes arbitrary momenta, unequal exposure to the correction or a second kick size can break this. No symmetry of an actual laboratory is inferred.

### 3. How to hide the extra term from an expanding cloud too

Write $v=\omega'$ and assume $\phi\in H^1$, $k\phi,v\phi\in L^2$. The product derivative gives $XU_t\phi=U_t(X+t v)\phi$ on those states. Consequently

$$
\bar x_t=\bar x_0+t\mathbb E v,\qquad
W_t^2=W_0^2+2t\,\mathrm{Re}\langle(X-\bar x_0)\phi,(v-\mathbb E v)\phi\rangle+t^2\mathrm{Var}\,v .
$$

$W$ denotes standard deviation. These are established [packet formulas](free-protocol.md). For a real input the mixed term vanishes. For the examples choose length unit $L$, time unit $\mu L^2$, hence $\mu=1$ in scaled units. Take $K=q+Y$ with $Y$ a unit normal random variable and $q=nh$, $h=2\pi/\beta$. Use the real positive square root amplitude. Then $W_0^2=1/4$. Put $v(k)=k+\alpha f(k)$ with $f$ odd and $h$-periodic. With $A=\mathbb E[Y f(Y)]$, $B=\mathbb E[f(Y)^2]>0$,

$$
\mathbb E v=q,\qquad \mathrm{Var}\,v=1+2\alpha A+\alpha^2 B.
$$

Take the nonzero root $\alpha=-2A/B$ when $A\ne0$. Odd periodic $f$ has a periodic primitive. Every grid launch has ordinary center $qt$ and variance $1/4+t^2$ for all $t$. There is no claim of identical full images or arbitrary initial phases.

| Function $f$ | $\beta$ | $\alpha$ | Behavior |
|---|---:|---:|---|
| $\sin(\beta k)$ | 1 | −2.805854 | Bounded energy below, negative curvature near zero |
| $\sin(\beta k)-\tfrac12\sin(2\beta k)$ | 3 | −0.107603 | Strict convexity and $\omega''(0)=1$ |

For the first, $A=\beta e^{-\beta^2/2}$, $B=(1-e^{-2\beta^2})/2$. For the second subtract $\beta e^{-2\beta^2}$ from $A$ and add $(1-e^{-8\beta^2})/8-(e^{-\beta^2/2}-e^{-9\beta^2/2})/2$ to $B$ by the Gaussian characteristic function. Here $f'(0)=0$ and $|f'|\le2\beta$, so $\omega''\ge 1-6|\alpha|>0.354$. Setting the energy zero at rest makes the second energy nonnegative. The two examples have different grid spacings, each fixed for its comparison.

### 4. One image if the law is specified

Grant a calibrated phase imprint $+t\omega_0(k)$ applied independently of propagation to a real input $r=\sqrt\rho$. On the chosen domain the squared distance from the intended origin obeys

$$
\mathbb E X_{\rm out}^2
=\|r'\|^2+t^2\,\mathbb E_\rho[(v-v_0)^2],\qquad v_0=\omega_0' .
$$

The two terms of the spatial derivative are relatively imaginary. This uses the raw second moment, so a wrong drift counts. Subtracting the observed center instead would hide a uniform drift. With positive density almost everywhere on the line, local absolute continuity and $t\ne0$, equality with the Fourier limit forces the proposed frequency up to a constant. Arbitrary jumps across gaps in the support or phases jumping by whole turns without the regularity assumption defeat that inference. Implementing the plate by reversing the *unknown* dynamics would make the comparison circular.

For a Gaussian of wave-number standard deviation $s$ this also bounds errors on the original input without the plate. Let $\Delta=\mathbb E X_{\rm out}^2-\|r'\|^2$ at calibration time $t$. For any measurement event after free flight for time $\tau$,

$$
|\Delta P|\le \min(1,|\tau/t|s\sqrt{\Delta}).
$$

Indeed set $H=\omega-\omega_0$. Assume $H$ and its derivative are Gaussian square integrable. Gaussian Poincaré gives $\mathrm{Var}\,H\le s^2\mathbb E[(H')^2]$ as in the mode argument below. The pure-state trace distance squared is $1-|\mathbb E e^{-i\tau H}|^2$. For independent identical draws $H,H'$ of the frequency difference (here the prime denotes a copy), $1-\cos[\tau(H-H')]\le\tau^2(H-H')^2/2$. Averaging proves the claim. The trace distance bound follows by diagonalizing the difference of the two pure-state projectors on their span. Any fixed subsequent physical processing is covered by including it in the effect. The initial spectral phase may be arbitrary for the prediction provided the density stays the same. Do not extrapolate to a different spectrum.

### 5. Two extra preparations if the law is unknown

Center the general input at wave number $q$ with spread $s>0$. Put $Y=(K-q)/s$ and prepare

$$
\phi_\pm=(\phi\pm Y\phi)/\sqrt2 .
$$

These are normalized since $\mathbb E Y=0$, $\mathbb E Y^2=1$. Require both in the packet domain above. These are separately designed inputs, including the signs of the amplitudes. They require no universal operation on an unknown state. For a Gaussian they use the first two Hermite modes. Use differences in the center of each input after time $t$ and before, divided by $t$, to get $a,u_+,u_-$ for the base and two auxiliaries. Subtract the base variances as follows.

$$
b=(u_+-u_-)/2=\mathbb E[Yv],\quad
D=\frac{W^2_{2t}-2W^2_t+W^2_0}{2t^2}=\mathrm{Var}\,v .
$$

The first identity follows by differencing the two intensities. Since $1,Y$ are orthonormal for the base density, $a=\mathbb E v$ and

$$
\epsilon^2=D-b^2=\min_{A,B}\mathbb E[(v-A-BY)^2].
$$

This works with an unknown common chirp if the preparations are correct. Zero means exactly affine velocity on the sampled distribution. For positive density almost everywhere and locally absolutely continuous dispersion this forces the quadratic law including affine degeneracies. Confirming the sign and size of $b/s$ and the drift is a separate matter. A cubic frequency correction in our controls leaves $b=1$ while $\epsilon^2=0.01125$. Thus even this one contrast cannot replace the width.

**A bound for every later event on the base Gaussian.** Compare the actual propagation to the inferred law $\omega_{\rm fit}=a(k-q)+b(k-q)^2/(2s)$. Then

$$
|\Delta P|\le\min(1,|\tau|s\epsilon/\sqrt3).
$$

To see why the factor improves, expand $H=\omega-\omega_{\rm fit}$ in normalized probabilists' Hermite polynomials $G_j(Y)$ with coefficients $c_j$. Assume as above $H,\partial_k H$ are square integrable for the Gaussian. Gaussian integration by parts gives $\mathbb E[(\partial_k H)G_j]=\sqrt{j+1}\,c_{j+1}/s$, first with smooth cutoffs and then by square integrability. Parseval gives $s^2\epsilon^2=\sum_{n\ge1}n|c_n|^2$. The fitted derivative is an orthogonal projection so $c_1=c_2=0$ for the difference. Thus $\mathrm{Var}\,H=\sum_{n\ge3}|c_n|^2\le s^2\epsilon^2/3$. Apply the same trace distance argument. Without projecting away either mode the multiplier is 1. The cubic $H\propto Y^3-3Y$ attains the derivative inequality and approaches the probability bound to first order in time for optimal discrimination. This stress test is unbounded below. Smooth compact cutoffs of that cubic converge in Gaussian first-derivative norm, and adding a positive quadratic gives semibounded approximations after refitting.

With error intervals use $D_{\rm high}-\min b^2$ over the allowed values as the upper squared residual. A strictly negative upper value contradicts the calibration or the model. For predictions made with estimated coefficients, allocating errors $\delta a,\delta b$ adds at most $|\tau|s\sqrt{(\delta a)^2+(\delta b)^2/2}$ by the triangle inequality and the variance of the additional quadratic phase. Uncertainty in the spectrum and preparation requires its own budget.

## What the simulations checked

The [FFT implementation](free.py) changes momentum by multiplying in **position** and obtains widths and velocities from position images. Separate quadrature uses the spectral differences and derivatives. [Simulated profiles](profiles.csv) · [Packet moments](packets.csv) · [Kicks](kicks.csv) · [Bounds](prediction.csv) · [Refinement](free-refinement.csv).

| Test at $t=1$ | Ordinary | One harmonic | Convex |
|---|---:|---:|---:|
| Unchirped variance | 1.25 | 1.25 | 1.25 |
| Two-shape velocity contrast $b$ | 1 | −0.701836 | 0.996414 |
| Squared residual $D-b^2$ | 0 | 0.507426 | 0.007159 |
| Complex coherence difference $\lvert Z-Z_0\rvert$ at half kick | 0 | 1.014589 | 0.001513 |
| Largest event change from the fitted quadratic | 0 | 0.275041 | 0.025944 |
| Proved upper bound on that change | 0 | 0.411269 | 0.048851 |

At the whole and double kick all changes from the comparator were below $3\times10^{-14}$. At half the convex kick, the zero-phase port changes from 0.926703 to 0.926362. For the broken sequence at $h=2\pi$, omitting the last kick drops ordinary coherence magnitude from 1 to about $1.9\times10^{-11}$. On the cubic at $\tau=0.02$ the observed distance 0.001224738 nearly saturates 0.001224745.

The FFT box at the first two coarse meshes wrapped the fastest waves, moving second moments by up to 35 despite unit power. At the final mesh the largest moment discrepancy against separate quadrature was $5.7\times10^{-14}$. We varied spectral truncation at fixed mesh too. The quadrature clips the standard normal at 13 deviations, where the omitted probability is below $2\times10^{-38}$ and polynomial moments through degree six contribute below $10^{-30}$. Floating-point checks give evidence of convergence. They are not certified numerical enclosures. Signed tiny negative residuals remain in the table. Only their square roots use a zero floor after tolerance checks.

**Simplification discovered from a control.** A common input phase $+0.35 k^2$ changed the convex width squared at time one from the ordinary 0.34000 to 0.34502. This motivated the [additional test](focus-protocol.md) with full compensation. [Code](focus.py) · [Images](focused-images.csv) · [Window and sign controls](focus.csv). Reversing the sign deliberately gives 4.25 for the ordinary law. The radius-two clipped moment of the convex example is lower than the ideal 0.25. An arbitrarily small lost fraction at arbitrarily large distances has unbounded possible second moment. Even measuring the missed count exactly is insufficient. The window figures are sampled pixel sums. Rounding at the edge varies with grid. The full-image result has an analytic check.

## An instrument and a rejection rule

Start with a programmable wave bench or an isolated dilute packet with an independently characterized phase shaper. Set $L$ by the inverse wave-number spread, calibrate the time unit using a separate mass and action reference and verify that the two internal arms have matched free evolution. Image each input on different trials at times 0 and 1. Register launches, losses and both tails, verify signed mode preparation by independent interference, and randomize the order to control drift. Calibrate magnification, origin, clock, recoil, imbalance and the impulse duration separately. For the focusing variant an error of the plate is indistinguishable from an error of the generator without that independent calibration.

**Precision, conditional on the measurement model.** Keep $b$ as the sole primary statistic for the two prescribed comparisons. Assume four independent centroid samples of $n$ trials each at 0 and 1 for the two auxiliaries, position variances bounded by 4 in scaled units and combined absolute systematic error at most $S$, including missed tails. This variance limit requires validation or bounded readout with a tail correction. Then $\mathrm{Var}(\hat b)\le4/n$. Chebyshev plus a union bound gives simultaneous coverage at least 95% with half-width $S+\sqrt{160/n}$. Reject a specified law only if its fixed $b$ is outside that interval. For the 0.003586 gap, $S=0.0005$ and $n=10^8$ **per cohort** make the half-width 0.001765, less than half the separation. For the 1.701836 gap, $S=0.05$ and $n=300$ suffice on the same assumptions. These are conservative sufficient budgets, with no claim of laboratory feasibility. Shared fluctuations require an independent-block model. If the budget fails, make no exclusion. No additional significance is assigned to the plots, half steps or focusing follow-up.

**Assessment.** The baseline and geometric account use the same complex field, time and length references, one kinetic coefficient in the rest frame, and the same squared amplitudes. The symmetry argument exchanges a particular generator for a boost postulate and explains why its form is so constrained. A calibrated phase plate reduces a test of that form to one moment. The constructed rivals need extra frequency structure and lack full boosts. None improves the empirical prediction of quantum mechanics. A discrepancy would first challenge this preparation, free Hamiltonian and readout together. Neither the mass scale nor an individual detection event has emerged from geometry.
