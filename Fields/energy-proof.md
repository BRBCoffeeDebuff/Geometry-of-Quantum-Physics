# 26M · From clock steps to energy laws

[Plain-language result](energy.md) · [Prior work and protocol](energy-protocol.md) · [Code](energy.py)

## 1. What does a passive splitter conserve?

Use the cyclic span of [26L](ladder-proof.md). The angular clock has a simple basis $|n\rangle$, $n=0,1,\ldots$, with generator $\omega n$ in inverse seconds. The preparation has weights $e^{-\mu}\mu^n/n!$ with dimensionless $\mu$ established by the vacuum overlap. Each angular frequency gets its own calibration. We have yet to assign joules. Vacuum subtraction means the actual reference record is zero with probability one.

Let the energy meter be a normalized positive operator valued measure on finite $E\ge0$. Stationarity under **every time translation of this mode** makes each effect diagonal. Its diagonal on $n$ defines a probability law $R_{\omega,n}$. There is no assumption that a level has a definite energy. On separate modes take the product of the local measurements and add their records, including when the mode state is correlated. This is a strong measurement assumption. Commuting with just the total clock would allow off-diagonal matrix elements between degenerate alternatives.

Fix $s>0$ in inverse joules. At one frequency suppress $\omega$. Write $r_n=\int e^{-sE}dR_n(E)$, $r_0=1$. The expected score on the prepared wave is
$$
W(\mu,s)=e^{-\mu}\sum_{n\ge0}r_n\frac{\mu^n}{n!}.
$$
It is entire in $\mu$ because $0<r_n\le1$. A balanced split of a wave and vacuum gives independent output preparations of strength $\mu/2$. Require the same total energy **distribution** on separate input and output ensembles for an open interval of strengths. Hence $W(\mu,s)=W(\mu/2,s)^2$, extending by analyticity to all strengths. Iterating and using $W'(0,s)=r_1-1$ gives
$$
W(\mu,s)=\lim_{j\to\infty}
\left(1+2^{-j}\mu(r_1-1)+O(4^{-j})\right)^{2^j}
=\exp[\mu(r_1-1)].
$$
Match coefficients after multiplying by $e^\mu$. Thus $r_n=r_1^n$, and uniqueness of Laplace transforms gives
$$
R_{\omega,n}=R_\omega^{*n},\qquad R_\omega=R_{\omega,1}.
$$
Here $*$ is convolution, the law for a sum of independent samples. The reverse implication follows from the same series. This is a statement of statistical equivalence. It does not establish that the apparatus contains $n$ independent microscopic components. For later score comparisons the proof only needs equality on the interval at the particular values of $s$ used. A finite grid alone cannot prove the interval premise.

**Mean alone.** If a finite mean exists at some strength, the series for the mean converges analytically inside that radius by positivity. Mean balance gives $m(\mu)=2m(\mu/2)$ and thus $m(\mu)=\mu m'(0)$ there, assuming equality on an open subinterval. So level $n$ has mean $n\epsilon_\omega$ for $\epsilon_\omega=\mathbb E R_\omega$. A law that returns zero or $2n\epsilon_\omega$ with equal probabilities on every positive level passes this test while violating the convolution law at $n=2$. If the meter was assumed projection valued, simplicity of the clock already makes every $R_n$ a point mass. Mean balance then suffices. A disconnected splitter gives a tautology, and energy in an unmonitored port defeats the premises.

## 2. Which frequencies share one constant?

For $a,b>0$, consider conversions between one step at $a+b$ and one each at $a,b$. At $a=b$ take two steps at $a$. Assume that the device is isolated, with only these two alternatives accessible from the single incoming step, all controls accounted for and the same meters available with interactions absent at both ends. The angular phase condition alone allows conversion. Conservation of the proposed total energy law is additional.

Let $\eta>0$ be the transition probability. The diagonal total measurement gives the input law $R_{a+b}$ and the output law $(1-\eta)R_{a+b}+\eta R_a*R_b$, even for coherent conversion. Balance forces $R_{a+b}=R_a*R_b$. This condition also suffices for any mixing of configurations connected by those steps, because their diagonal total laws agree. Section 3 replaces the single-step input by a pulse.

