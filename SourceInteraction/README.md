# Can a source create a common phase rule?

Research note 05 · 26 December 2026 · Conditional derivation and numerical experiment

[Note 04](../ProjectionGeometry/README.md) had to **require** that a quarter-turn of either member of a pair represent the same operation on their joint amplitude. Here we start with both possibilities available. Can the interaction that creates the pair select one?

**For a pair born together, yes, under specific assumptions.** The two possible phase rules respond to different source frequencies. Resonance can select one at emission. After separation, each arm can preserve the rule on its own. A second assumption about the source is needed to get the singlet correlations.

We work upstream of the choice of a detector record. We do not simulate that choice, supply future detector settings, or assume a singlet in the conversion equations. We do assume real linear amplitudes, orthogonal evolution, the local projection geometry of note 04, and squared norms as weights. All numbers here are synthetic.

## 1. What is shared?

Picture a source with two outgoing modes whose local phases advance by three and two radians per unit time. In one part of the real pair space they advance the joint amplitude by five. In the other they advance it by one. A source rotating at five can couple coherently to the first part. Its drive of the other part averages away in the weak, long interaction limit.

This gives a way to share **what a phase rotation does**. The two local angles can differ by any amount. There is no requirement to keep two distant clocks synchronized.

Take the four real coordinates of each mode from note 04. Write $X$ for the two-coordinate swap, $Z=\mathrm{diag}(1,-1)$ and $L$ for the positive quarter-turn in a plane. The three symmetric setting matrices are

$$
(\Gamma_x,\Gamma_y,\Gamma_z)=(X\otimes I_2,L\otimes L,Z\otimes I_2),
\qquad J=\Gamma_x\Gamma_y\Gamma_z=I_2\otimes L.
$$

A continuous orthogonal motion preserving every setting must have a skew generator commuting with all three matrices. Commuting with the first and third makes it $I_2\otimes M$. Skew symmetry makes $M$ a multiple of $L$, which also passes the second test. So the geometry supplies one possible axis for continuous phase advance, with its speed and sign still to be fixed.

On the **full 16-dimensional real product** put

$$
A=J\otimes I_4,\quad B=I_4\otimes J,\quad K=AB,\quad
\Pi_\pm=(I\pm K)/2.
$$

$A$ and $B$ commute and square to $-I$. The symmetric operator $K$ splits the space into two orthogonal parts of dimension eight each.

| Part | How quarter-turns act on a state in it | Angular frequency |
|---|---|---|
| $K=-1$ | $A\psi=B\psi$ | $\omega_A+\omega_B$ |
| $K=+1$ | $A\psi=-B\psi$ | $\lvert\omega_A-\omega_B\rvert$ |

The frequencies follow if time translations act through these same rotations, with positive frequencies and consistent handedness relative to the source. The free pair generator then obeys

$$
D=\omega_A A+\omega_B B,\qquad
D^2=-(\omega_A^2+\omega_B^2)I+2\omega_A\omega_B K.
$$

**Physical input.** We identify time evolution with the above phase motion and treat the parent and daughter frequencies as physically comparable. The projection geometry alone cannot do this. A freely adjustable choice of energy zero for each amplitude would undermine the resonance argument. Reversing one clock's convention relative to the setting axes interchanges the labels.

## 2. The source selects a subspace

A parent has two real quadratures, generator $\Omega L$ and frequency $\Omega=\omega_A+\omega_B$. The sum relation is familiar from energy conservation in photon pair production [1]. Applying it to these real amplitude generators is a hypothesis.

In the exactly resonant model, let a linear conversion $W$ give the same amplitude whether we shift the time origin before or after conversion. Differentiating this requirement gives $DW=W\Omega L$. Squaring gives

$$
0=(D^2+\Omega^2 I)W=2\omega_A\omega_B(I+K)W.
$$

For two positive frequencies, **every such conversion has $KW=-W$**. We never specify a sign in the equations solved for $W$. The selection fails when one frequency vanishes. Equal nonzero frequencies work especially well because the other part is static. A source at the nonzero difference selects the opposite part as a mathematical control. That control is not an energy-conserving decay into two positive-energy photons.

### A reversible interaction at the source

For nonzero $W$, time covariance implies that $W^T W$ commutes with $L$. Being symmetric it is a multiple of the identity. Normalize it to $I_2$. Use a direct sum of parent and pair amplitudes, with conversion active only while the modes overlap at the source.

