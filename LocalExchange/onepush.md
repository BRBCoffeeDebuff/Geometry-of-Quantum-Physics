# 72W · One push and an independent energy meter

[Index](README.md) · [Prior work and test design](onepush-protocol.md) · [Program](onepush.py) · [Data](onepush-data.csv) · [Scores](onepush-caps.csv) · [Clock](onepush-clock.csv) · [Degeneracy](onepush-matrix.csv) · [Trials](onepush-trials.csv) · [Replay](README.md#replay)

**Two systems can give exactly the same clock readings after every push we can make, yet one takes over twice as much energy to push.** In the example a hidden register has two settings. In one model the more expensive setting always stays the same. In the other its identity switches whenever the visible clock changes by an odd number of steps. The push leaves the register alone. It can still change the energy of the setting that is occupied.

In both models the clock increases by one step on average. The first model needs .693 thermal energy units on average and the second needs 1.570. No improvement in clock resolution could reveal the difference. A separately calibrated energy measurement can.

![Overlapping probability distributions of clock changes and distinct residuals when a physical work measurement is included.](onepush.png)

There is a converse. Under equilibrium and clock symmetry, **one nonzero displacement** can test the energy spacing for the whole visible oscillator. The exact test needs the mean work, the forward clock change and a reverse average. The temperature and candidate energy per step must be calibrated. A bounded version gives a more realistic test of how often the energy fails to match the clock. It does not certify exact equality.

## The apparatus and the two scales

Use the [72V conclusion](onefrequency.md) for a single mode,
$$
 K=\omega N\otimes I+I\otimes K_0,\qquad U=D(\alpha)\otimes I,\qquad \alpha\ne0,
$$
with $D(\alpha)=\exp(\alpha b_{\rm osc}^\dagger-\bar\alpha b_{\rm osc})$. A real contact push of strength s gives $\alpha=is\sqrt{c/2}$. K generates an observed phase rotation. It has angular frequency units. Write k for the signed change in K divided by $\omega$.

Let H be an independent energy operator with finite-temperature Gibbs state $\rho=\exp(-\beta H)/Z$, $\beta=1/(k_{\rm B}T_{\rm bath})>0$. Suppose this state is stationary for K, so H and K strongly commute by the injective Gibbs function. Take a common eigenbasis labeled i with probabilities $p_i>0$, physical energies $E_i$ and clock values $\kappa_i$. Degeneracies and coherent mixing within a clock eigenspace are allowed. Require the means used below to exist. Keep the apparatus isolated during the cyclic pulse, or account for every other energy exchange.

On fresh input ensembles measure

* the mean energy increase $\langle W\rangle$ in the forward U experiment, for example by separate initial and final calorimetry of the full system,
* the distribution of clock changes in the forward experiment and in the experiment with $U^\dagger$ on the same preparation.

Use ideal two-time projective clock measurements with no additional operation within degenerate subspaces. Ignoring the first result preserves the input state. The adjoint is a specified inverse drive. This comparison does not require reading a hidden energy label together with every clock event. It does require work in the controlled system, excluding heat in unrelated electronics. Measurements of equilibrium occupations cannot themselves serve as independent calorimetry in this test.

## A nonnegative quantity from separate measurements

For any real score f define
$$
 G_f=\beta\langle W\rangle_F-\mathbb E_F f(k)+
       \mathbb E_R[\exp(f(-k_R))-1].
$$
R denotes the inverse drive and $k_R$ its actual signed clock change. The minus sign is important. In the fine joint basis label the transition $i\to j$ by $W=E_j-E_i$ and $k=(\kappa_j-\kappa_i)/\omega$. Its forward and reverse probabilities in the same indexing are
$$
 P_{ij}=p_i|U_{ji}|^2,\qquad Q_{ij}=p_j|(U^\dagger)_{ij}|^2=P_{ij}e^{-\beta W}.
$$
Summing gives the actual coarse clock probabilities in the stated instrument, since the input is diagonal in the common basis. Thus with $d=\beta W-f(k)$,
$$
 G_f=\mathbb E_P\,\phi(d),\qquad \phi(d)=d+e^{-d}-1\ge0.
$$
The sole zero is $d=0$. This is an application of the [known variational entropy inequality](onepush-protocol.md) with an explicitly chosen score. The sign and normalization also give $\mathbb E_P e^{-\beta W}=1$. If H and K do not commute, the fine joint probability argument is unavailable.

## One nonzero push is enough in the exact setting

Fix a proposed dimensionless cost $b>0$ per step independently. Suppose the averages for $f(k)=bk$ are finite. Then
$$
 G_{bk}=0
 \quad\Longleftrightarrow\quad
 H=\frac b\beta N\otimes I+I\otimes H_0
$$
for a hidden self-adjoint $H_0$ commuting with $K_0$.

**Proof.** The zero expectation forces $\beta(E_j-E_i)=b(\kappa_j-\kappa_i)/\omega$ for every nonzero matrix element of U, since the preparation is faithful. Form the self-adjoint difference $B=\beta H-bK/\omega$ by joint spectral calculus. Every bounded spectral projection of B commutes with U, by those matrix elements. It commutes also with all clock rotations. Conjugating U by the clock therefore shows that every such projection commutes with all displacements on the phase-space circle $|\alpha|$.

The differences of two points of this circle fill the disk of radius $2|\alpha|$. Products with adjoints implement the displacement by that difference up to a scalar phase, immaterial to commutation. Repetition fills the plane. The ordinary oscillator displacement algebra has scalar commutant on its one-mode space, so with multiplicity its commutant is $I\otimes\mathcal B(\mathcal H_0)$. Equivalently, on the line a bounded operator commuting with all phase multipliers acts by pointwise multiplication on the hidden fibers, and commuting with every translation makes that multiplier constant almost everywhere. Applying this to each spectral projection gives $B=I\otimes B_0$. Since B commutes with the clock, $B_0$ commutes with $K_0$. Restoring the clock term proves the claim with $H_0=(B_0+bK_0/\omega)/\beta$ by joint spectral calculus. Conversely such H gives the correct gap for every visible displacement and hence zero residual.

This step uses the geometry of a rotating circle to propagate one calibrated equality. It covers every operation acting on the oscillator alone in the sense that its nonzero transitions have $\Delta E=(b/\beta)k$. It leaves the energy of the hidden register free. Zero displacement provides no information. A correction commuting with just one push but not with K need not be a spectator. The [matrix test](onepush-matrix.csv) takes that correction to be the push generator. It also tests rotations within degenerate K blocks. The residual rises from numerical zero to .08269 as a hidden energy offset mixes the visible levels through angle .9 radians in the specified five-level model.

## A finite test that does not discard large changes

Take $f(k)=bk$ for $|k|\le r$ and zero otherwise. All launches stay in the averages. With tolerance $a>0$,
$$
 \Pr_F(|\beta W-bk|\ge a)
 \le \Pr_F(|k|>r)+G_f/(a+e^{-a}-1).
$$
Indeed $\phi(d)\ge\phi(a)$ for $|d|\ge a$ since $\phi(-a)\ge\phi(a)$. This controls a **fraction of forward transitions**, with no need to know the pairing of work and clock on the individual trials. The finite test requires confidence limits on the tail and residual, as well as systematic allowances. It does not bound an operator norm or the worst hidden gap. One may also clip the score outside the central interval. The exponential cost of larger r remains a practical issue.

For a full score one exact residual can suffice as a mathematical statement. At finite r even a correct model generally has positive residual due to the omitted score in the tails. For r equal to 4, the ideal correct model predicts .09638. The bound at one thermal unit is then .2891 or less including the .02705 tail, before uncertainty. At r equal to 8 the ideal upper bound drops to .00195. This latter value is a sensitivity calculation, not a measured confidence interval. It cannot remove a .02 calibration error.

## A wrong energy law invisible to the clock

Use $\omega=\beta=c=1$, $K=N$, register $a\in\{0,1\}$ and $b=\log2$. Ignore constants in energy. Compare
$$
 E_{na}=bn+a\log9,\qquad
 E'_{na}=bn+(a\mathbin{\mathrm{xor}}(n\bmod2))\log9.
$$
In both Gibbs states n has mass $2^{-n-1}$. In the first, $a=0$ has conditional probability .9. In the second the lower setting has probability .9 and switches identity at each successive n. Every experiment using only the visible oscillator, its rotations and its own recorded outputs has the same probabilities, because the reduced state and allowed operations agree. Reading total energy or waiting under a different time generator changes that comparison.

For $\lambda=s^2/2$ the [ordinary clock law](onefrequency.md) has mean $\lambda$ and odd probability $(1-e^{-6\lambda})/2$ by its characteristic function at $\pi$. The excess work in the second model is $.8\log9$ times the odd probability. The clock exponential average equals one in both. At $\lambda=1$, the excess is .876711 thermal units, and 49.876% of the transitions miss the proposed cost by at least one thermal unit. The first model has no such failures. The wrong score $.7bk$ also gives a nonzero residual .07353 in the first model. At zero push both score choices give zero for both systems.

This alternative is a consistency check on treating clock and calorimeter separately. With the standard quantum identification of the physical Hamiltonian as $\hbar K$ for the **whole isolated system**, the second energy assignment would already change the time evolution. It is not a second standard isolated oscillator with the same physical generator. It can be programmed with a separate clock operation and a different energy register. A difference in work would first challenge this calibration or reveal an omitted interaction.

## Reproduction and risks

* The code constructs the pulses by matrix exponentials and sums the transition probabilities for both registers. It verifies the reverse identity and nonnegative formula, and agrees with the oscillator predictions within $10^{-6}$ at 128 visible levels. The [clock table](onepush-clock.csv) is a central excerpt for plotting. The full sums use all transitions. Independent reverse, forward and energy trials were sampled using seed 72023.
* In the registered primary experiment $s=\sqrt2,r=4$ the expected residuals are .096378 and .973089. Use the fixed midpoint .534733 to decide between these two specified models. At 500,000 launches **in each of the three ensembles** the simulated residuals were .09970 and .97750, with standard errors .003095 and .003587. Under independent sampling with the respective model variances and .02 total absolute bias, Chebyshev bounds both risks by .000074. The 5,000-launch pilot fails the requested risk guarantee. Other strengths, caps, hidden rotations and a wrong score were controls. A calibrated residual far from both alternatives rejects this two-model description.
* Unbounded work samples need an independent variance or tail guarantee for a laboratory confidence bound. The supplied risks are conditional on the two simulated laws. Include all missed triggers in the bias budget and check temperature, population stability, energy resolution, phase reference, detuning, extra work on the meter and the inverse pulse. Standard classical propagation describes the same wave-array intensities. The equilibrium and discrete energy readouts are additional structure.

**Decision.** Once the contact and clock have the specified geometry, one finite displacement comparison can force the oscillator's entire physical spacing under explicit Gibbs and measurement assumptions. The units come from an independently calibrated energy and temperature. The resulting action per clock radian is $b/(\beta\omega)$. Universality across different modes and a dynamical account of a single recorded outcome remain open.
