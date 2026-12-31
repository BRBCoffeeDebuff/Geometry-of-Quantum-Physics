# 36O · Recovering discard from one stable operation

[Read first](attenuate.md) · [Screen and design](attenuate-protocol.md) · [Tests](attenuate-check.md)

## Statement without photon counts or a state representation

Work first on one complex mode, $d\lambda=d^2z/\pi$, with the continuous displaced quiet functions $0\le Q_X(z)\le1$ of [36N](area-proof.md). No prior assumption that they integrate to any finite value. Set $g(z)=e^{-|z|^2}$. Assume the following.

* Vacuum has response $g$, ordinary waves have translates of $g$, independent preparations multiply their joint quiet functions and passive mixing rotates the arguments. All launches have joint on/off records with remote-setting-independent marginals. Conditional preparation by a quiet outcome is allowed and the resulting normalized signal obeys the same assumptions.
* Classical randomization acts by ordinary averaging, including a unit-variance circular Gaussian displacement and mixtures of waves. It will suffice to use wave mixing laws with Gaussian tails in the proof. Displacements $D_u$ are physical preparation controls with $Q_{D_u X}(z)=Q_X(z-u)$.
* A specific attenuation $L$ keeps one output of a splitter of fixed power transmission $0<T<1$, with the other input blank. It acts on mixtures without access to the randomizer. As a physical operation it carries a displacement into a displacement reduced by $\sqrt T$. This equality holds for the retained preparation in subsequent uses of the device. For each fixed input the response after $n$ passes converges pointwise to the vacuum curve $g$ as $n\to\infty$. No rate or uniformity over inputs is assumed.
* **Substitution under one loss operation.** If $Q_X=Q_Y$ at all settings, then $Q_{LX}(0)=Q_{LY}(0)$. This refers to normalized preparations, including mixtures. It is implied by the proposed continuity at the origin under uniform convergence of scans, by using a constant sequence. Pointwise sequential continuity also suffices. No continuity of this functional will be needed beyond exact substitution.

**Conclusion.** Every quiet function has integral one. The rule for ignoring ports follows. One pass necessarily acts on quiet functions by the ordinary Gaussian integral below. This gives the [36M reconstruction](silent-proof.md) on one mode, and on arbitrary finite mode number with its stated additional source and network assumptions. The optical law for an unobserved output is being inferred. The existence of actual binary records and the other control assumptions have not been derived.

## 1. Transfer equality to the entire output curve

Apply the substitution premise to $D_u X,D_u Y$ for every $u$. By covariance, the points $-\sqrt T u$ exhaust the output plane. Thus equal curves remain equal after one pass, and by iteration after each finite number of passes. This step uses displacement covariance of the **retained preparation**, stronger than covariance of just the all-quiet event in the two-output experiment.

If $Q_X$ vanished identically, it would agree with each translate. Equality after $n$ passes would make the response invariant under all translations by $T^{n/2}u$, hence constant. Its pointwise limit could not be $g$. Thus a zero function is excluded.

## 2. Proportional normalized curves must have the same scale

Suppose $Q_Y=A Q_R$ for two actual normalized preparations and $0<A<\infty$. For any $u$ form the classical mixtures
$$
X_1=\frac{Y+A D_u R}{1+A},\qquad X_2=\frac{D_uY+A R}{1+A}.
$$
Their quiet curves agree exactly. By step 1 and linearity only in **classical probabilities**,
$$
F_n(z):=Q_{L^nY}(z)-A Q_{L^nR}(z)=F_n(z-T^{n/2}u).
$$
For each fixed $n$ this holds for all $u$, so $F_n$ is constant. Equality for $u$ in a neighborhood of zero is enough for this step by chaining translations. Take the pointwise limit at two fixed settings. The limit $(1-A)g(z)$ can only be constant for $A=1$.

The broad reference contemplated in the protocol is unnecessary. This exchange uses positive weights in two normalized mixtures, never a signed physical input. No interchange of the limit over $n$ with one over the input energies is involved. The equality of the two entire curves is essential.

## 3. Generate proportional curves

Suppose first $0<A=\int Q_X\,d\lambda<\infty$ and that the mixing law below is available. Displace $X$ randomly with density $g$ to make $Y$. Prepare ordinary waves at random amplitudes with density $Q_X/A$ to make $R$. Then
$$
Q_Y=g*Q_X=A Q_R.
$$
This follows by commutativity of scalar convolution. The probability distribution for $R$ is specified using the mathematical normalization $A$, without assuming the quiet scan itself can be used as a measurement with outcomes $z$. Step 2 gives $A=1$. For the next step it suffices to apply this argument to scans bounded by a constant times a decaying Gaussian.