$$
\frac{d}{dt}\begin{pmatrix}p\\ \psi\end{pmatrix}
=
\begin{pmatrix}\Omega L&-g(t)W^T\\g(t)W&D\end{pmatrix}
\begin{pmatrix}p\\ \psi\end{pmatrix}.
$$

This generator is skew, so total squared norm is conserved. The free and coupling terms commute. Starting with all weight in the parent, set $\alpha=\int_0^t g(s)\,ds$. The exact solution is

$$
p(t)=\cos\alpha\,e^{\Omega Lt}p_0,\qquad
\psi(t)=\sin\alpha\,W e^{\Omega Lt}p_0.
$$

At $\alpha=\pi/2$ all the weight transfers. Nothing has been filtered out. This is a model of creation at a common vertex. The use of a joint amplitude is already a composition assumption, and this calculation gives no Bell-local model of the later measurements.

## 3. Does an interaction with access to both parts also work?

Exact covariance could hide the desired answer in the coupling. We therefore remove it. Replace $W$ in the interaction by $C=w(1,0)$, where $w$ is a unit real vector. Only the first parent coordinate drives the pair. Use a constant pulse of duration $T$ with $gT=\sqrt{2}\pi$. We exponentiate the full 18 by 18 generator, starting from an equal mixture of the two parent quadratures.

The first seed is the ordinary real product of a $z+$ mode and an $x+$ mode. For the second we project this seed onto amplitudes invariant under common internal rotations (section 4) and normalize it. Both have exactly half their initial coupling strength squared in each part. **Neither seed uses the sign of $K$ in its construction.** The two seeds give the same yields and phase fractions, with different spin correlations.

| $\Omega$ | $T$ | Pair weight, all inputs | Fraction with $K=+1$ among pairs |
|---:|---:|---:|---:|
| 5 | 0.1 | 0.481162 | 0.463575 |
| 5 | 1 | 0.880284 | 0.169541 |
| 5 | 10 | 0.998923 | 0.002211 |
| 5 | 100 | 0.999987 | 0.000022 |
| 1 | 100 | 0.999939 | 0.999977 |
| 4 | 100 | 0.000159 | 0.590473 |

Frequencies are 3 and 2 in arbitrary inverse time units. At 5 the shared rule dominates. At 1 the opposite rule dominates. At 4 almost all weight stays in the parent. Each row includes the conversion yield so a small retained fraction cannot masquerade as efficient selection. This sweep changes both duration and coupling strength. It gives no measured decay length or optical efficiency.

**Why this pulse area?** In a frame rotating with the free modes, the resonant part of $C$ has two quadrature columns proportional to $\Pi_- w$ and $A\Pi_- w$, each with a factor $1/2$ from averaging sine and cosine products. At sum resonance each has norm $1/(2\sqrt{2})$. The chosen area gives an effective quarter-turn in the long-pulse limit. The table uses the full dynamics without making this averaging approximation.

**A bound independent of the seed.** Write the constant generator as $M=M_0+gV$, with $M_0$ free, $\lVert V\rVert_2=1$ and $U=e^{MT}$. From $[M,U]=0$ we get $\lVert[M_0,U]\rVert_2\le 2|g|$. Let $F$ be the block of $U$ taking the parent to a part with frequency $\nu$. Its commutator block is $D_\nu F-F\Omega L$. The reverse triangle inequality for the Frobenius norm bounds this below by $|\nu-\Omega|\lVert F\rVert_F$. It has only two input columns, so its Frobenius norm is at most $2\sqrt{2}|g|$. Hence for the mixed parent

$$
P(\text{transfer to }\nu)=\tfrac12\lVert F\rVert_F^2
\le \frac{4g^2}{(\Omega-\nu)^2}\quad(\nu\ne\Omega).
$$

This is an unconditional bound. It controls leakage even for a coupling that has no resonant component. Large resonant yield additionally requires a suitable coupling and pulse area.

## 4. A phase rule alone cannot predict entanglement

For example, take a unit $z+$ vector $u$ and let $w=(u\otimes u-Ju\otimes Ju)/\sqrt2$. The two columns $[w,Aw]$ solve the sum-frequency equation. Both local $z$ readings are certain to be positive. This is a product preparation for the usual complex observables even though the real amplitude does not factor.

To obtain a singlet, suppose the source creates an amplitude invariant under equal internal rotations on the two arms. This is stronger than an isotropic ensemble. For each axis $i$ require

