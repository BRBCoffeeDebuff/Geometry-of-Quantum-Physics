# 23D · How much momentum spread can four pixels guarantee?

28 December 2026 · [Research record](README.md) · [Literature and test design](pixel-protocol.md) · [Previous result on shortest paths](time.md)

A camera sees the bright center of a beam. Some light lands outside its frame. A second instrument, a lens followed by a much wider detector, can separate the directions in which the wave travels. How narrow can that second picture be?

A narrow bright patch usually means a wide range of directions. There is a trap in using the first picture. If we discard the missing light, we invent two abrupt edges. Those edges would send light in directions that the original beam may never have contained.

**Four pixels and one total for the escaped light already give a useful answer.** Measure distances in units of the original Gaussian beam's root-mean-square width $w$. Measure spread in the transverse wave number in units of $1/w$. The corresponding quantum momentum spread is obtained by multiplying by an independently supplied unit of action.

| Reading | Left outer | Left inner | Right inner | Right outer | Outside both ends |
|---|---:|---:|---:|---:|---:|
| Fraction of incident power | 14.988% | 19.146% | 19.146% | 14.988% | 31.731% |

The four equal bins cover $[-w,w]$. These are theoretical bin integrals rounded for display. The full flat-phase wave has spread **0.50000**. Keeping the outside total guarantees at least **0.46786**. Throwing that power away and normalizing the image to one would give a false lower bound of **1.36268** for the original beam.

![Four pixels, the limit of improved resolution with the same finite frame, and two spectra of the same intensity profile.](window.png)

The middle panel tells us something else. Even infinitely many pixels in that same frame can guarantee only **0.48395** from this information. A wave with exactly the same central image and more gradually shaped tails can achieve that value. To improve this guarantee further, measure outside the frame. The right panel shows why even perfect position data need not determine the spread. Curving the wavefront changes the second picture while leaving the first alone.

## The rule an instrument can use

Let $p_1,\ldots,p_m$ be the absolute probabilities in consecutive bins of width $h$ on a line. Let $R=1-\sum p_j$ be the known fraction outside the frame, with no split between left and right supplied. In this note $R$ is missing spatial probability, unrelated to the earlier minimum-adjustment score. Put $E=p_1+p_m$, counting the one bin twice when $m=1$. Compute

$$
B_*=\sum_{j=1}^{m-1}\sqrt{p_jp_{j+1}}+\sqrt{R(R+E)},\qquad
\boxed{\quad \Delta k\ \ge\ \frac{\arccos B_*}{h}.\quad}
$$

The first term asks how similar the image would look shifted by one pixel. The second gives unobserved light the most favorable distribution possible for making the images look alike. A visibly changing picture requires motion through distinguishable states. The spread of wave numbers limits that motion. Here the shortest distance has a useful role as a **lower bound** on actual motion.

For the example a coarser calculation, combining all comparisons involving unknown pixels into one outcome, gives only 0.14263. The stronger rule uses the fact that the two images are translations of the same distribution. It needs no separate measurement after displacement if translation covariance and the pixel calibration are established.

**Scope.** The exterior term is exactly optimal for this shift overlap. At finite resolution the resulting spread bound need not be optimal among all possible methods. For a single bin containing all the probability the formula gives $\pi/(2h)$. The sharp bound is $\pi/h$, by the lowest Dirichlet mode of an interval. The two answers differ by a factor of two. Under refinement on the *same* frame our rule does converge to the sharp result for the information that survives at infinite resolution.

## What a physical test needs

Use a scalar paraxial beam in one transverse coordinate with a controlled Gaussian waist. Measure the near-field image and the calibrated angular spectrum on repeated preparations. A relay lens with calibrated magnification fixes $h$. In the paraxial Fourier plane with focal length $f$ and wavelength $\lambda$, the transverse wave number is approximately $2\pi x_f/(\lambda f)$ at displacement $x_f$. Check aberration, aperture, polarization, focal length and mapping with known angular references. A quantum particle on a line has the same comparison after independent momentum calibration. This analysis makes no assumption of a sharp three-dimensional photon position operator.

Use an incident monitor and guard detectors for the missing light. Characterize dead pixels, background, finite point spread, vignetting and nonlinearity. A known shift-invariant smoothing kernel simply gives a less discriminating translated measurement, so the overlap argument still works. The sharp continuum statement below refers to the actual density. A field-dependent response can invalidate even the shift comparison. A blocked or cropped beam is a changed preparation. Record every scheduled exposure.