* With finite means, each permitted row imposes $\epsilon_{a+b}=\epsilon_a+\epsilon_b$. At every fixed $s$, the same linear equation holds for $\ell_\omega(s)=-\log r_{\omega,1}(s)\ge0$. A matrix row has entries $+1,+1,-1$, combining repeated columns. This is the [known cluster matrix](energy-protocol.md#originality-checkpoint). A one-dimensional null space forces proportionality to the frequency vector. With strictly positive frequencies, a second direction permits sufficiently small positive perturbations of the frequency vector, realized already by deterministic energies. Connectivity alone fails. The connected rows $1+2=3$ and $1+3=4$ admit $(1,2.5,3.5,4.5)$ in fixed units. Adding $1+1=2$ rules it out. [Numerical ranks and residuals](energy-network.csv).
* For **every** positive sum link, $\ell_\omega(s)$ is additive and nonnegative in $\omega$, hence monotone and determined by rational approximation. At reference $\omega_*>0$,
$$
r_{\omega,1}(s)=\exp[-(\omega/\omega_*)F(s)],\qquad
F(s)=-\log r_{\omega_*,1}(s).
$$
This is a continuous convolution semigroup, including the weak limit $\delta_0$ at zero. The standard Bernstein theorem classifies the possible $F$ with $F(0)=0$. No finite mean is needed. Where finite, the mean is proportional to $\omega$. A finite grid of links does not imply this continuum conclusion.
* **Failure even with all links.** Take a gamma distribution of shape $\omega/\omega_*$ and scale $E_*>0$ for $R_\omega$. Its transform $(1+sE_*)^{-\omega/\omega_*}$ passes every link and every passive split. The mean is $E_*\omega/\omega_*$ and variance $E_*^2\omega/\omega_*$. It has no atom at zero for any positive step. At fixed total angular weight $u=\sum_i n_i\omega_i/\omega_*$ the record has shape $u$ regardless of configuration. Indeed every such family is a classical probabilistic postprocessing of a sharp total angular reading. On each sector the entire total measure is scalar. **Any** unitary preserving the total angular generator leaves its law invariant. Additional closed converters of the same type can never exclude this ambiguity.

External work changes the equation. For example if a high step has assigned energy 3 and two low steps 2, a device that deposits the remaining 1 in a battery can still exchange the modes without violating total energy conservation. Its reduced wave energy need not balance. Even mean balances on all those links and a quiet vacuum do not identify a sharp energy measurement.

## 3. A one-brightness test allowing all higher conversions

Fix one low frequency $\omega$ and high frequency $2\omega$. At fixed $s>0$ let $Y$ be the low single-step reading, $Z$ the high one. Define
$$
M=\mathbb E e^{-sY},\qquad C=\mathbb E e^{-2sY},\qquad
A=\mathbb E e^{-sZ},\qquad B=M^2.
$$
A scale comparison asks for $C=A$. This single scalar equality is weaker than $Z$ having the law of $2Y$. A possible motivation for the stronger hypothesis is Doppler rescaling by two of both frequency and energy of a collinear massless four-momentum. This requires an identified momentum, frame-covariant preparation and readout, and a map taking a single step to a single step. No such transformation law for arbitrary detector noise follows from the clock.

Here are the **pulse** quantities at equal $\mu>0$. Use independent ensembles and the same independent vacuum calibration.
$$
L=W_\omega(\mu,s),\quad D=W_\omega(\mu,2s),\quad
H=W_{2\omega}(\mu,s),\quad O=\mathbb E_{\rm converted}e^{-sE_{\rm total}}.
$$
Assume the split laws of §1. Send only the high pulse to the converter. With $n$ input high steps its possible outputs contain $n-k$ high and $2k$ low steps, $0\le k\le n$. Denote their unknown probabilities by $P_{nk}$ with $P_{11}=\eta>0$. The sector condition conserves **angular weight**. It imposes no energy-meter law. Randomize the input phase or use orthogonality and a diagonal measurement. Then
$$
H-O=\sum_{n\ge1}\pi_n\sum_{k=1}^n P_{nk} A^{n-k}(A^k-B^k),\qquad
\pi_n=e^{-\mu}\frac{\mu^n}{n!}.
$$
Every nonzero term has the sign of $A-B$. This uses the empty low input, which only allows net conversion in one direction. Retain the term $n=k=1$ to get
$$
|H-O|\ \ge\ \mu e^{-\mu}\eta\,|A-B|.
$$
Also $D-H=e^{\mu(C-1)}-e^{\mu(A-1)}$, so $|D-H|\ge\mu e^{-\mu}|C-A|$. Add the two estimates using $V=C-M^2$ to obtain
$$
\boxed{\operatorname{Var}(e^{-sY})=V\ \le\
\frac{e^\mu}{\mu}
\left(|D-H|+\frac{|H-O|}{\eta_{\min}}\right)}
\qquad(0<\eta_{\min}\le\eta).
$$
The prefactor is minimized at $\mu=1$. Arbitrarily efficient higher sectors contribute with a favorable sign. The proof needs no expansion at low brightness and no guess about multiphoton contamination. With approximations to the pulse formulas or certified systematic deviations of at most $b_i$ for each mean, enlarge each absolute difference by the sum of the two budgets. This does not turn a finite set of splitter checks into a proof of §1.

**Conclusion.** Exact agreement $D=H=O$ forces $Y$ constant since the exponential is injective. This works even with infinite candidate raw energy variance. One $s$ constrains one high transform, leaving the rest of the high law open. To conclude that $Z=2Y$ almost surely, also require distributional conversion balance for every $s$, or independent scale covariance of the whole law. With all positive sum links, distributional balance and just one scalar scale comparison at one link give
$$
E_{\omega,n}=n\,\kappa\omega,\qquad
\kappa=Y_{\omega_*}/\omega_* .
$$
Indeed §2 propagates the point law from that low frequency to every frequency, for each $s$. The same holds on a rank-sufficient finite network. A nonzero response is needed to exclude $\kappa=0$. This constant has units of action with angular frequency in radians per second. Its numerical value remains free. The proof assigns a law to an ideal measurement. It supplies no rule for when a step is absorbed or which detector responds.

**A shorter diagnostic.** To check sharpness alone use only $D,L$ under the split premise,
$$
V=1+\mu^{-1}\log D-\big(1+\mu^{-1}\log L\big)^2.
$$
This is ordinary decompounding, related to the [moment calibration in the supplemental screen](energy-protocol.md#additional-screen-during-analysis). The converter tests a different question, whether frequency sectors share a calibration and obey joint balance. It offers no statistical advantage here for estimating $V$. With known positive $M$ and $y_*=-\log(M)/s$, Chebyshev gives, for $d>0$,
$$
\Pr(|Y-y_*|\ge d)\le \frac{V}{M^2(1-e^{-sd})^2}.
$$
A tiny probability of an enormous energy can keep $V$ small while making the raw variance arbitrarily large. Exact and approximate sharpness have different implications.

## 4. Attempts to break the inference

1. Keep the low exponential of mean 1 and use its scaled copy at the high step, of mean 2. In units $s=1$, $M=1/2$, $C=A=1/3$, $B=1/4$. The conversion test must fail for $\eta>0$. At $\eta=0$ with identity dynamics both contrasts vanish although $V=1/12$. [Zero-coupling control](energy-data.csv), final line.
2. For the gamma family of §2, $M=1/2$, $C=1/3$, $A=B=1/4$. Conversion passes, the scale test fails. Keeping just equal **means** at both frequencies would miss both counterexamples.
3. Give all steps of all meters on one trial a shared random gain $G=1/2$ or $3/2$ with equal odds. Return $G\sum_i n_i\omega_i/\omega_*$. Every total comparison passes, even the full scale test. A single low reading fluctuates. The split outputs share $G$, violating meter independence. At matched strength $\mu$ two split outputs have covariance $(\mu/2)^2\operatorname{Var}(G)$ in reference units for a low input. Independent tests of local gain fluctuations and correlations matter. Swapping detectors or varying relative delays can expose some common drift.
4. For a single scalar $s=1$ and a deterministic unit low step, a high step taking values 1 and 3 with probability $(e^{-2}-e^{-3})/(e^{-1}-e^{-3})$ on 1 has $A=e^{-2}$ and passes both scalar contrasts. Its entire law fails the doubling prediction. This defeats an overstatement of the scalar test.
5. A systematic loss, phase-dependent gain, dark trigger, unobserved pump, or a meter sensitive to coherences inside a resonant sector can spoil the sign argument. Adding losses to a closed wave model without measuring or bounding their channels changes the test. For a total phase alone, the projector on $(|1_{\rm high}\rangle+|2_{\rm low}\rangle)/\sqrt2$ commutes with free time evolution but depends on relative phase. Local additive readout excludes that measurement.

## 5. Numerical checks and what would count against the model

[Simulation](energy.py) · [Figure source](energy_plot.py) · [Poisson sums](energy-data.csv) · [All sector probabilities](energy-sectors.csv) · [Gamma quadrature](energy-integrals.csv) · [Raw pulse summaries](energy-sample.csv) · [Decision statistics](energy-tests.csv)

In an ideal oscillator realization use a two-mode real rotation by $\pi/4$. The link moving the $(k+1)$st of $n$ steps has matrix element $\sqrt{(n-k)(k+1)}$. Check the matrix exponential against binomial weights and tridiagonal spectral propagation. For conversion take the dimensionless angular generator $(a_l^{\dagger2}a_h+a_h^\dagger a_l^2)/\sqrt2$ and multiply by the calibrated integrated rate $\pi/4$. The link $k\to k+1$ has coefficient $\sqrt{(n-k)(k+1)(2k+1)}$. This is an assumed nonlinear interaction in the reconstructed basis. The proof only uses its allowed sectors and a nonzero link. No energy assignment determines either numerical propagator.

* For $0\le n\le40$ the largest normalization or column probability disagreement is below $7\times10^{-15}$ against $2\times10^{-11}$ tolerance. For the passive real rotation the spectral comparison includes a diagonal rephasing that preserves probabilities. The three-wave interaction uses just two modes, exchanging two low steps for one high step.
* Changes from cutoff 16 to 40 stay within the omitted Poisson mass plus tolerance for $\mu=0.25,1,3$. At cutoff 40 even the largest tail is below $6\times10^{-32}$. A positive omitted mass bounds the absolute error in any unnormalized bounded score. The unbounded pair count column is explicitly truncated. Direct integration of the shape-one and shape-two densities agrees with analytic transforms to the reported precision.
* The gamma experiment draws separate ensembles of 200,000 pulses. Every launch draws a Poisson input and the converter uses the computed sector probabilities. Independent gamma readings are drawn for all occupied modes, with exact zero for the empty state. Vacuum, partially converted pulses and every other record enter the mean. For each of four means the two-sided sampling radius is $\sqrt{\log(8/0.01)/(2N)}=0.004088$. Simultaneous coverage is at least 99% by a union bound. Allow a further 0.001 per mean for externally certified systematic error. Use radius 0.010176 per contrast, including both errors. The holdouts are calculations, with no further significance tests.
* The scale difference $0.040942$ excludes zero. Conversion difference $-0.000947$ does not. At $\eta_{\min}=0.45$ the conservative upper limit from both contrasts is 0.2062 on the bounded one-step variance. The direct two-score interval $[0.0639,0.1006]$ uses monotonic inversion at the four interval endpoints for $D,L$ and contains $1/12$. The experiment is far more informative about this variance through the direct approach.
* If the true score gap is $g=e^{-2/3}-e^{-3/4}$, simultaneous intervals must exclude zero on the coverage event whenever $4(\sqrt{\log(800)/(2N)}+0.001)<g$. Taking 38,958 trials per setting suffices for at least 99% detection probability under the stated conditions. The bias limit and lower bound on conversion are assumptions, with no uncertainties fitted to these data. Independent statistical calibration would need its own error allocation before a laboratory run.

**Laboratory requirements.** Fix the two angular frequencies and the meter unit with an independent clock and energy transfer standard. Prepare equal $\mu$ using a vacuum test independent of this meter. Randomly interleave all four settings. Use empty shots, independently supplied doses, swapped meters and split output covariance to bound backgrounds, compression, common gain drift and correlations. Check the exchange sector and its probability by separate occupation tests. Monitor the pump, tuning circuit, environmental loss and final energy of the coupler. Record zeros and failures in the launch ledger. If a total is lost, its unknown score ranges over $[0,1]$, adding at most the missing fraction to the systematic allowance. If a raw outcome is signed after subtraction or the budget is exceeded, the stated intervals need revision. A thresholded click by itself cannot supply the score. Ordinary quantum statistics followed by a noisy calorimeter provides exactly the gamma example. Rejecting the equality only rejects the joint assumptions for the apparatus.

Reproduce from the repository root using [the pinned environment](README.md#reproduction).

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B Fields/energy.py
python3 -B Fields/energy_plot.py
~~~