$$
R_i W=0,\qquad R_i=\tfrac12(J\Gamma_i\otimes I_4+I_4\otimes J\Gamma_i).
$$

Put $S_i=\Gamma_i\otimes\Gamma_i$. Squaring gives $4R_i^2=-2I+2KS_i$, hence $S_i W=KW$. The rotation condition leaves four real dimensions, two in each part. Sum resonance picks the plane with $S_x=S_y=S_z=-1$. The two remaining real coordinates encode an overall amplitude and phase. For any unit vector there the local means vanish and

$$
E(a,b)=\langle\Gamma(a)\otimes\Gamma(b)\rangle=-a\cdot b,
\qquad \Gamma(a)=\sum_i a_i\Gamma_i.
$$

Indeed, a local setting matrix anticommutes with a perpendicular $S_i$, and a cross-axis product anticommutes with one of its own axis parities. Their means must vanish. The three matching-axis products have mean $-1$. For the scalar finite-pulse seed, a fraction $f$ in $K=+1$ gives $E(a,b)=(2f-1)a\cdot b$. The same-axis agreement fraction is then $f$. Ordinary source noise can also produce small agreement fractions. They would not identify this mechanism uniquely.

**Where does the relative minus sign come from?** Use the shared quarter-turn as multiplication by $i$ to write the selected real space in familiar complex notation. In the $z$ basis, $S_z=-1$ leaves only the alternatives $|01\rangle$ and $|10\rangle$. Applying $S_x$ exchanges them. Having eigenvalue $-1$ under that exchange forces their amplitudes to be equal and opposite. Normalization gives

$$
|\psi\rangle=\frac{|01\rangle-|10\rangle}{\sqrt 2}
$$

up to overall phase. This is a relative phase of $\pi$ between alternatives. It is a different statement from the identification of the two quarter-turns.

These are rotations of the two-level measurement settings. For photons, physical rotations in the lab do not automatically implement all common rotations on the polarization sphere. The scalar assumption would need a source-specific justification.

## 5. What happens as the detectors move apart?

Let the two packet centers leave a common region along $\mathbf x_i(t)=\mathbf v_i t$. In a simple transport approximation the joint field satisfies

$$
(\partial_t+\mathbf v_A\cdot\nabla_A+\mathbf v_B\cdot\nabla_B)\psi
=[h_A(\mathbf x_A,t)\otimes I_4+I_4\otimes h_B(\mathbf x_B,t)]\psi.
$$

Here $\psi$ depends on **two** three-dimensional positions. We have assumed a joint amplitude on configuration space. We have not derived it from fields living separately on ordinary space. This transport model neglects spreading, scattering and loss.

If each local generator commutes with its own $J$, the evolution along the two paths commutes with $K$. In particular, for accumulated phase delays $\phi_A,\phi_B$ the shared part satisfies

$$
(e^{J\phi_A}\otimes e^{J\phi_B})\psi_0
=e^{A(\phi_A+\phi_B)}\psi_0.
$$

So even entirely different carrier delays give a single overall rotation invisible to the specified projection measurements. There is no term involving the distance between the arms, a comparison of their clocks, or any signal after emission. Distance can still increase exposure to noise.

A polarization-dependent delay can act differently on the two alternatives. For example, let the arms accumulate internal $z$ rotations $e^{aJ\Gamma_z/2}$ and $e^{bJ\Gamma_z/2}$. Then

$$
|\psi'\rangle=\frac{e^{i(a-b)/2}|01\rangle-e^{-i(a-b)/2}|10\rangle}{\sqrt 2},
\qquad E_{xx}=-\cos(a-b),\qquad E_{zz}=-1.
$$

Both alternatives pass through both arms. A carrier delay common to each arm's two polarization states multiplies both alternatives by exactly the same factor. Only a delay that distinguishes the alternatives can change their relative phase in this example. Three controls separate the effects.

- **Known polarization rotations** preserve the phase rule and rotate the correlation axes. Undoing the rotations restores the original setting relation.
- **An unrecorded half-turn** around $z$ on one arm in half the trials changes the ensemble correlation matrix from $-I_3$ to $\mathrm{diag}(0,0,-1)$. Every trial still has $K=-1$. For the ordinary spin measurements the averaged state is separable.
- **Reversing one clock** by a real orthogonal operation anticommuting with $J$ swaps the two parts. This is a diagnostic in the enlarged real model. Such a local conjugation is not a standard complex unitary gate.

