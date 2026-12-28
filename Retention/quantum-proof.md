# 31K · Same free quantum field experiment, different interior flux

[Explanation](quantum.md) · [Originality screen and prior equations](quantum-protocol.md) · [Transparent-body construction](light-proof.md)

## What is compared

Take two globally hyperbolic classical backgrounds g and $g'=e^{2u}g$ which agree in the common past and in an open exterior collar containing every source, clock, reference and readout operation. For the spherical example extend the common region to infinity. Work with the radiative free Maxwell field on trivial topology, no charge or magnetic flux sectors, vacuum constitutive relation, no response of the metric to the probes and no photons produced by the prescribed material currents. Use the same preparation on a common past Cauchy surface, including any external reference. Use identical, well-defined instruments coupled to gauge-invariant smeared fields in the collar, with the same initial detector data, private randomness and feedback rules. The backgrounds are classical alternatives.

**Claim.** Every finite joint record has the same probability distribution, including adaptive and reference-assisted observations. With equal priors on the two alternatives the maximum success probability is 1/2. This is finite equivalence of experiments on the specified observable algebra. It is stronger than an equality of mean counts or linear response at one point. It follows from the [prior conformal covariance results](quantum-protocol.md). It does not require that every observable in the interior, including renormalized local stress, be identical.

## Regularity of the example

The original [31J profile](light-proof.md) has a density slope change at the material surface and only two continuous derivatives at the switch. The mode calculation below uses those original coefficients. To apply smooth quantum field theory one can instead use the following explicit family of smooth histories.

1. Replace the baseline mass derivative $m'(r)$ inside the unit radius by $\chi(r)m'(r)$ with smooth $0\le\chi\le1$, one up to .9 and zero from 1 on. For example put $b(x)=e^{-1/x}$ for positive x, otherwise zero, and take $\chi=b(1-r)/(b(1-r)+b(r-.9))$. Integrate from zero, set $p_r=0$ and solve the same lapse equation normalized at infinity. Both histories use the same new exterior mass, slightly smaller than .1. Regularity at the center is unchanged.
2. The mass and radial lapse derivative agree with 31J up to .9. The lapse there changes by a common constant factor at least one, since reducing m reduces the integral of $\nu'$ from r to infinity. The lower bounds on f and N therefore persist. In the taper, $p_t=\rho r\nu'/2$ and $\rho\ge0$, so the DEC holds there too.
3. Convolve the time switch on the full line with a nonnegative normalized smooth bump of compact support, for example a multiple of $b(1-t^2/\delta^2)$ for $\delta=.01$. Translate the start if desired. The supremum bounds on the switch and its first two derivatives cannot increase. The same DEC estimate applies. At sufficiently early and late times the switch is exactly 0 and 1. The integrated flux and mass change at .5 in [31J](light-proof.md) depend only on the endpoint values and local f, so they are unchanged. Bounded positive lapse, a regular center, bounded conformal factor and asymptotically Euclidean complete spatial slices give a Cauchy time here. In particular causal curves cannot traverse infinite spatial distance in finite coordinate time.

This modification is for the smooth theorem. It preserves equality within each pair. It need not preserve a mode's absolute common scattering phase across different choices of taper.

## Why a retained partner cannot help

Use solutions of $d{*}dA=0$ modulo gauge with spatially compact data, or the corresponding reduced algebra with appropriate falloff. On the common Cauchy surface the symplectic form, up to overall sign convention, is

$$
\sigma(A_1,A_2)=\int_\Sigma(A_1\wedge {*dA_2}-A_2\wedge {*dA_1}).
$$

