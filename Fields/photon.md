# 26D · What one photon can put into a resonator

[Plan](../RESEARCH_PLAN.md) · [Circuit and prior energy definition](source.md) · [Screen and frozen comparisons](photon-protocol.md) · [Reproduction](README.md)

## Two waves suffice for one question

Feed the oscillator through both lines. Send exactly one photon in the symmetric combination of the two inputs. Its frequency can be spread out. Adjust the pulse shape to store as much energy as possible at one chosen instant. How close can we get to storing it all?

**For the circuit in Note 26C, at a mean frequency equal to resonance, the maximum is 87.73% of the incoming mean energy.** The energy is temporary and will radiate away. The percentage compares averages over repeated preparations. It gives neither a click probability nor the energy of an individual click.

There is a simple way to compute the entire mean curve for a specified photon. Prepare a classical wave with the same energy spectrum and spectral phases. Replay it after turning every positive-frequency component by a quarter cycle. Take the average of the two energy curves. It equals the single-photon prediction for this linear circuit at every time. This quarter turn in the phase of a waveform is generally different from a fixed time delay.

![One-photon energy limits, two classical phase replays, and a homodyne statistic distinguishing preparations](photon.png)

**Where the picture fails.** One classical phase alone can exceed the one-photon limit. In the finite-band example above the two readings at time zero are 78.80% and 92.77%. Their average is 85.79%. An experiment that measures only the mean curve cannot distinguish an exact photon from a random-phase coherent state of mean occupation one in the same mode. A measurement of the distribution of the outgoing field can. [The proposed measurement](#an-instrument-that-can-tell-the-preparations-apart) uses the very same outgoing mode.

**Why the earlier 77.22% is different.** [Note 26C](source.md) gave the circuit one inverse resonance frequency to load from rest. An exact incoming one-photon state of finite mean energy cannot have a sharp start. Here we allow the entire past and include incident energy still to arrive in the denominator. The two numbers test different preparations.

## Model and observable

Use the same permanently connected, dispersionless, lossless shunt LC with two equal lines. The incident state is defined on the scattering vacuum. Its one-particle amplitudes have positive physical frequency. Take $\Omega$ as frequency unit, $1/\Omega$ as time unit and $a\Omega$ as energy unit, where $a$ is the assumed action scale. Set $y=\gamma/\Omega>0$ and let $\nu=\omega/\Omega$. The read time is zero by choice of origin. Let $\beta(\nu)$ be the complex even-channel single-photon wavefunction and set

$$
 \int_0^\infty|\beta|^2\,d\nu=1,\quad e=\int_0^\infty\nu|\beta|^2\,d\nu,\quad
 g(\nu)=\sqrt{\nu/e}\,\beta(\nu).
$$

Then $\|g\|_2=1$ and $\int |g|^2/\nu=1/e$. For two independent input channels, sum these norms over their even and odd components. One photon in the even mode means one quantum shared coherently across the two paths.

The reading is the difference of the mean bare oscillator energy and its stationary vacuum value, evaluated with the same regulator before taking the limit. The [unsubtracted bare energy diverges](source-cost.md#high-frequencies-and-the-vacuum). Finite detector bandwidth and any actual energy measurement must be modeled separately. No rotating-wave approximation or analytic continuation to negative physical photon energies is used.

### The two response rows

The causal circuit impulse response in energy coordinates for the even channel is $h(t)=\exp(At)B$ for $t\ge0$, with the dimensionless $A,B$ of [26C](source.md#the-geometry-of-loading). Its transform divided by $\sqrt{2\pi}$ is

$$
 m(\nu)=\sqrt{2y/\pi}\,\frac{(1,-i\nu)^t}{1-\nu^2-2iy\nu}.
$$

Write $z(t)=\int_0^\infty m(\nu)g(\nu)e^{-i\nu t}\,d\nu$. In the normalization of [the line field](source-cost.md#domain-and-normalization), the annihilation part of the oscillator coordinate acting on the incident photon gives $\sqrt{e/2}\,z_i(t)|0\rangle$. Expanding the square removes the vacuum contraction. Terms with two annihilators or two creators have zero expectation in a number state. Thus the excess energy divided by $e$ is

$$
 R(t)=\|z(t)\|^2 .
$$

These integrals converge since the two response rows and $g$ are in $L^2$. The real classical input $\sqrt{2}\Re[e^{i\theta}\int_0^\infty g(\nu)e^{-i\nu t}\,d\nu/\sqrt{2\pi}]$ has unit energy for any $\theta$. Its coordinates are $\sqrt{2}\Re[e^{i\theta}z(t)]$. Averaging their squared lengths at angles $0,\pi/2$ proves the opening picture. It also proves $R(t)\le1$ by classical energy balance. A diagonal photon-number mixture with mean one in the same mode gives the same result, since only the one-body correlation remains. Neither a general squeezed state nor a nonlinear detector is covered.

A single photon's incident energy density is the modulus squared of the positive-frequency amplitude times its mean energy. A nonzero such amplitude cannot vanish on a time interval by uniqueness of Hardy-space boundary values. Its squared modulus need not itself have one-sided frequency support. This is the relevant localization restriction in [Gulla and Skaar](photon-protocol.md#literature-checkpoint). There is no unannounced signal from a source switched on later. The scattering state already has tails. A source with a strict turn-on and additional photon sectors is a different preparation.

## The upper envelope without fixing the mean

Rotate the voltage row by $i$, so the column $r(\nu)=\operatorname{diag}(1,i)m(\nu)$ has two real positive numerators over the same complex denominator. Define $M g=\int r g$. The two-by-two Gram matrix is

$$
 K_0=MM^\dagger=\int_0^\infty r r^\dagger\,d\nu=
 \begin{pmatrix}1/2&b\\ b&1/2\end{pmatrix}.
$$

The diagonal entries follow from $\int_0^\infty h(t)h(t)^t dt=I$ and Parseval for real rows. The off-diagonal integral, with $x=\nu^2$, gives

$$
 b=\frac{y}{\pi}\int_0^\infty\frac{dx}{x^2+(4y^2-2)x+1}
 =\frac{1}{\pi}
 \begin{cases}
 \arccos(y)/\sqrt{1-y^2}&0<y<1,\\
 1&y=1,\\
 \operatorname{arcosh}(y)/\sqrt{y^2-1}&y>1.
 \end{cases}
$$

Complete the square for $y<1$ or factor the denominator for $y>1$. At critical damping the denominator is $(x+1)^2$. The top eigenvalue $R_{\rm sup}=1/2+b$ is strictly below one for every positive $y$ by strict Cauchy–Schwarz between independent rows. It approaches one at weak coupling and one half in the large-damping limit. Exactly zero coupling admits no loading.

**No normalized photon attains this envelope.** Equality requires $g$ proportional to $r^\dagger(1,1)^t$, up to a common phase. This function has a nonzero limit at zero, so $\int |g|^2/\nu$ diverges. Cutting off a neighborhood of zero and normalizing gives physical photons with fractions approaching the envelope, but their mean energies tend to zero. At $y=0.4$ the envelope is 90.2623%. An apparent equality in the tables is addressed below.

The unrestricted two-sign frequency calculation would give the identity Gram matrix by Parseval and hence unit transfer. This is a useful classical control. A mathematical envelope in a memory model can have both signs of **detuning**. Extending that argument to negative absolute photon frequencies is unjustified. The [rising exponential result](photon-protocol.md#literature-checkpoint) and the present limit concern different equations and observables.

## The sharp fixed-energy solution

For each $s>0$ define $w_s=\nu/(\nu+s)$ and $K_s=\int w_s r r^\dagger d\nu$. Denote its largest eigenvalue by $\lambda_s$ and the corresponding real positive unit vector by $v_s$. The off-diagonal is positive, so the top eigenvalue is simple. Then

$$
 \boxed{R_{\max}(e)=\min_{s>0}(1+s/e)\lambda_s .}
$$

This formula requires a two-dimensional eigenvalue calculation and a scalar search. It applies at every finite $e>0$ with the spectrum unrestricted on $\nu>0$.

**Upper bound.** Factor the mapping as $(M\sqrt{w_s})(g/\sqrt{w_s})$. The squared operator norm of the first factor is $\lambda_s$ and the squared input norm is $1+s/e$. The odd input, if included, has zero response, so the bound still holds. For illumination from only one physical line the operator is reduced by $1/\sqrt2$, halving the optimum.

**Attainment.** Set $f_s=w_s r^\dagger v_s$, $N_s=\int|f_s|^2$ and $J_s=\int |f_s|^2/\nu$. Then $N_s+sJ_s=\lambda_s$. The trial mode $g_s=f_s/\sqrt{N_s}$ attains equality at $e_s=N_s/J_s$. Equivalently $\beta_s=f_s/\sqrt{\nu J_s}$ is normalized and has that mean. It contains only the even input. At small $\nu$, $\beta_s=O(\sqrt\nu)$, and at large $\nu$ it is $O(\nu^{-3/2})$. The mean is finite. Its second energy moment diverges logarithmically in the ideal continuum, which limits the interpretation of an experimental optimum.

**Why all energies occur.** Both integrals vary continuously for $s>0$. As $s\downarrow0$, the leading eigenvector tends to $(1,1)^t/\sqrt2$ and $N_s$ tends to $R_{\rm sup}$. Fatou's lemma gives $J_s\to\infty$. For large $s$, the first diagonal and cross entry of $K_s$ are $O(1/s)$ since $\nu |r_1|^2$ and $\nu|r_1 r_2|$ are integrable. The second diagonal is of order $\log(s)/s$, by splitting at 1 and $s$ and using $|r_2|^2$ comparable to $\nu^{-2}$ above a fixed large frequency. Thus $v_s$ tends to the second coordinate. On $s<\nu<2s$ the two numerators add, so $N_s\ge c/s$ for some $c>0$. Since $sJ_s\le\lambda_s$, we have $J_s/N_s=O(\log(s)/s)$. Hence $e_s$ ranges from zero to infinity. For any prescribed $e$ choose a crossing. The upper bound there is achieved, proving the minimum formula without assuming a unique root.

For the primary example $s=0.22534898$, $v_s=(0.666914,0.745135)$, giving 87.72944% with both inputs and 43.86472% with a single input. A purely odd input gives zero. The flux and voltage at the optimum are in quadrature as complex amplitudes. The phase is doing work in state space, without privileging a ray that took the shortest time.

## Numerical attempts to break the bound

| Damping $y$ | Supremum over energies | Best at $e=1$ | Best at $e=2$ |
|---:|---:|---:|---:|
| 0.1 | 0.970474 | 0.962400 | 0.558326 |
| 0.4 | 0.902623 | 0.877294 | 0.631701 |
| 1 | 0.818310 | 0.774929 | 0.649275 |
| 1.5 | 0.774007 | 0.723264 | 0.636012 |

* [Continuum calculation](photon.py) and [results](photon-optima.csv) use log-frequency integration and the norm and inverse-frequency moments. [The envelope](photon-limits.csv) agrees with the direct integral within $4.5\times10^{-16}$ in these checks. The improper integrals in the code use finite log limits. Numerical agreement is evidence, not a proof of interval accuracy.
* **Apparent equality.** At $y=0.1,e=0.5$ the rounded result coincides with the unattainable envelope. [An independent partial-fraction evaluation](photon_precision.py) integrates each rational moment using its simple poles $p_j$ and residues $c_j$. The integral is $-\sum c_j\log(-p_j)$ since $\sum c_j=0$. At 40 and 65 digits the [gap](photon-precision.csv) was $5.80026\times10^{-16}$. Finite precision was hiding a strict inequality.
* [Independent optimization](photon_check.py) solves the frequency-domain circuit equations separately for each input bin, aligns the phases of the two rows and uses constrained nonlinear optimization over **all bin amplitudes** with two equality constraints. It does not use the scalar multiplier to choose those amplitudes. The [finest result](photon-independent.csv) is 0.87729424, within $1.45\times10^{-7}$ of the primary bound. Refining the step at a fixed range and widening the range at a fixed step test different errors. A numerical maximization alone could miss a better solution.
* **Bandwidth and history.** Truncating the primary wave to $0.1\le\nu\le10$ and renormalizing gives mean energy 0.98772. This is one feasible waveform, with no optimization claim for that band. [Time-domain integration](photon-replay.csv) of the two real drives agrees with the direct spectral result within $10^{-12}$ at the finest settings at zero. Starting just 12 time units before the reading produces a $2.27\times10^{-4}$ error. The [traces](photon-trace.csv) away from the chosen instant illustrate the replay. They are not independent trials.

## An instrument that can tell the preparations apart

The scattering network sends each input mode to a known, norm-preserving output mode. Collect both directions coherently. Calibrate a matched local oscillator on independent weak pulses, including the scattering phase. On different trials send an exact photon or a uniformly phase-randomized coherent pulse with mean occupation one in that same mode. A mode-matched homodyne receiver records the signed quadrature $X=b+b^\dagger$ in vacuum standard deviation units. This is a measurement of the outgoing pulse after it leaves the circuit. It does not measure instantaneous bare energy or determine the path taken.

Model overall loss and imperfect mode matching as a beam splitter of transmissivity $\eta$ with vacuum in the unused input. Both preparations give $\langle X^2\rangle=1+2\eta$. As specified in the [protocol](photon-protocol.md), average $\cos(2X)$ over all trials. More generally the two characteristic functions are

$$
 \chi_1(k)=(1-\eta k^2)e^{-k^2/2},\qquad
 \chi_{\rm rand}(k)=J_0(2\sqrt\eta k)e^{-k^2/2},
$$

where $J_0$ is the ordinary Bessel function. The first follows by mixing the vacuum Gaussian and its $X^2$-weighted single-photon density. The second averages a Gaussian shifted by $2\sqrt\eta\cos\theta$ over uniformly distributed phase. These are standard homodyne predictions. Independent Gaussian quadrature and a phase grid check them in [the meter table](photon-meter.csv).

At $\eta=0.8$ both variances are 2.6. The two means of the bounded score are **−0.29774** and **−0.05272**. With 2% vacuum, 96% one photon and 2% two photons the mean moves to −0.28388 even though the mean number is unchanged. With zero efficiency both means reduce to $e^{-2}$. The score distinguishes the specified preparations, with no unique identification among arbitrary mixtures.

Randomize preparation order and acquire 5,478 independent launches per setting. For two means in $[-1,1]$ the simultaneous 95% Hoeffding radius is $\sqrt{2\log(80)/5478}\le0.04$. With independently verified total bias at most 0.01 per mean, reject the associated preparation-plus-receiver prediction if either discrepancy exceeds 0.05. Include source purity, timing jitter, mode leakage, gain errors, saturation and all missing trials in that bias budget. Test the vacuum scale and receiver linearity separately. If the calibration fails, report the sensitivity limit. The diagnostic mixtures and other circuit settings are outside this family. No laboratory data were taken.

## Decision

The simplified calculation for **mean storage** needs two real waveform replays and the same circuit parameters as ordinary field theory. The optimization reduces a continuum to two state coordinates and one scalar parameter. The quantum input still requires a complex spectral mode, one-particle normalization, the relation between energy and frequency and the vacuum subtraction. The homodyne comparison adds a measurement law and a calibrated efficiency. This is a conditional bound for a linear model, with priority unresolved and no departure from quantum theory. The phase geometry helps compute a mean. It does not explain why the receiver produces the single-photon quadrature distribution.

The next question is whether a detector confined to a bounded interval can recognize a photon perfectly while remaining silent on vacuum. Check what an ideal mode projection implicitly assumes about access to the rest of the wave.
