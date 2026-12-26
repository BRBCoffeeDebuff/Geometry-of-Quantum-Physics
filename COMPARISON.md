# Does the geometry simplify the physics?

Comparative review · 26 December 2026 · [Research index](README.md)

**For predicting the experiments we studied, ordinary quantum mechanics is simpler overall.** For explaining the role of phase, the real geometry earns its extra steps. For cyclic action transfer, the geometry gives a useful shortcut once a demanding return condition is established.

We judged simplicity by asking three questions. How much information must the state contain? How many independent rules do we need to predict several experiments? Which assumptions become easier to understand or test? A compact equation deserves credit only for the observable it actually predicts.

The comparison includes the geometric formulations already available in standard physics. [Ashtekar and Schilling](https://arxiv.org/abs/gr-qc/9706069) describe ordinary quantum states as points of a geometric space. [Classical ray optics](https://optics.byu.edu/docs/opticsbook.pdf#page=242) already uses stationary optical travel time, which need not be a global minimum. Our detector adjustment is a different quantity. We have no equation identifying it with travel time or with a distance in an extra spatial dimension.

## 1. One geometric picture does simplify three examples

Let $x$ and $n_i$ be unit vectors on the Bloch sphere. For a two-port analyzer take opposite $n_i$. For a three-port trine take directions 120° apart. In either case the $M$ directions sum to zero. The gains of [note 03, pp. 3 and 7](PhaseGeometry.pdf) give

$$
p_i=\frac{\|x+n_i\|^2}{2M}=\frac{1+x\cdot n_i}{M}.
$$

The squared distance from the input to the **opposite** of a port direction gives its weight. The normalization follows by summing over the ports.

| Experiment | What the picture gives |
|---|---|
| Binary analyzer at Bloch angle $\theta$ | The positive port has weight $(1+\cos\theta)/2$. |
| Trine aligned with the input | The squared lengths are 4, 1 and 1. The first port receives $4/6=2/3$. Literal nearest-endpoint selection would give 1. |
| Singlet at axes $a,b$ | Given Alice's sign $A$, Bob's conditional Bloch vector is $-Aa$. For his matching sign use $n=Ab$. The probability of agreement is $\|a-b\|^2/4=(1-a\cdot b)/2$. |

The singlet row uses the singlet's conditional state. The chord formula alone does not produce that state. The original tied-path model supplied a separate route to its frequencies through a joint comparison and a distribution of oscillators.

**How short is the standard calculation?** With the Pauli matrices $\sigma$, take $\rho_x=(I+x\cdot\sigma)/2$ and $E_i=(I+n_i\cdot\sigma)/M$. The [ordinary measurement rule](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/general-measurements/formulations-of-measurements) gives

$$
p_i=\operatorname{tr}(\rho_x E_i)=\frac{1+x\cdot n_i}{M}.
$$

The two calculations tie for these pure inputs. The trace rule also accepts mixed states, unequal detector weights and joint measurements. Using the chord formula unchanged for a shorter mixed-state Bloch vector would even lose normalization. See [Caves et al., §IV.B](https://arxiv.org/pdf/quant-ph/0306179#page=7) for the trine setting.

### What can we remove?

For $M$ active channels the rule selects the smallest $X_i/g_i^2$, with the residual shares $X_i$ drawn uniformly on a simplex of dimension $M-1$. Those shares are an additional model input. The proof in note 03 offers another route to that distribution, but requires a constant moment of the minimum across every possible gain split. Given the gains, omitting the hidden minimum leaves every predicted **outcome frequency** in the uniform-share model unchanged. The [minimum rule](RELATED_WORK.md) adds a particular way to choose a record on an individual trial. This is an extra explanatory target. A random draw from the predicted distribution also generates a label in a simulation. The models could differ in timing if an independently calibrated clock tracked the numerical minimum. [Kadri's preprint](https://arxiv.org/abs/2612.10051) is a baseline for that selection problem. The calculations here need no assertion that a future boundary physically exists.

The selector compares a whole list of alternatives. Changing the other channels can change which one wins for a given draw. It does not assign each projector a fixed outcome independent of the measurement context, so the proposal supplies no counterexample to the [Kochen–Specker theorem](https://plato.stanford.edu/entries/kochen-specker/).

For partially entangled pairs the useful geometry is the circle in note 03, p. 8. With local bias $r=0.6$, its transverse radius $\sqrt{1-r^2}=0.8$ immediately gives the correlation magnitude in the chosen frames. The standard pure-state calculation gives the same number as $2\sqrt{0.8\times0.2}$. Our joint model also needs pure conditional states and a rule for composing gains. Standard [Bloch correlations](https://arxiv.org/pdf/1602.01548#page=14) and [entanglement swapping](https://arxiv.org/pdf/2307.16524#page=5) already have short real-matrix formulas. The joint comparison uses both settings and supplies no local mechanism for evaluating the minimum.

## 2. The strongest explanation comes from the quarter-turn

In [note 07](LocalPhase/README.md), translating a monochromatic Maxwell wave by a quarter period rotates its sine and cosine components. In [note 04](ProjectionGeometry/README.md), the three real setting reflections yield the same operation in the chosen representation,

$$
J=\Gamma_x\Gamma_y\Gamma_z,\qquad J^2=-I,\qquad JP_n=P_nJ .
$$

This explains, in one picture, why a change of time origin leaves every single-arm intensity unchanged and why a relative rotation can still appear at recombination. Reversing the filter loop in note 04 leaves each arm with $1/8$ of the incident intensity and changes its phase relative to the other by a quarter cycle. [Polarization experiments](https://doi.org/10.1080/09500349708230689) already exhibit this geometric phase. The real representation makes the role of $i$ visible. Complex amplitudes express the same motion with fewer symbols.

[Notes 05](SourceInteraction/README.md) and [06](IndependentSources/README.md) ask what would happen if the two quarter-turns could act oppositely. One sign, $K=J_AJ_B$, distinguishes two possibilities.

| Test | Shared orientation, $K=-1$ | Opposite orientation, $K=+1$ |
|---|---|---|
| Joint carrier frequency | Sum | Absolute difference |
| Product of three Bell parity signs | $-1$ | $+1$ |
| Joint translation for nonparallel future light modes | Timelike sum | Spacelike difference |

That last row is especially economical. In units with $c=1$, $(k_A\pm k_B)^2=\pm 2\omega_A\omega_B(1-\cos\theta)$. If spacelike total translations of free states are excluded, the difference is eliminated. Parallel rays and some massive pairs need extra preparation assumptions. A shared orientation permits independent angles and product states. Singlet preparation requires additional source symmetry.

The conventional complex tensor product already imposes $(iu)\otimes v=u\otimes(iv)$. [Myrheim, Eqs. 38–40](https://arxiv.org/pdf/quant-ph/9905037#page=11) identifies the equivalent real subspace. Before normalization and overall phase removal, $n$ two-level systems have $2^{n+1}$ real amplitude coordinates in complex notation. The unrestricted real product starts with $4^n$. The $n-1$ independent orientation conditions reduce that to $4^n/2^{n-1}=2^{n+1}$. For two systems the route is 16 to 8, while the complex description starts at 8.

The enlarged model makes alternative assumptions testable within its rules. The restricted ordinary real product gives a minimum forbidden-report rate of $1/6$ for the always-reporting station of note 04. [Note 08](PhaseReference/README.md) explains why separate target measurements miss the sign and gives a conditional reference design. These are useful diagnostics of the enlarged space. Once the shared orientation is selected, the comparison gives no new prediction over complex quantum mechanics.

## 3. A shortcut for transport, with a different meaning of integer

[Note 09](Cavity/README.md) identifies obstructions to a particular proposed representation of standing waves. Ruling out that derivation leaves the photon spectrum to be explained.

In [note 10](ActionTransfer/README.md), exact return of the intermediary's polarization for every starting offset $\delta$ turns an integrated force into a phase derivative,

$$
\frac{\Delta I_B}{N}=\gamma'(\delta),\qquad
\frac{1}{2\pi}\int_0^{2\pi}\gamma'(\delta)\,d\delta=m\in\mathbb Z .
$$

For the same prescribed drive, $i\dot u=h u$ has the form of a Schrödinger equation with Hamiltonian $\hbar h$. [Russomanno et al., Eqs. 15–16](https://arxiv.org/pdf/1012.5184#page=5) give a closely related derivative for transported charge, and [Malikis and Cheianov, Eqs. 13–14](https://arxiv.org/pdf/2104.02751#page=8) relate integrated transport to winding. The mathematical correspondence concerns a response, with different physical observables in the two settings.

[Note 11](PhaseLinearity/README.md) gives a stronger shortcut for a restricted class of drives. If a fixed initial ray returns at every offset, the only harmonics in the generator are $0,\pm1$, and the positive first-harmonic matrix is nilpotent at each instant, then $\gamma'=m$ everywhere. Knowing the winding fixes the transfer at every offset. Certifying that the ray returns for a continuum of offsets may still be the hard part. Near-perfect return by itself can leave 40% variation.

| Question | Classical cycle in notes 10–11 | Standard single-mode quantum optics |
|---|---|---|
| What does the integer label? | The winding of the return phase of a specified protocol | An allowed number-measurement outcome |
| What sets the scale? | The prepared action $N$, which scales with squared amplitude | The universal constant $\hbar$, taken as an input |
| What varies at fixed preparation? | In the exact restricted case, scanning the initial phase gives just one value $mN$ | A coherent state of fixed nonzero amplitude gives a distribution over photon numbers |

The [mode Hamiltonian](https://ocw.mit.edu/courses/6-453-quantum-optical-communication-fall-2016/63d215f9014c0405644d9caa9348e0d8_MIT6_453F16_Lect17_Notes.pdf#page=8) gives level spacing $\hbar\omega$. An ideal [coherent-state number measurement](https://ocw.mit.edu/courses/6-453-quantum-optical-communication-fall-2016/39d475ada570b079900935ec00edf4d6_MIT6_453F16_Lect5_Notes.pdf#page=6) gives Poisson statistics with mean $|\alpha|^2$, even while $\alpha$ varies continuously. Neither framework derives the numerical value of Planck's constant here. The extra task for the geometric model is to supply a common spacing and a law for individual outcomes. The transport theorem answers a different question.

## 4. Which parts earn their complexity?

For the leanest description of the results so far, use the Bloch sphere for detector probabilities, the quarter-turn to explain phase, the complex tensor product to calculate joint states, and winding for the cyclic transport question. Keep the minimum rule separate wherever the question is how an individual record is selected.

The decisive gap is between these pieces. Knowing $J$ does not determine the residual distribution in the minimum rule or the coupling and return conditions in the action model. Choosing a winning detector does not establish the amount of action it absorbs. A simplification of the combined theory would need a common premise that does work in several of these calculations, while preserving their predictions.

This is a comparison of existing derivations and previously reported simulations. It introduces no new experimental result or claim of priority.