**Proposed rejection rule.** The primary comparison tests $\Delta k\,w\le0.40$ using only the four near-field bins and one outside total. This numerical null and the trial budget are a proposed design following the calculation. Use 100,000 independent exposures giving five fractions each in $[0,1]$. The five coordinates of an exposure may be dependent. Require a deterministic 0.001 bound per fraction for residual systematics, including registration, and a separate relative 0.001 upper tolerance on pitch. With simultaneous 99% Hoeffding coverage the absolute radius for each mean is

$$
e=\sqrt{\log(1000)/(2\cdot100000)}+0.001=0.006877\ \text{approximately}.
$$

For each pair of adjacent square-root intervals use their minimum possible separation. In the edge term of the chord formula below use the lower endpoints for the two bin probabilities and the upper endpoint for $R$. Divide by the maximum pitch. Reject the null only if this lower limit exceeds 0.40. At the nominal fractions the projected limit is **0.43457**. [Other budgets](precision.csv) illustrate sensitivity, with only one primary comparison. Establish the calibration bounds independently or allocate coverage error to them. If the recorded fractions are noisy unbounded estimates this particular confidence rule needs replacement.

For a direct challenge to the common wave model one would also need a credible **upper** bound on spectral spread below the position-based lower bound. A finite Fourier camera alone cannot give this. For example, with independently verified support $|k|\le K$, an upper bound on the expectation of $(k-k_0)^2$ for a fixed reference $k_0$ follows by using its largest value in each spectral bin, and $(K+|k_0|)^2$ for missed power. This upper-bounds variance. Allocate the joint confidence budget across both instruments if making that test. A discrepancy would first test the transfer optics, coverage, calibration and assumed scalar state. No new distinction between coherent optics and quantum probabilities is predicted.

## Mathematical appendix

### 1. From finite paths to a continuous coordinate

A finite matrix commutator has trace zero and cannot equal $\mathrm i\kappa I$ with nonzero $\kappa$. A sequence of increasingly many paths needs physical assumptions connecting the different resolutions. Here is a sufficient construction, using established [step-function embeddings](pixel-protocol.md).

1. Tile a homogeneous real line with intervals of width $h_0 2^{-r}$ for integer $r\ge0$. At a given scale allow finite superpositions of orthogonal cell modes as in [23B](pairs.md). Assume nested preparations across arbitrarily wide finite frames, and one scalar reference mode per cell.
2. A coarse reference wave prepares the two finer child modes in an equal, in-phase coherent superposition. This is an isometric embedding into the finer space. Coarse **measurement** probabilities instead add the two child weights for every state. These are different requirements. Mere pixel subdivision supplies no coherent embedding.
3. Complete the union in the Hilbert norm and assume no additional sector. A cell vector on interval $I$ maps to $\mathbf1_I/\sqrt{|I|}$. This respects the embeddings exactly. Finite dyadic step functions are dense in $L^2(\mathbb R,dx)$ by approximating continuous compactly supported functions, so the completion is that space. The scalar product and position probability $\int_A|\psi(x)|^2dx$ follow first on dyadic sets and then on Borel sets by countable additivity. Use ordinary normal mixtures, i.e. positive trace-class states of trace one.
4. A calibrated dyadic displacement maps the cell references to translates without relative phases in a common frame. On sufficiently fine steps this gives $U(a)\psi(x)=\psi(x-a)$. Translates are norm-continuous there by overlap of intervals, then on every state by density and unitarity. Thus they extend uniquely to a strongly continuous real translation group.

The infinite line, equal in-phase splitting at all scales, norm completion, countable probability additivity and calibration of translation are physical or mathematical inputs. One could allow a separate unresolved polarization at each position. One could also choose the embedding that places each coarse mode in just its left child. For such a repeatedly localized basis state every nonzero small dyadic shift leads to an orthogonal state. Continuity at zero fails. A finite analyzer cannot decide all those premises.

### 2. Operators, units and boundaries

With Fourier convention $\widehat\psi(k)=(2\pi)^{-1/2}\int e^{-\mathrm ikx}\psi(x)\,dx$ extended by Plancherel, translation multiplies the transform by $e^{-\mathrm ika}$. Its self-adjoint generator $K=-\mathrm i\,d/dx$ is defined on $H^1(\mathbb R)$, the square integrable functions with square integrable weak derivative. Position $X$ multiplies by $x$ on $\{\psi:x\psi\in L^2\}$. The physical assignment $P=\kappa K$ requires an independently supplied positive action scale. Spatial frequency is in inverse length. This generator concerns displacement, distinct from the angular frequency generator of [23C](time.md).