In four dimensions the star on two-forms is unchanged. So the field equations, gauge classes and symplectic form agree, as in [Dappiaggi & Siemssen, Corollaries 3.5 and 3.7](https://arxiv.org/pdf/1106.5575). The map is the identity on physical data. The Weyl multiplication law with phase $\exp[-i\sigma/(2\hbar)]$ in canonical displacement units is the same in both. Its normalization is **imported**. The same initial state on these data assigns the same expectation to every product of exterior field observables. No global choice of particle basis, pointwise field variance or globally implementable scattering unitary is needed.

The equality also holds for products tensored with external reference operators. Inserting the same collar interactions and pointer effects constructs the same measurement instrument at every step. Induct on the record prefixes using the same feedback map for each prefix. Unnormalized conditional states therefore agree, including their weights and the null result. This covers finite-duration photodetection modeled as exterior coupling, and arbitrary entangled input states in the stipulated sector. If a parameter labels this family, every record law is constant in that parameter and its statistical information is zero. A different preparation picked afresh using an interior clock, matter signal or background-specific vacuum could itself disclose the parameter.

## Three phase questions

* **Renormalized stress.** Do not infer an identically zero quantum trace from classical tracelessness. In the free theory the geometric trace anomaly is a local curvature contribution times the identity, up to the usual local renormalization freedom. See [Eq. (3) and following discussion](https://arxiv.org/pdf/1309.3435) and the [review near Eq. (3.13)](https://arxiv.org/pdf/0802.0658). A smooth compactly smeared scalar multiple of the identity has zero variance and commutes with all field observables. This explains the relation to [Downes et al., Eqs. (8.3) and (8.5)](https://arxiv.org/pdf/1611.05449). The algebra argument handles the finite change without integrating a formal infinite vacuum phase. Local subtractions can differ inside. At an exterior point both the field correlations and local geometry coincide. The conclusion does not cover the stress as a source in a self-consistent gravitational solution, nonfree charged loops or coupling to interior detectors.
* **Overall phase versus one arm.** In a unitary representation $e^{i\gamma}U$ and U act identically on every density operator, including half of an entangled state. Multiplication of one optical mode by a phase means the operator $e^{i\delta\hat n}$ on that mode. It changes relative phases between occupations and can be read against another path. A single field excitation split between paths still lives in one field theory on one background. A common vacuum phase multiplies both alternatives.
* **Controlled geometry.** A different apparatus could prepare a coherent superposition of two physical implementations with one branch acting by U and the other by V. In the ideal pure case its minus probability is $(1-\Re\langle U^\dagger V\rangle)/2$. If $V=e^{i\gamma}U$ it becomes $\sin^2(\gamma/2)$. The ordinary channels do not specify this $\gamma$. The action, source, controller, relative gravitational phases and environmental overlaps must be supplied jointly. This formula is a control on the interpretation, not a calculated anomaly signal. No coherent spacetime is prepared here.

## A finite optical calculation

Use the regular central solution of the [31J static Maxwell mode equation](light-proof.md#independent-checks-and-errors) with angular order L in an exterior-calibrated time coordinate. In the notation of that equation let $P=A\psi'/B$. For time convention $e^{-i\omega t}$ the ratio of outgoing to incoming radial characteristic amplitudes at the outer sphere is

$$
S=\frac{\psi-iP/\omega}{\psi+iP/\omega}.
$$

This is a local flux convention at the sphere. The angular potential can affect further propagation outside. With real regular central data $|S|=1$. Initialize at small radius $r_0$ with $\psi=1$ and $P=(A/B)(L+1)/r_0$ from the leading behavior $r^{L+1}$. The normalization cancels. [Two implementations](quantum-solver.csv) propagate in r by adaptive DOP853 and in $\log r$ by fixed-step fourth-order Runge–Kutta for $(\psi,rP)$. The largest central truncation difference against $r_0=.0001$ drops from .000123 at .01 to $1.26\times10^{-9}$ at .001. At .0001 the integration discrepancy falls from .00989 at 512 steps to $1.72\times10^{-7}$ at 8,192. Even the coarse comparison nearly cancels its common numerical error. Absolute propagation needs its own convergence test.

[All nine modes](quantum-data.csv) agree across the four geometries within $4.3\times10^{-15}$ at all refinements. Use $L=1,\omega=12$, with baseline $S\simeq .53561-.84446i$. Calibrate the exterior reference to the baseline before changing the interior. Let $z=S/S_{\rm base}$ times any injected extra phase factor. Apply a 50/50 real mode rotation, multiply the second mode by $-iz$, undo the rotation and read both outputs. The first-port fraction is $p=|1-iz|^2/4=(1+\Im z)/2$. Ordinary coherent fields give this power fraction too.

The [solver](quantum.py) exponentiates the number-conserving two-mode mixing generator on the six states of zero, one and two photons. It verifies unitarity and number conservation. A [complex entangled state](quantum-reference.csv) on these six states and a four-dimensional spectator has zero joint trace distance to within $10^{-9}$ for all geometries and either trial overall phase. The injected mode phase .12 rad instead gives distance .0854 for that input. The same table contrasts a separate coherently controlled operation. That column uses an assigned branch phase, without attributing it to gravity. Random state seed 3111003.

## Every record counts

Use one mode in the number mixture $(.03,.96,.01)$ and vacuum in the unused port. Model a narrowband lossless circuit with the calculated phase and an independent timing response. The time gates model an emulator after phase transfer. An exact monochromatic scattering mode has no such finite arrival envelope. A physical broadband comparison requires the measured spectral and temporal modes, reference delay compensation and a full transfer function.

Use [30L's calibrated model](../Absorption/lamps-proof.md#source-defects-timing-and-recovery) with live probability $l=.99$, optical efficiency .8, exponential jitter of mean 3 ns and independent dark rate $10^{-6}$ per ns. In a W ns gate let $\eta=.8(1-e^{-W/3})$, $d=e^{-10^{-6}W}$ and $G(x)=.03+.96x+.01x^2$. Require a calibrated repetition time long enough for independent recovery, for instance 1 microsecond only if verified. For n photons at one counter its no-click probability is $1-l+ld(1-\eta)^n$. The generating function gives

$$
a=l[1-dG(1-p\eta)],\quad b=l[1-dG(1-(1-p)\eta)],
$$

$$
c=l^2[1-dG(1-p\eta)-dG(1-(1-p)\eta)+d^2G(1-\eta)] .
$$

The four probabilities are $1-a-b+c,a-c,b-c,c$. The independent Fock-space calculation applies the two diagonal responses after recombination. Their [forecasts](quantum-count.csv) agree within $10^{-9}$ including 5, 10 and 20 ns gates.

| 10 ns gate | Neither | A only | B only | Both |
|---|---:|---:|---:|---:|
| Any of the four test backgrounds | .257386 | .369845 | .369845 | .002924 |
| With extra .12 rad on one arm | .257387 | .414313 | .325418 | .002882 |

There is no additional pairwise time cut. Record every trial with trigger, preparation, independent settings, counter readiness, times including infinity for misses, both outputs, and any ambiguous readout. Inspect unconditional local marginals and delay tails before coincidence summaries. No dependence on a remote setting is required. The code generates timestamps before forming counts, using the minimum of the dark time and the earliest accepted detection. The [reproducible table](quantum-test.csv) retains counts rather than storing every simulated timestamp. Seeds 3111001–2 reproduce the streams. All 24 category counts pass simultaneous two-sided 99% binomial checks. This is one common field and one interferometer. It is not a Bell test.

**One proposed decision.** Compare first-counter unconditional probability against baseline with 32,768 independent scheduled attempts per condition, randomly assigned with equal totals. Challenge a nonpositive ideal difference when the observed increase exceeds .0225. Use independent spectroscopy or phase scans on calibration pulses, reference stabilization, number contamination tests, blocked detectors, loss, timing and recovery checks. Require a total adverse bias bound of .002 including missing records, reference drift and mode mismatch. Any ambiguous trial counts against the desired decision. If coverage fails, stop the inference. Treat the .12 rad injection as a sensitivity control. Its predicted increase is .0444263. The two-sample Hoeffding bound $\exp(-n d_*^2)$ for adverse distance $d_*$ to the threshold gives size below $1.05\times10^{-6}$ and miss below $2.24\times10^{-6}$ for that shift. A null is expected with the specified change of geometry. A positive result would first challenge controls, the assumed optical response and the test-field approximation. No ideal discrimination power is possible between the prescribed geometries themselves.

## Judgment

The shortest explanation of the null is the invariance of one two-form and its symplectic pairing. An arbitrary smooth scale profile can remain invisible, even with every mode and an external reference. The counter illustration needs two mode coordinates, an input number distribution, a calibrated relative phase and the efficiency, jitter, dark and readiness parameters. Identical quantum predictions use the same oscillator algebra, action constant, state and probability law. There is no derivation of any of these ingredients. The geometric account saves a scattering calculation when comparing backgrounds. Its prediction about free light is exactly conventional quantum field theory. An observed change needs an independently specified interaction that breaks the scale symmetry.
