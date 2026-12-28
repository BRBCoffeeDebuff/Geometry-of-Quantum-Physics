# 30W · A simultaneous lower and upper test using bounded readings

[Explanation](bracket.md) · [Literature and frozen comparison](bracket-protocol.md) · [Code](bracket.py)

## What is observed and what is supplied

Use [30V](surface-proof.md) with unit action standard $A_0$, trial commutator $[Q,P]=ia$ and no displacement. Match the two homodyne axes after undoing the relative rotation. The common angle is uniform on $[0,\pi)$ independently of each input. For each recorded early and late pair e,y, calculate

$$
X=-re+ty,\qquad Z=te+ry,\qquad t=\sqrt\eta,\quad r=\sqrt{1-\eta}.
$$

These are commuting quadratures of the two modes obtained by passive inversion. Even if the incoming joint state is unknown and entangled, each number has the corresponding single-mode marginal distribution. One physical mode per site, known mixing, no angle-dependent selection, fixed gains and a common action calibration independent of shot noise are substantive assumptions. Common pure attenuation can be moved before this passive mixing for the forecast with vacuum loss ports. In general define the two effective modes at the readout and do not deconvolve an unobserved loss path.

For design only, set a = 1, one input $(1-p)|0\rangle\langle0|+p|1\rangle\langle1|$ and spare vacuum. Then $X$ has density $e^{-x^2}(1-p+2px^2)/\sqrt\pi$ while Z has density $e^{-z^2}/\sqrt\pi$. At relative phase error $\delta$ the detector density is

$$
\pi^{-1}e^{-e^2-y^2}\{1-p+2p[r^2 e^2+t^2 y^2-2rt e y\cos\delta]\}.
$$

This follows by adding the two one-excitation amplitudes, retaining their relative phase, and mixing in vacuum. Its marginals correspond to fractions $(1-\eta)p$ and $\eta p$. Inverting without correcting the phase leaks fraction $2p\eta(1-\eta)(1-\cos\delta)$ into the reconstructed spare mode. Label exchange and zero or full transmission are regular limits.

The [known spectrum](bracket-protocol.md) of the vacuum–one mixture as an exact phase-space law, expressed in these units and restricted to positive scales, is $[\max(0,2p-1),1]\cap(0,\infty)$. The single-arm law can lose a constraint visible in the full input. At $p=.95,\eta=.5$, each individual fraction is .475. Neither arm by itself excludes any $0<a\le1$. For the joint law, inversion supplies the stronger necessary condition from X. Conversely for every allowed scale take compatible input states and the same passive mixing. This constructs the whole projected joint law at that scale since the Gaussian spare is compatible as well. Uniform common rotation suffices for the necessary condition even against an anisotropic candidate. Forgetting the angle gives the quadrature law of a rotation-averaged state, whose full radial characteristic function is fixed by that one distribution. The corresponding sufficiency uses radial states. This is an exact-law statement. The following tests use finite data.

## One lower comparison covers a continuum

At a fixed $L>0$ let

$$
f_L(x)= L\int_0^\infty k e^{-L k^2/4}\cos(kx)\,dk
=2-4(x/\sqrt L)D(x/\sqrt L),
\qquad D(z)=e^{-z^2}\int_0^z e^{u^2}\,du.
$$

The integral gives $|f_L|\le2$. Averaging the quadrature angle for this even function removes all number coherences. For candidate a in number state n the quadrature characteristic function is $\exp(-ak^2/4)L_n(ak^2/2)$, using the ordinary Laguerre polynomial. This follows from the ordered exponential of the two ladder operators. Substitute into the integral, expand the polynomial and integrate each monomial to obtain

$$
\mathbb E_n f_L=\frac{2L}{L+a}\left(\frac{L-a}{L+a}\right)^n .
$$

Here a and L must be on the same scale. For $0<a\le L$ all terms are nonnegative. This includes the vacuum overlap estimator at $a=L$, where only n = 0 contributes. By boundedness and phase averaging the result holds for **every** state without any upper bound on occupation. Equivalently the smoothing Gaussian is a physical state at each such scale. For a classical wave of fixed radius R the angular average is $2e^{-R^2/L}$ by the two-dimensional Gaussian Fourier transform. Every mixture of such fields with the same independent projection rule has nonnegative mean too.