Multiplication by $V(b)=e^{\mathrm ibx}$ gives $U(a)V(b)=e^{-\mathrm iab}V(b)U(a)$ on the entire space. Differentiation on Schwartz functions gives $[X,P]=\mathrm i\kappa I$. For finite variances the weak form gives $\Delta X\,\Delta P\ge\kappa/2$ by Cauchy–Schwarz and integration by parts, first on smooth compactly supported functions and then by cutoff and smoothing in the joint graph norm. Mixtures obey the same bound by applying the pure result to a spectral ensemble and Cauchy–Schwarz to its component variances. No assertion that both operator products exist on every finite-variance vector is required.

A discontinuous cell indicator is a state in the completion and generally lies outside the momentum domain. On a finite interval opposite ends may instead be joined by a phase $\psi(L)=e^{\mathrm i\alpha}\psi(0)$, giving allowed wave numbers $(2\pi n+\alpha)/L$. Multiplying by $x$ generally leaves that domain. Vanishing values at both ends give a symmetric first derivative with an overly restricted domain for self-adjointness. The half-line derivative has unequal deficiency indices. These are [known domain distinctions](pixel-protocol.md). A finite camera viewing the line imposes none of these boundary conditions.

### 3. A bound independent of phase and purity

For a scalar pure wave with finite spread, apply the [state-space distance argument](time.md) to displacement instead of time. The ray moves with speed $\Delta k$. The angular distance between its endpoints is bounded above by $h\Delta k$. For the full integer grid with probabilities $p_j$,

$$
|\langle\psi,U(h)\psi\rangle|\le\sum_{j\in\mathbb Z}\sqrt{p_jp_{j+1}}=:B
$$