The script evaluates the characteristic solution at 1,001 times with perpendicular unit velocities, different linear phase gradients and independent analyzer offsets. This checks the conservation law under the stated transport assumptions. It is not a propagation measurement.

## 6. What one source leaves unresolved

An ordinary real product $u\otimes v$ has $\langle K\rangle=(u^TJu)(v^TJv)=0$, as does any mixture of real products. This gives equal weights even for clocks with classically correlated angles. A closed collision preserving $D$ also preserves $K$ by the identity for $D^2$ when both frequencies are positive. It cannot align such inputs. The parent conversion works because it starts in a different space.

Create $AB$ and $CD$ independently, each by the exact map. In the ordinary real product across the sources, $BC$ still has half its weight in each part. The simulation checks this explicitly. Note 04's independent-preparation problem survives [2,3].

### A separate spacetime argument worth testing

Does spacetime symmetry constrain which joint amplitudes are physical even for separate sources? Take two future-directed, nonparallel, vacuum light modes with four-wavevectors $k_A,k_B$ in units $c=1$ and signature $(+---)$. Assume the same real phase generators implement translations. The joint translation generator is $Q_\mu=k_{A\mu}A+k_{B\mu}B$. The two parts then have wavevectors $k_A+k_B$ and $k_A-k_B$ up to overall sign.

$$
-\eta^{\mu\nu}Q_\mu Q_\nu=-2(k_A\cdot k_B)K,\qquad
(k_A\pm k_B)^2=\pm 2\omega_A\omega_B(1-\cos\theta).
$$

For nonparallel light the sum is timelike and the difference spacelike. **If** we impose nonnegative invariant mass squared on free two-particle state translations, only $K=-1$ survives. A spacelike beat pattern of an observable is perfectly compatible with this restriction on states. This vacuum argument does not model phase matching in a crystal.

The extra spectral assumption does real work. It excludes some ordinary real product states from the outset. For collinear rays both squares vanish. A possible extension would require the same restriction on every free subpair and the ability to add a nonparallel spectator $C$ without changing the allowed states of $AB$. Then $K_{AC}=K_{BC}=-1$ and $K_{AC}K_{BC}=-K_{AB}$ imply $K_{AB}=-1$. This is a consistency requirement on composition, not a process by which a third photon changes a distant pair.

The next question is whether independent preparation, local observables and the spectrum of translations can all be represented consistently in a single theory of sources and wave packets without postulating the shared rule again. A result for an elementary relativistic system [4] does not by itself answer that question.

## Scope and reproduction

The source calculation explains how one shared phase relation can be populated and conserved in this model. It supplies no reason for a single outcome to occur, no derivation of Bell correlations from independent local hidden data, and no evidence for extra spatial dimensions. The selected subspace is the usual complex composition expressed in real coordinates [5,6]. No priority claim is made.

Run `python3 SourceInteraction/check.py` from the repository root with NumPy installed. The [code](check.py) solves the linear constraints by singular value decomposition, tests the reversible pulse, checks the finite-time bound for both seeds, and tests the propagation, spacetime and independent-source claims. The [full output](results.txt) includes all durations, with rounding in the last digits dependent on numerical libraries.

### References

1. [NIST, *Background and Review of Cavity-Enhanced Spontaneous Parametric Down-Conversion*](https://doi.org/10.6028/jres.124.019), §2. Physical frequency matching in a real pair source.
2. [M.-O. Renou et al., *Quantum theory based on real numbers can be experimentally falsified*](https://arxiv.org/abs/2101.10873). Independent sources in ordinary real quantum theory.
3. [M. Weilenmann, N. Gisin and P. Sekatski, *Partial independence suffices to rule out Real Quantum Theory experimentally*](https://arxiv.org/abs/2502.20102), especially Appendix D. Real phase references shared across sources.
4. [V. Moretti and M. Oppio, *Quantum theory in real Hilbert space*](https://arxiv.org/abs/1611.09029). Poincaré symmetry, nonnegative mass squared and one-system complex structure.
5. [*Completion principles, real commutants, and positive-frequency geometry for orthogonal Hilbert representations*](https://pisrt.org/psr-press/journals/oms/01-vol-10-2026-issue-1/completion-principles-real-commutants-and-positive-frequency-geometry-for-orthogonal-hilbert-representations/), §8. The phase-balanced product.
6. [J. Bang, K. Cho and K. Baek, *Hidden Complex Structure in Quotient-Space Real Quantum Mechanics*](https://arxiv.org/abs/2607.05865), preprint. Relation to complex composition.
