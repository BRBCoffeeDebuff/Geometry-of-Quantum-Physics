# 27J · A circular bound for a resonant absorber

[Explanation](resonance.md) · [Search and protocol](resonance-protocol.md) · [Solver](resonance.py)

## What resonance fixes

Take an isolated harmonic mode of mass $m$ and angular frequency $\omega>0$ and a candidate energy spacing $D>0$ set by a **separate** calibration. Set $q=\omega\sqrt{m/D}\,Q$, $p=P/\sqrt{mD}$, $\tau=\omega t$. The force in physical units is $s\omega\sqrt{mD}F(\tau)$ where $s\in\{-1,0,1\}$. The Hamiltonian divided by $D$ is $(p^2+q^2)/2-sFq$. The free action $I=E/\omega$ has physical units of action. Nothing here has forced $D/\omega$ to take a given value. At the endpoints $F=0$. Work is supplied by the external drive, which need not have definite excitation number.

Let $z=(q+ip)/\sqrt2$. Hamilton's equations give

$$
 z'=-iz+i s F/\sqrt2,\qquad
 e^{iT}z(T)=z(0)+s d,\qquad
 d=\frac{i}{\sqrt2}\int_0^T e^{i\tau}F(\tau)\,d\tau .
$$

Consequently $E_f/D=|z(0)+sd|^2$. With $F=F_0\sin^2(\pi\tau/T)\cos(\tau+\phi)$, $T=2\pi j$ for a positive integer $j$, the constant component gives $d=iF_0Te^{-i\phi}/(4\sqrt2)$, with other harmonics integrating to zero. Thus $\mu=|d|^2=F_0^2T^2/32$. At $T=4\pi$ and $F_0=\sqrt8/T$ the free orbit closes twice and a resting oscillator gains $D/4$. As $F_0$ varies continuously, the gain takes every nonnegative value. Even requiring a closed **driven** orbit merely sets the net change to zero. Phase closure or resonance by itself cannot quantize a nonzero transfer.

The endpoint difference is the integral of the explicit time derivative of the Hamiltonian, $-sD\int F' q\,d\tau=sD\int Fp\,d\tau$, by integration by parts. A purely classical readout of continuous energy is a physical premise. The same endpoint formula applies to additive forces in a general fixed linear oscillator network and quadratic readout whenever the measured output vector is an affine function of $s$ with the same calibrated squared displacement. A sign-dependent change to the spring constant can invalidate it.

## Three final energy readings

Each fresh preparation has a state independent of a subsequently randomized $s$, with probabilities $1/4,1/2,1/4$. Conditional on all input randomness, the three possible **dimensionless** reports obey

$$
 y_s=A+s X+s^2\mu,\qquad
 X=2\operatorname{Re}(\bar z d),\quad A=|z|^2+\mathrm{offset}.
$$

Only this relation and the common preparation law are needed. A zero common to the three hypothetical reports may vary arbitrarily with the input. For each launch use one actual reading, form $e^{2\pi i y}$, and estimate the modulus of its population mean. Conditional averaging over the choice gives

$$
 \mathbb E_s e^{2\pi i y_s}
 =\frac{e^{2\pi i A}}2
 \left[1+e^{2\pi i\mu}\cos(2\pi X)\right].
$$

The maximum of the modulus over the real cosine occurs at an endpoint. Then the triangle inequality over preparations gives the sharp bound

$$
 S\le C(\mu)=\sqrt{\frac{1+|\cos(2\pi\mu)|}{2}}.
$$

With nonzero $d$, a fixed $z$ parallel to $d$ can give either $X=0$ or $1/2$. At zero force $C=1$ is attained by a fixed state. The smallest possible ceiling is $1/\sqrt2$ at $\mu=1/4\bmod 1/2$. At $\mu=0\bmod 1/2$ even a perfectly precise meter can be inconclusive. For example doubling the baseline push makes $\mu=1$ and a resting classical oscillator scores one. Both opposite pushes matter. A difference between two reports alone can have any value, using the unknown component along $d$. Dropping either sign or the no-force setting allows a classical point scoring one.

An exact ladder offset by any common constant gives $S=1$. Conversely $S=1$ implies that $e^{2\pi i y}$ is constant almost surely, by its zero variance. Only a common residue modulo $D$ is identified. There can be missing rungs, a solitary value or multiples of a larger spacing. A fixed terminal offset cannot be distinguished from a ground energy. A fixed $D$ chosen independently avoids searching for a period in the data.

## Ordinary comparison on the same drive

Assume $D=\hbar\omega$ for the quantum benchmark. With $[q,p]=i$ the dimensionless energy is $a^\dagger a+1/2$ outside the force pulse. In the free interaction picture the driving Hamiltonian is $-sF(e^{-i\tau}a+e^{i\tau}a^\dagger)/\sqrt2$. Its commutator at any two times is scalar. Evolution is the displacement by $sd$ times a scalar phase. Spectral measurement gives outcomes $m+1/2$ in these units, hence $S=1$ without calculating any transition probability. This assumed spectrum and measurement rule do the essential work.

For initial level $n$ and $|s|=1$, normal ordering the displacement and expanding gives

$$
 P(m|n)=e^{-\mu}\mu^{|m-n|}\frac{\min(m,n)!}{\max(m,n)!}
 [L_{\min(m,n)}^{(|m-n|)}(\mu)]^2.