by Cauchy–Schwarz inside each cell. For a mixture write the normalized vector of ensemble components $\Psi(x)=(\sqrt{\lambda_\nu}\psi_\nu(x))_\nu$ and translate every component. This direct-sum vector has exactly the same position probabilities, wave-number mean and variance as the mixture. The proof applies to it with no physical ancillary system required. Infinite variance makes the lower bound automatic. This is the variance version of [Fröwis, Sekatski & Dür, Eq. 3](https://arxiv.org/pdf/1509.03334#page=2).

In the continuum let $f(x)=\sqrt{\rho(x)}=\|\Psi(x)\|$ be the square root of the position density. Removing the mean wave number $k_0$ by a common phase leaves $f$ unchanged. The norm derivative inequality yields

$$
\int |f'|^2\le \int\left\|(e^{-\mathrm ik_0x}\Psi)'\right\|^2=(\Delta k)^2 .
$$

This follows by applying the reverse triangle inequality to difference quotients, or the one-dimensional absolutely continuous representative. The pure real amplitude $f$ has zero mean wave number and attains equality if $f\in H^1$. This is the familiar quarter of the position Fisher information for translations. It supplies the sharp benchmark with the full position density known.

### 4. Best completion of the hidden bins

Write $a_j=\sqrt{p_j}$ and index the frame by $1,\dots,m$. There are two sequences extending outward from the known edge amplitudes. The sum of all omitted products is an inner product of the following square-summable vectors, with one row for each side.

$$
\begin{aligned}
v&=((a_0,a_{-1},\ldots),(a_{m+1},a_{m+2},\ldots)),\\
w&=((a_1,a_0,\ldots),(a_m,a_{m+1},\ldots)).
\end{aligned}
$$

Their squared norms are $R$ and $R+E$. Cauchy–Schwarz gives the exterior term in $B_*$. For $R,E>0$ equality is achieved by $v=\sqrt{R/(R+E)}\,w$. Each side decays geometrically from its edge amplitude with this same ratio. The total exterior squared norm then sums to $R$. Either side with zero boundary amplitude stays zero. The argument includes a single bin because its two neighbors are distinct.

For $R=0$ no completion is needed. If $R>0,E=0$, an arbitrarily long flat tail of total probability $R$ approaches the supremum $R$ of the omitted products. Attainment would require a constant summable sequence starting at zero with positive total mass, which is impossible. An entirely dark frame supplies no positive guarantee. Every such probability sequence is realizable as bin masses of an $L^2$ wave, for example by disjoint normalized smooth bumps inside the cells. This does not imply that the other inequalities for spread are simultaneously tight.

The pooled comparison uses $\sqrt{(R+p_1)(R+p_m)}$ instead of the exterior term. Its square exceeds $R(R+E)$ by $p_1p_m$. For numerical stability use the equivalent chord

$$
C_h^2=2-2B_*=\sum_{j=1}^{m-1}(a_{j+1}-a_j)^2+
\left(\sqrt{R+E}-\sqrt R\right)^2,\qquad
L_h=2\arcsin(C_h/2)/h .
$$

### 5. Finer pixels cannot weaken an exact bound

For a full grid form the unit vector of square roots and its one-cell shift. Grouping adjacent pairs of bins cannot decrease affinity for a two-cell displacement by Cauchy–Schwarz within groups. The angle to the two-cell shift is at most twice the angle to the one-cell shift by the spherical triangle inequality. Hence the lower bound at pitch $2h$ cannot exceed the bound at $h$.

For a finite frame $L_h$ is the infimum of the full-grid angle per length over completions. Every fine completion gives a legal coarse completion. Apply the previous inequality to it and take the infimum. Revealing additional outside bins at fixed pitch also restricts the completion set and cannot lower the guarantee. These comparisons require aligned nested grids and exact probabilities. Statistical intervals can widen when a fixed number of exposures is divided among more bins.

### 6. Sharp limit on a fixed frame

Fix $I=[l,r]$ with length an integer multiple of the original pitch and successively halve that pitch. Suppose the density inside $I$ is known, with $f=\sqrt{\rho}\in H^1(I)$ and $R=1-\int_I f^2$. Use its continuous representative to define $S=f(l)^2+f(r)^2$. If $R>0$ then

$$
\boxed{\lim_{h\downarrow0} L_h^2=\int_l^r |f'|^2\,dx+\frac{S^2}{4R}
=\inf_{\text{consistent states}}(\Delta k)^2.}
$$

Here the consistent states have this entire interior density and exterior mass. If $R=0$ use exterior cost zero when $S=0$ and infinity otherwise. If $f$ lacks an $H^1$ derivative on the interior, the limit is infinite. The units on both terms are inverse length squared.

**Grid limit.** Let $g_h$ be the step function of values $a_j/\sqrt h$ on the cells, the square root of the mean density. It converges to $f$ in $L^2(I)$ because the cell averages of $\rho$ converge in $L^1$ and $(\sqrt x-\sqrt y)^2\le |x-y|$. The interior part of $C_h^2/h^2$ equals the squared $L^2$ norm of the forward differences of $g_h$ divided by $h$ on $[l,r-h]$. By the reverse triangle inequality for cell norms it is at most

$$
\int_l^{r-h}\left|\frac{f(x+h)-f(x)}h\right|^2dx\le\int_l^r|f'|^2dx.
$$

Conversely any subsequence with bounded difference norms admits a weakly converging subsequence in $L^2$ after extension by zero on the last cell. Moving differences onto smooth compactly supported test functions identifies its weak limit as $f'$. Weak lower semicontinuity proves the matching lower bound, or divergence when no square-integrable derivative exists. This argument over the full line, using compactly supported tests there and the full grid, proves convergence to $\int_{\mathbb R}|f'|^2$ with no exterior term.

For $R>0$ we have $E/h\to S$. Rationalizing the square root shows that the boundary contribution divided by $h^2$ tends to $S^2/(4R)$. For $R=0$ it is $E/h^2$. It diverges if a trace is nonzero. If both are zero, $\int_l^{l+h} f^2\le h^2\int_l^{l+h}|f'|^2$ and likewise at the right edge, giving zero in the limit. When the chord per length is bounded, $2\arcsin(C_h/2)/C_h\to1$ with the usual value at zero. Divergence follows already from $L_h\ge C_h/h$.

**Optimality of the limit.** On the exterior half-lines let $F(s)=(f(l-s),f(r+s))$, $s\ge0$, with squared norm integral $R$. Any finite-energy completion has continuous matching traces. Integrating the derivative of $\|F\|^2$ to infinity gives

$$
S=-2\int_0^\infty F\cdot F'\,ds\le 2\sqrt R\,\|F'\|_2.
$$

The squared norm has integrable derivative and limit zero by integrability. If $R,S>0$, choose $F(s)=F(0)\exp[-Ss/(2R)]$. This has the required mass and attains the bound. Joining these tails to the real interior amplitude gives an $H^1$ wave, even if its first derivative jumps at the joins. The real wave attains the variance inequality of step 3. If $R>0$ and $S=0$, arbitrarily wide bumps of the required mass away from the frame have derivative norms tending to zero, but no nonzero square-integrable constant tail exists. In that case the infimum is unattained. If $R=0$ the zero extension has finite energy exactly for zero traces.

This variational argument uses the established half-line trace inequality. It allows the allocation of unknown light between the two sides to be chosen by the minimization. Independent measurements of those two tail masses could strengthen the result.

## Checks, failures and cost

The [fixed comparison](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/b29c94816bac44026edb62bed910342ae560746d) and [limit addendum](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/859e57368d22c51c2eb611a4f9563235056f6bd0) preceded all numerical tests. See [code](pixels.py), [plot](window.py) and [reproduction](README.md#reproduction).

* **Spatial quadrature.** [224 grids](camera.csv) use analytic bin integrals for Gaussian, nodal, compact cosine and uniform slit densities at four frame widths. The nodal density is $x^2\phi(x)$ with $\phi$ standard normal. The real compact cosine amplitude is $\cos(\pi x/2)$ on $[-1,1]$. The flat slit has the same support. At half-width 1 the Gaussian result reaches 0.483946 at 16,384 pixels, compared with 0.483948 from independent integration and traces. At half-width 2 the limit rises to 0.498698. Zero outside mass in a *real* abrupt slit gives diverging spread. Assuming the same cutoff for an unblocked Gaussian is the failed control.
* **Independent tail optimization.** [318 finite searches](completion.csv) compare random legal completions and the best completions for 4, 16 and 64 hidden cells per side across 100 random frames and six edge cases. The first general constrained optimizer (SLSQP) hit its 800-iteration cap on seeded trial 37 at depth 16 despite a small norm residual. Its replay is retained. The replacement solves the finite quadratic problem independently. With $x$ the two tail vectors, maximize $x^tAx+2b^tx$ at $\|x\|^2=R$ using two chains of off-diagonal entries $1/2$ and edge coupling $b$ equal to half the observed edge amplitudes on the first sites. For $b\ne0$ solve $\|(\lambda I-A)^{-1}b\|^2=R$ above the largest eigenvalue using the tridiagonal eigensystem. The left side decreases from infinity to zero since $b$ overlaps the positive top mode of at least one chain. The solution is nonnegative by the resolvent series. Completing the square with $\lambda I-A>0$ certifies the maximum. For $b=0$ use top modes. At depth 64 the largest deficit for amplitude ratio at most 0.85 was below $7.4\times10^{-12}$. Trial 103, ratio 0.99449, still missed by 0.000402. This is a truncation error.
* **Independent spectral calculation.** [63 Fourier grids](spectrum.csv) vary transform spacing and extent separately. Multiplying the Gaussian amplitude by $\exp(\mathrm ibx^2/2)$ keeps the near image identical while changing the true spread to $\sqrt{1/4+b^2}$ by differentiation. Mixing opposite linear phases of slope $\pm1.5$ gives $\sqrt{2.5}$. The unsigned intensity alone cannot upper-bound spread. The uniform slit transform at half-width 24 gives apparent spreads 9.42, 18.84 and 37.68 when refining the sample pitch by factors of four. The exact second moment is infinite. The FFT uses its discrete Nyquist range, so these finite numbers are not evidence of convergence.

**Assessment.** Standard wave mechanics gives the full spectrum by Fourier transformation once the complex field is specified. A general scalar wave requires two real functions up to normalization and global phase. A frame of $m$ weights plus one outside fraction has $m$ independent numbers and predicts a lower bound only. The bound needs the pitch and a translation law. No Gaussian fit or assumed exterior shape enters the rule. The extremizing tails describe the least demanding completion, not the actual missing field. The same mathematics serves classical spectra and quantum momentum. Its explanatory gain is the distinction between what position data force and what the wavefront still controls. It yields no new value of $\kappa$, no dynamics for a click and no shorter physical path.

**Next question.** Can the overlap of independently calibrated systems determine the way they combine? Screen the literature on local tomography and positive joint probabilities before assuming tensor-product positivity, entangling dynamics or the singlet state.
