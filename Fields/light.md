# 26B · What fixes the weight of a light wave?

[Plan](../RESEARCH_PLAN.md) · [Prior work and frozen comparisons](light-protocol.md) · [Code and data](README.md) · [Where classical action enters](../LocalPhase/README.md)

## An experiment to think about

Point a light meter at a beam, then reverse the sense of circular polarization. Imagine that for one turn direction the wave always registers three times as strongly as for the other. Is the difference in the light itself?

Consider a meter that responds both to a field and to how the field twists across a small neighborhood. The twist reverses for the opposite polarization. At any finite set of frequencies, a suitable combination of local derivatives can reproduce those gains exactly. A new frequency can expose the substitution.

![Two weights that agree at four signed wave numbers, their disagreement at a fifth, and the difference between fluctuations and response](light.png)

In this computed example the readings agree at signed wave numbers $-2,-1,1,2$. The sign labels circular polarization relative to the direction of travel. The two calculations predict 16.5 and 1.5 at $+3$. More measurements test this particular fit. Without an independent restriction on the detector, any finite list of positive gains can be fitted again.

**The distinction that matters.** A field can be measured locally even if those readings alone do not give a local formula for the energy that drives its motion. Require both the commutators and the generator of time translations to be local in the same free electric and magnetic fields, in the precise senses below. Then both circular polarizations at every frequency have a common strength. Causality alone permits many more choices.

**What this buys.** This is a conditional normalization result. It helps explain why one conversion factor could suffice for all freely propagating modes of a light field. It leaves its value free. We have already assumed the Maxwell equations, two polarizations, the oscillator algebra and positive-frequency waves. The same argument works for classical Poisson brackets. It cannot establish the size of an individual detector deposit, the existence of photons or a rule for choosing a detector.

## The field model

Use empty flat space, $c=\epsilon_0=1$ and the conventional relative units of $\mathbf E$ and $\mathbf B$. Let $k=|\mathbf k|>0$ be the angular wave number. Define the curl symbol $C=i\mathbf k\times$, transverse projector $\Pi=I-\hat{\mathbf k}\hat{\mathbf k}^\top$ and helicity projections

$$
\Pi_\lambda=\tfrac12(\Pi+\lambda C/k),\qquad \lambda=\pm1 .
$$

These satisfy $C^2=k^2\Pi$ and $C\Pi_\lambda=\lambda k\Pi_\lambda$. The sign refers to a rotation of the transverse components of a **traveling wave**. The underlying quarter-cycle phase operation need not be a physical polarization rotation.

Take the ordinary positive-frequency expansion with a possibly different normalization in each mode,

$$
\mathbf E^{(+)}(x,t)=
\sum_\lambda\int\frac{d^3k}{(2\pi)^3}
\sqrt{k\,a_\lambda(k)/2}\;\mathbf e_\lambda(\mathbf k)b_\lambda(\mathbf k)
e^{i\mathbf k\cdot x-ikt}.
$$