$$

Here $L$ is an associated Laguerre polynomial. At vacuum the law is Poisson with mean $\mu$. The [known quantum work characteristic function](resonance-protocol.md) for two projective energy readings at occupation weights $p_n$ is

$$
 G(u)=e^{\mu(e^{iu}-1)}
 \sum_n p_n L_n\!\left(4\mu\sin^2(u/2)\right).
$$

This is for the change in units of $D$ and vanishing endpoint force. The cited erratum's endpoint shift is zero. For thermal mean $\bar n$, the first three cumulants are $\mu,(2\bar n+1)\mu,\mu$. A classical circular Gaussian with $\mathbb E|z|^2=\bar n+1/2$ gives a normal work variable with the **same** mean and variance and zero third cumulant. More generally a fair sign makes the classical work symmetric about $\mu$ whatever the hidden state distribution. That does not by itself give the three-setting final-energy test. Use separate runs for two-time measurements if an initial projection can change the state. The model does not assume simultaneously accessible position, momentum and energy on a quantum launch.

## Errors and proposed rejection

In each setting allow additive systematic error $\delta_s$ with $|\delta_s|\le0.01$ in energy units and an error of at most 0.01 in $\mu$. The quadratic coefficient is half the second difference of the three values. Thus even in the presence of systematic errors it differs from $1/4$ by at most $0.01+2(0.01)=0.03$. The coefficient of $s$ is unrestricted. Random bounded errors can be coupled conditional on the common input. Additionally assume a common independent additive random meter error. It multiplies the circular mean by a factor of modulus at most one. The quantum power calculation uses an independent centered Gaussian of RMS 0.06 in the same units and a fixed unknown offset. Require probability of exceptions of at most 0.005 on the **whole** randomized ensemble. Include missed launches with a zero vector. Contamination changes an expected unit vector by at most twice its probability. Then

$$
 S_{\rm cl}\le \cos(0.22\pi)+0.01=0.78051324\ldots,\qquad
 S_{\rm qm}\ge e^{-2\pi^2(0.06)^2}\cos(0.02\pi)-0.01=0.9195670\ldots .
$$

The quantum inequality projects onto the unperturbed common direction. It assumes actual energy levels are calibrated, including any anharmonic shifts over the occupied range. Do not infer calibration by fitting the same peaks being tested. If the classical meter noise depends on final energy beyond the residual bound, its characteristic factor may depend on the setting. This requires separate validation.

For independent launches a two-sided Hoeffding inequality for each component and a union bound give $|\hat S-S|\le 2\sqrt{\log(4/\alpha)/N}$ except with probability $\alpha$. For the single prescribed test with $\alpha=0.01$, $N=12000$, reject the calibrated continuous model above **0.825203**. Equating the margin to the sum of this radius and the radius at $\alpha=0.05$ gives a sufficient 4,266 launches for 95% power. [Calculation](resonance-design.csv). The stated coverage is conditional on the calibration bounds. Diagnostics and alternative settings are outside the decision.

Use a localized harmonic mechanical mode, random force selection after preparation, calibrated push amplitude, pulse area, damping, quadrature response and force reversal, and an independently characterized analog endpoint energy measurement. Test its gain between proposed rungs, saturation, missing readings and dependence on phase. The desired precision may not be achievable with an available instrument. A meter that rounds to rungs gives a false success. A source allowed to choose $z=-sd$ after learning the setting also gives a false success. An energy measurement implemented by a quantum number spectrometer cannot independently validate continuous-energy calibration. The test concerns a joint hypothesis and makes no claim of rejecting all classical descriptions.

## Numerical audit

[Code](resonance.py) · [Forces](resonance-force.csv) · [Solver refinement](resonance-refine.csv) · [Energy transitions](resonance-energy.csv) · [Final histograms including tails](resonance-readings.csv) · [Vector sums](resonance-angles.csv) · [Scores](resonance-test.csv) · [Plot](resonance_plot.py).

Solve the lab-frame canonical equations and interaction-picture Schrödinger equation independently by adaptive DOP853 and check against scalar force quadrature and the Laguerre formula. No rotating-wave approximation is used. Compare both force signs, initial levels 0 and 2, seven pulses, separate cutoff and time refinement. Ten levels fail for the doubled push at initial level 2, with probability error about 0.00115 in sum norm. At 36 levels and relative tolerance $2\times10^{-12}$ the reference checks are within $10^{-8}$. The largest classical second-difference error is below $3\times10^{-12}$. Doubling duration and halving peak leaves $\mu=0.25$. The held-out noninteger duration gives $\mu=0.4400713$ and a weak ceiling of 0.98233.

At nominal settings the simulation uses thermal mean 0.4, an offset of 0.137, seed 271000, and no missing samples. The quantum sampler propagates 24 initial columns at cutoff 64, checks both signs against each other and every column against the analytic prediction, and asserts that all sampled initial levels fit. The probability of a thermal draw above the included columns is $(2/7)^{24}$ per draw. The histograms retain the final readings, with the exact circular sums tabulated separately. The sample circular mean can exceed the population ceiling through sampling. A Gaussian classical example and quantum thermal example had driven mean changes 0.247 and 0.254 and variances 0.456 and 0.461, near the common targets 0.25 and 0.45. The difference of their final-energy scores was 0.787. The rounded and anticipatory controls crossed the threshold. These are synthetic records.