## 4. A finite filter removes the tail assumption

Using the **same** splitter, let the retained setting be $z$ and the other setting be $w$. The all-quiet probability is
$$
J(z,w)=Q_X(\sqrt T z+\sqrt{1-T}\,w)\,
g(\sqrt{1-T}\,z-\sqrt T w).
$$
For each fixed $z$, $J$ has a Gaussian upper bound in $w$. Since $Q_X$ is nonzero, some $w$ gives $J>0$. The probability $p(z)=Q_{LX}(z)$ of retained silence is at least that value, independent of $w$. Conditional on that result the second port has quiet function $J(z,w)/p(z)$. It falls within step 3. Hence integrating this conditional curve gives one. Changing variables in its numerator proves
$$
Q_{LX}(z)=(K_T Q_X)(z)
=\frac1{1-T}\int Q_X(x)
\exp\!\left(-\frac{|z-\sqrt T x|^2}{1-T}\right)d\lambda(x).
\tag{1}
$$
This obtains the known attenuator formula **before** knowing that $Q_X$ is integrable. It also gives the quantitative continuity $\|K_TQ_X-K_TQ_Y\|_\infty\le T^{-1}\|Q_X-Q_Y\|_\infty$, since the kernel integrates to $1/T$ in the input coordinate. This is the reverse check of the proposed continuity premise.

Convolving Gaussians adds the independent variances as $(1-T)+T(1-S)=1-TS$, giving $K_TK_S=K_{TS}$. Nonnegativity permits Tonelli even without an initial area bound. Thus
$$
(1-T^n)\,Q_{L^nX}(0)
 =\int Q_X(x)e^{-T^n|x|^2/(1-T^n)}\,d\lambda(x).
$$
The left tends to one by reset. The right increases to $\int Q_X\,d\lambda$ by monotone convergence, ruling out infinite area. [Conditional integration](area-proof.md#what-suffices-for-the-marginal-law) now gives the full rule for discarding ports under the same closure.

Conversely if that rule holds, integrating $J$ gives (1) directly. For normalized $Q_X$, dominated convergence at fixed $z$ gives the required reset, and the supremum bound gives substitution. Thus under the remaining assumptions the two replacement conditions jointly have the force of the integral rule. They are separate apparatus questions. No general proof of them from geometry alone is claimed.

## Why both conditions matter

* **Keep reset, drop substitution.** Let the unaddressed orthogonal mode of [36N](area-proof.md) suffer the same ordinary loss as the addressed one. All finite-energy inputs approach vacuum. The two mixtures in [the test](attenuate-check.md) have equal original scans and unequal outputs. Thus substitution is a real assumption.
* **Keep substitution, drop reset.** Supplement each port by a hidden classical complex amplitude $b$ that rotates among ports by the same passive unitary. Its on/off meter always clicks if $b\ne0$ and otherwise measures the visible quantum mode normally. Allow ordinary mixtures, correlations and conditional preparations. All-quiet products transform correctly because the whole hidden vector vanishes exactly when its unitary rotation does. Displace only visible amplitudes. A blank auxiliary has $b=0$. After any nonzero transmission a nonzero $b$ remains nonzero. Only the subensemble with $b=0$ contributes to either incident or output silence, and on it (1) holds. Thus the map of quiet curves obeys even the supremum bound. Yet the area can be any probability of a zero hidden amplitude. Repeated passes never erase the hidden trigger. This artificial detector has a discontinuous response to hidden amplitude at zero. It is a logical control with continuous scans in the available displacement, not an ordinary finite-sensitivity counter.
* **Drop nontrivial transmission.** The identity preserves scans and fails reset on general inputs. Complete replacement by vacuum satisfies reset and equality even in the hidden-mode model. The division by $\sqrt T$ and the Gaussian cutoff in the proof require the stated open interval.
* **Limit the experiments.** The one-mode theorem uses all available mixtures and conditioned states. Restricting the calibration to wave inputs, or checking only that an attenuator has the expected mean output power, leaves step 2 untested.

The forward result agrees with familiar phase-space optics. The converse trades an integral over all displacements for an exact substitution rule and a limiting statement. Neither fixes the physical scale of displacement or action.