Here $\mathbf e_\lambda\mathbf e_\lambda^\dagger=\Pi_\lambda$, and $[b_\lambda(\mathbf k),b_\nu^\dagger(\mathbf k')]=(2\pi)^3\delta_{\lambda\nu}\delta^3(\mathbf k-\mathbf k')$. The other annihilator brackets vanish. Multiply each positive-frequency term by $-i\lambda$ for $\mathbf B^{(+)}$ and add the adjoints for the real fields. The magnetic sign follows from $\mathbf B=\hat{\mathbf k}\times\mathbf E$ on a plane wave.

The scalar weights $a_\lambda(k)$ have dimensions of action in this calibration. Assume they are positive almost everywhere, measurable, and give tempered equal-time covariances. No zero-frequency atoms, matter, extra longitudinal oscillators or central operator-valued weights are included. We impose translations and proper rotations, with no need to assume reflection or boost symmetry for the argument. Nonconstant weights need not represent a Lorentz tensor detector. We stay in a fixed frame.

### Result 1 · The exact freedom left by causal propagation

For this model the field strengths commute at spacelike separation **if and only if** there is a real polynomial $P$ nonnegative on the real line with

$$
a_+(k)=P(k),\qquad a_-(k)=P(-k)
$$

almost everywhere. The polynomial argument carries inverse length units, and its coefficients carry the corresponding powers of length. This is a two-polarization application of the [established support and polynomial results](light-protocol.md#prior-work).

**Proof.** At equal times the two electric fields commute, as do two magnetic fields. The mixed bracket $[\mathbf E_i(x),\mathbf B_j(y)]/i$ has spatial Fourier symbol

$$
 K(\mathbf k)=\sum_{\lambda=\pm1}\lambda k\,a_\lambda(k)\Pi_\lambda(\mathbf k).
$$

The positive- and negative-frequency contributions add here since $\Pi_\lambda(-\mathbf k)^*=\Pi_\lambda(\mathbf k)$. The constant case gives $K=a C$. This sign yields $\dot{\mathbf E}=\nabla\times\mathbf B$ for the usual positive generator.

Spacelike commutation means the equal-time distribution has support at the origin. A distribution supported at one point is a finite sum of delta derivatives, so $K$ must be polynomial in the three components. Conversely a polynomial $K$ gives equal-time contact terms. Maxwell evolution has finite propagation speed, so their time evolution stays inside the causal cone. More explicitly, the transverse components satisfy the wave equation, and the first time derivatives of the initial brackets are spatial curls of contact terms.

The polynomial matrix obeys $K(\mathbf k)\mathbf k=0$, hence its constant term vanishes. Restrict it to $\mathbf k=q\hat z$ and take the matrix element on $(1,i,0)/\sqrt2$, a curl eigenvector of eigenvalue $q$ even when $q<0$. The resulting polynomial vanishes at zero and equals $q a_{\operatorname{sign}q}(|q|)$. Dividing by $q$ gives the claimed $P$. For merely measurable weights the polynomial representative is rotation covariant by continuity, since each rotated polynomial agrees almost everywhere. For almost every radius it agrees with the original smooth angular expression on the entire sphere. Thus the restriction to an axis does not assume values of a measurable function on a null set. Positivity gives $P\ge0$ by continuity. Conversely the desired matrix is precisely $C P(C)$, a differential operator. This proves both directions.

Three consequences follow.

1. If both weights remain bounded at arbitrarily high wave numbers in the sense of a uniform upper bound, they must be the same constant. Exact scale invariance of dimensionless relative weights also suffices. Such a high-frequency condition is extra input.
2. Two different positive constants for opposite helicities fail. Their mean gives a curl, while half their difference multiplies $k\Pi$, which has a nonlocal kernel. A smooth Gaussian high-frequency cutoff also fails exact locality. A finite passband detector can have this response without making the underlying Maxwell field acausal.
3. A local derivative can distinguish helicities. In reference action units $P(u)=1+0.30u+0.045u^2$ is strictly positive. Its weights at $u=\pm2$ are 1.78 and 0.58. It is consistent with local field commutators. These weights grow at high frequency.

### Realizing every allowed polynomial with ordinary fields

A real polynomial nonnegative on the whole line is a sum $P=p^2+q^2$ of two real polynomial squares. Pair conjugate roots and split the even multiplicities of real roots in half to write $P=|p+iq|^2$. Absorb a positive reference action into the units. Take ordinary fields of unit weight and the differential operator $D=\nabla\times$. Form

$$
 E'=p(D)E+q(D)B,\qquad B'=p(D)B-q(D)E .
$$

These are local finite derivatives, still obey Maxwell evolution, and have mode factor $p(\lambda k)-i\lambda q(\lambda k)$ on the electric wave. The squared magnitude gives exactly $P(\lambda k)$. Mode phases can be absorbed into the annihilators. For a vacuum comparison this leaves every Gaussian field statistic of the specified weighted model unchanged. For prepared coherent beams the source phases must be transformed consistently. Laboratory derivatives over a finite aperture are approximations and require calibration.

For any finite distinct signed wave numbers $u_j$ and targets $w_j>0$, interpolate a real polynomial $p(u_j)=\sqrt{w_j}$. Put $q(u)=\epsilon\prod_j(u-u_j)$ with $\epsilon\ne0$. Then $P$ is strictly positive everywhere, matches every target, and corresponds to one such local readout. The [four-point example](light-fit.csv) uses $\epsilon=0.1$ and $w_j=1+0.5\,\operatorname{sign}u_j$. There is no finite exact identification from these gains without limiting the number or size of derivatives, the detector response or the field law independently.

### Result 2 · Local generation of time translations

Suppose, in addition, that the generator $G$ of time evolution in the convention $\dot X=[X,G]/i$ is a translation-invariant quadratic integral with constant coefficients and finitely many spatial derivatives **only of these fields** $X=(E,B)$. Symmetrize and normal order when necessary. We require the corresponding commutator as a quadratic-form identity on smooth finite-particle packets. A vacuum offset is irrelevant.

On the transverse subspace write the equal-time bracket and required evolution as

$$
 J_P=\begin{pmatrix}0&CP(C)\\-CP(C)&0\end{pmatrix},\qquad
 \dot X=J_1 X .
$$

Integration by parts writes the quadratic generator with a Hermitian polynomial matrix symbol $L(\mathbf k)$. Its equation is $J_P L X=J_1 X$. At nonzero wave number with $P(\pm k)>0$, transverse initial data are unconstrained apart from the two divergences. On this subspace, projecting the output of $L$ transversely must therefore give $\operatorname{diag}(P(C)^{-1},P(C)^{-1})$. Any longitudinal terms drop out.

Use the same fixed circular vector on the signed axis in just the electric block. Its matrix element of $L$ is a polynomial $l(u)$ satisfying $l(u)P(u)=1$. The equation holds as a polynomial identity, including across isolated exceptional zeros, since the matrix evolution identity extends by continuity. The only polynomial units are nonzero constants. Hence $P=a>0$. Conversely

$$
 G=\frac{1}{2a}\int :\!(E^2+B^2)\!:\,d^3x
$$

generates the required motion. The statement is about the spatial integral generating time translations. It does not require a bounded pointwise energy observable.

**What changed?** If the measured fields are derivatives of simpler fields, the ordinary generator can still be local in the latter. In the measured variables its reciprocal weight generally requires a spatial convolution. The [two-Hamiltonian construction](light-protocol.md#prior-work) in transverse potentials lies outside the premise. A local conserved integral alone is also insufficient. For the quadratic example, using the usual unweighted quadratic generator in the changed variables gives rates 1.78 and 0.58 times the prescribed rates at $k=2$. Conservation survives and the clock is wrong.

If the independently calibrated energy is $H=\int :\!(E^2+B^2)\!:\,d^3x/2$, then $H=aG$. In the free Fock representation $G=\sum_\lambda\int k\, b_\lambda^\dagger b_\lambda\,d^3k/(2\pi)^3$ up to a constant. Thus a one-quantum increase in a box mode has energy $a\omega$. The integer ladder comes from the assumed oscillator representation. Replacing $E,B$ by $\sqrt{\gamma}E,\sqrt{\gamma}B$ and $a$ by $\gamma a$ leaves $G$ and the wave equation unchanged. Furthermore $G$ alone does not determine which conserved quantity a calorimeter measures. The usual identification $a=\hbar$ still needs a calibration. Converting a field excitation into an irreversible record needs a separate interaction and detector theory.

## Independent checks and an observable comparison

### Correlations can remain when response vanishes

Gauge redundancy has been removed by working with the two transverse polarizations of the radiative Maxwell field. A vector potential can be changed by a gradient without altering the fields. Projecting a potential transversely involves an inverse Laplacian, so its bracket can have a long-range part even for ordinary fields. The curl in the physical electric–magnetic bracket removes this ambiguity. This is the distinction in [Bialynicki-Birula, Eqs. 4–5](https://arxiv.org/pdf/1412.2250).

Assume the oscillator vacuum and take the symmetrized electric covariance. In spatial Fourier space it is $\tfrac{k}{2}\sum_\lambda a_\lambda(k)\Pi_\lambda$. The magnetic covariance is identical. For $a_\lambda=a(1+\lambda\eta)$ the diagonal entry of either covariance is $ak\Pi_{ii}/2$ because the curl has zero diagonal. The diagonal mixed commutator divided by $i$ is $a\eta k\Pi_{ii}$. For any two real smearing functions and the same real component axis,

$$
 K_{ii}(f,g)=2\eta\,\operatorname{Cov}_0(E_i(f),E_i(g)).
$$

For the ordinary field $\eta=0$, vacuum fluctuations can correlate two separated readings while the commutator vanishes. Choosing a different state, for example a thermal oscillator mixture with occupation $n(k)$, multiplies the symmetric spectral covariance by $2n(k)+1$ for both helicities without changing the commutator. A classical oscillator ensemble with the same Gaussian quadrature variances reproduces these symmetric covariances too. A state with those variances in the continuum is understood through smeared observables. Causality alone does not prepare the vacuum.

### Two slabs

For a calculable example take a transverse periodic box and smear uniformly over its cross section with unit $L^2$ norm. Only longitudinal **wave vectors** remain, with both electric polarizations transverse. Use the line profiles of the [protocol](light-protocol.md#frozen-comparisons), measuring lengths in slab half-widths. This is a free periodic geometry with no edges in the transverse directions. No approximation of a finite open aperture is claimed.

Let $w(k)=|\int f(z)e^{-ikz}\,dz|^2/\pi$ on $k>0$, $A=(a_++a_-)/2$ and $D=(a_+-a_-)/2$. The two mixed brackets divided by $i$ and the vacuum covariance between the two electric readings are

$$
 K_{xx}=\int_0^\infty wkD\cos(kd)\,dk,\qquad
 K_{xy}=-\int_0^\infty wkA\sin(kd)\,dk,\qquad
 V(d)=\tfrac12\int_0^\infty wkA\cos(kd)\,dk .
$$

The sign of $K_{xy}$ uses $g(z)=f(z-d)$ with the electric probe first. Values below are in reference action and length units at $d=2.25$.

| Mode weights | $K_{xx}$ | $K_{xy}$ | $V(d)$ | $V(0)$ |
|---|---:|---:|---:|---:|
| Ordinary | 0 | 0 | −0.039196 | 0.888304 |
| Unequal constants | −0.039196 | 0 | −0.039196 | 0.888304 |
| Local derivatives | 0 | 0 | −0.036308 | 1.261391 |
| Gaussian damping | 0 | −0.043018 | −0.057236 | 0.255859 |

One component test misses the Gaussian's nonlocal response. The [numerical profiles](light-profile.csv) and [held-out checks](light-slabs.csv) include both components.

For an independent spatial check write $H(d)=\int f(z)f(z-d)\,dz$. Ordinary $K_{xy}=H'$. For the derivative example the brackets are $-0.30H''$ and $H'-0.045H'''$, supported on overlapping profiles. For unequal constants $K_{xx}$ is half the half-Laplacian applied to $H$. On disjoint slabs it equals

$$
 -\frac{1}{2\pi}\iint\frac{f(x)g(y)}{(x-y)^2}\,dx\,dy ,
$$

strictly negative for the chosen positive shapes. For overlap use the Hilbert transform of the profile derivative. Gaussian damping convolves $H'$ with $\exp(-z^2)/\sqrt\pi$. The covariance integrals use the same half-Laplacian on the original or differentiated profiles, or the derivative of Dawson's integral for the Gaussian.

[Direct wave integration and spatial checks](light.py) agree within $1.47\times10^{-12}$ in the final comparisons. The wave method uses $\hat f=768 N j_4(k)/k^4$ for $f=N(1-z^2)_+^4$ in the stated transform convention. [Refining integration order and cutoff separately](light-checks.csv) shows a false ordinary $K_{xy}=0.16564$ for a cutoff at $\pi$ at the primary spacing. A finer integration grid alone cannot remove that error. This is numerical agreement, with no experimental sampling error or rigorous enclosure implied.

[Direct mode construction](light_modes.py) uses 256 random oblique waves with independent phases at each orientation, seed 260002, four models and positive- and negative-frequency columns. The largest [absolute error](light-modes.csv) was below $1.81\times10^{-14}$ in the tested identities. We compare the full bracket, Maxwell frequency, inverse generator, derivative filter and diagonal covariance. The unnecessary inverse is never used as the wave dynamics. The incorrect unweighted generator fails in all three modified cases.

### A proposed simulator reading

Prepare the oscillator vacuum. Apply the displacement $U_\theta=\exp[-i\theta E_x(f)/\sqrt{V(0)}]$ and measure $B_x(g)/\sqrt{V(0)}$ by a calibrated quadrature measurement. The effective pulse area is specified in generator units. The bracket is a number, so conjugation shifts the mean by exactly $-\theta K_{xx}/V(0)$. The difference of unconditional means at $\theta=+1,-1$ is **0** in ordinary theory and **+0.08825** for the unequal constant weights. A classical Gaussian oscillator implementation of the same linear transformation predicts the same mean shift. The latter filter uses shared modes and is spatially nonlocal.

Interleave the two signs in both models. Independently calibrate the noise with blank shots, the relative mode weights and overlaps with known waves, and direct leakage between drive and readout using disconnected inputs. Require an absolute total bias bound of 0.002 per mean, including undetected, saturated or censored shots, and independent Gaussian readouts with standard deviation at most 1.1. These assumptions need verification. At 7,552 launches per setting, two simultaneous 95% contrast bands have half-width

$$
 \Phi^{-1}(0.9875)\,1.1\sqrt{2/7552}+0.004=0.0441233
$$

with $\Phi$ the standard normal distribution function. Reject the specified implementation if either contrast is outside its band. The other spacings, filters and components are diagnostic, with no extra confirmatory tests. Unverified bias or response assumptions make the result inconclusive. The shared-mode emulator tests its coupling model. It cannot show faster-than-light communication between laboratories. No experiment was performed.

## Decision

**Keep** the distinction between a local field readout and a local generator in those readings. It supplies a short reason why the normalization might be common. The ordinary derivation starts with a canonical bracket and the Maxwell energy. This argument trades the particular bracket strength for locality of both ingredients, while keeping the two polarizations and the oscillator construction. It supplies no empirical advantage or reduction to a single geometric premise.

**Drop** the claim that causal propagation fixes the photon amount. It fixes neither an absolute strength nor a count law. The [original time-space question](../TemporalPaths/minimum.md) remains separate. Locality constrains where an intervention can matter. It does not select one shortest history to erase all the others. The next useful step is to couple a field to a dynamical source and ask what fixes the measurable energy transfer, including the cost of preparing and switching the source.