For the forecast $\mathbb E f_L=2L(1-2p/(1+L))/(1+L)$. At L = .70 and p = .95 this gives −.0968858. It changes sign at p = .85. At either individual arm the score is +.36332. Neither a negative quasiprobability nor violation of the independent classical projection law alone certifies the delivered energy.

## One upper comparison without an energy cutoff

Let $g_s(z)=\exp(-s z^2)$ with $s>0$. For a uniform quadrature of the candidate spare mode, the generating series for the number-state means is

$$
\sum_{n\ge0}u^n\mathbb E_n g_s
=[(1-u)((1+as)-(1-as)u)]^{-1/2},\qquad 0\le u<1.
$$

To verify, multiply by $1-u$. The resulting mixture with probabilities $(1-u)u^n$ is thermal, with variance $a(1+u)/[2(1-u)]$. Integrate against that Gaussian. This identity uses the quantum oscillator. With $c_j=\binom{2j}{j}/4^j$ the nth coefficient is

$$
(1+as)^{-1/2}\sum_{j=0}^n c_jc_{n-j}
\left(\frac{1-as}{1+as}\right)^j .
$$

The weights are positive and sum to one by multiplication of two binomial series. Their weighted sum of powers is at most one even for negative base. Thus the vacuum maximizes this concentration statistic at each scale. For every state and every $a\ge U$,

$$
\mathbb E g_s\le (1+sU)^{-1/2}.
$$

No prior purity or temperature certification is used. At $s=2,U=1.25$ the bound is .5345225. The forecast is $1/\sqrt3=.5773503$. A classical field could concentrate at the origin instead. This upper constraint makes sense only within the specified quantum family.

## What an instrument could reject

Record the two signed homodyne currents in the same time gate, including low amplitudes and sensor faults. Set the two phases from a common reference after correcting the travel delay. Verify absolute gains, bandwidth, linearity, phase distribution, electronic floor, timing, mode leakage and matching independently. Include any faults or missing records by bounding their worst score effect using the ranges 4 and 1. A single photon source with .95 effective occupation is a forecast requirement for the stated power, not an assumption in the rejection inequalities. Reference power and losses do not vanish from an actual instrument. The reference must not be set using the unknown vacuum width.

Use the same 65,536 independent pairs for both tests. Reject $a\le.70$ for mean f below −.048 and $a\ge1.25$ for mean g above .556. Allow adverse changes of .010 and .005 in respective score means under both hypotheses. Hoeffding's single-tail bound with range R and margin d is $\exp(-2Nd^2/R^2)$. [Full error budget](bracket-test.csv) gives combined false rejection below .00000730 and joint power above .999995 under calibration. Summing tail bounds requires no independence between the two scores. There is no further multiplicity penalty for the continuum because each null is covered by a single uniform inequality. These are conditional operating characteristics, with no laboratory verification of the gain or angular budget.

## Independent checks

Run bracket.py then bracket_plot.py as in the [replay guide](README.md#replay). [Number-basis check](bracket-basis.csv) directly integrates squared Hermite wavefunctions through n = 20 at six scales. Gauss–Hermite order 224 to 320 changes the answers by less than $6\times10^{-15}$. Final errors below $1.2\times10^{-14}$. [Projection tests](bracket-data.csv) use an independent adaptive integral and simulate the two observed arms by mixing the two possible real signs of the excitation with mean sign $\cos\delta$. Sample the excited quadrature by a random sign and the square root of a gamma variable with shape 3/2 instead of 1/2. Seed 3002301. All 54 sampled means are covered at joint 99% by their range-dependent Hoeffding radii. Held-out .78 and .37 are included. [Failed controls](bracket-controls.csv) retain shuffled pairing, reversed sign and .88 common gain. The simulated source is invariant under common phase, so a fixed reference would give the same simulated means. That observation cannot replace the angular assumption for arbitrary candidate states.
