# Why can two independent sources use the same phase rule?

Research note 06 · 26 December 2026 · A conditional derivation, counterexamples and finite tests

[Note 05](../SourceInteraction/README.md) found that a single resonant source can create a pair whose members share a rule for phase. With two independent sources, the two inner particles still had a 50% weight in the opposite phase sector under the ordinary real tensor product. No common emission event is available to fix that.

**A common rule can follow from the spectrum of spacetime translations plus a requirement on independent preparations.** We found two sufficient routes. One allows independent changes of the source velocities. The other uses coherent local preparations and requires two equivalent ways of mixing them to give the same joint state. The second also determines the normalized composition rule. We give counterexamples when the extra requirements are dropped.

This is a constraint on which states describe free systems together. No particle sends a message or adjusts a distant clock. The calculation presupposes a local phase geometry, linear states and a physical meaning for the translation spectrum. It gives no new experimental prediction relative to ordinary complex quantum mechanics.

**[Note 07 clarifies the units and the spectral premise](../LocalPhase/README.md#5-consequences-for-the-earlier-derivation).** The formulas below identify the translation wavevector with mechanical four-momentum in common action units. Without that identification, the spectral argument applies to wavevectors. A mechanical mass test can give a different answer for massive modes.

## 1. What the two possibilities mean

Each free mode carries an orthogonal real quarter-turn $J_i$ with $J_i^2=-I$. The construction in [note 04](../ProjectionGeometry/README.md) is one example. We use distinguishable arms or source labels and work in flat spacetime with one time orientation, $c=\hbar=1$ and signature $(+---)$.

On a mode with future-directed nonzero four-momentum $p$, a translation by $a$ acts by $\exp(J_i p\cdot a)$. This is a local assumption. Related work derives a preferred complex structure for elementary relativistic systems [2]. Here one can orient $J_i$ by the sign of the time generator, $J_i=T_{i0}(-T_{i0}^2)^{-1/2}$ on its nonzero-frequency support. It does not set a local phase angle or identify phase operators across systems. A separately defined polarization convention must still be related to this clock orientation.

Start with the full real tensor product as the candidate space. Write $A=J_A\otimes I$, $B=I\otimes J_B$, $K=AB$, and let $\Pi_\pm=(I\pm K)/2$. Free translations of the two systems together have generator $Q_\mu=p_\mu A+q_\mu B$.

| Part of the candidate space | Quarter-turn relation | Invariant mass squared |
|---|---|---|
| Shared, $K=-1$ | $A\psi=B\psi$ | $(p+q)^2$ |
| Opposite, $K=+1$ | $A\psi=-B\psi$ | $(p-q)^2$ |

This follows by expanding the invariant operator

$$
\mathcal M^2=-\eta^{\mu\nu}Q_\mu Q_\nu
=(p^2+q^2)I-2(p\cdot q)K.
$$

**Spectrum assumption.** Physical free-state translations have no spacelike spectral support. Thus the state has zero weight in the negative spectral subspace of $\mathcal M^2$. A positive *average* of $\mathcal M^2$ would be inadequate. Real rotations have conjugate frequencies, so we use the union of the two causal cones. The usual positive-energy condition in a complex description uses the forward cone [1]. Spacelike differences of momenta can still occur in interference patterns or momentum transfers.

### A counterexample to a purely relativistic shortcut

For two nonparallel photons, $(p-q)^2=-2E_pE_q(1-\cos\theta)<0$. This excludes the opposite rule immediately. Parallel photons give zero for both signs. Two particles of masses 3 and 1 at rest give **16 and 4**, both allowed even in a future-oriented description with the larger mass first. Simultaneously changing reference frames preserves both numbers.

The massive exception persists for wave packets. If each velocity is within rapidity 0.2 of rest, the relative rapidity is at most 0.4 and $(p-q)^2\ge 10-6\cosh(0.4)>3.5$. These are genuine open sets of momenta. Proper Lorentz covariance by itself cannot complete the argument.

## 2. First route — change the sources independently

**Additional assumption.** The admissible free space is closed under independent proper orthochronous Lorentz transformations of each input, acting on that factor and transporting its phase orientation. Physically, we may reprepare one source with a different velocity or orientation without silently changing the relative phase sector. This is stronger than changing coordinates for the entire experiment. It is a statement about the available free preparations, not a symmetry of an interacting apparatus.

With $p$ fixed we can arrange that $p\cdot\Lambda q$ grows without bound by boosting $q$ in a suitable direction. Therefore

$$
(p-\Lambda q)^2=p^2+q^2-2p\cdot\Lambda q<0
$$

for some allowed change of the second input. An opposite-sector component would violate the spectrum assumption in that preparation. The sum of future causal vectors remains causal in every preparation. The shared sector is consequently the **largest** subspace satisfying both requirements. Smaller subspaces may obey further restrictions.

### A finite test for photons

Rotate the second source by the identity or a half-turn around each of three orthogonal axes. The four rotated spatial vectors sum to zero. The average of the four difference squares is $-2E_pE_q$. At least one is strictly negative, even for initially parallel rays. No spectator particle is required.

### Wave packets and more than two systems

For two nonzero future causal four-vectors of any masses, take boosts of the same Lorentz factor $\gamma$ along the six signed coordinate directions. Their average matrix is $\mathrm{diag}(\gamma,(\gamma+2)/3,(\gamma+2)/3,(\gamma+2)/3)$. Using $\mathbf p\cdot\mathbf q\le E_pE_q$ gives

$$
\operatorname{mean}_\Lambda (p-\Lambda q)^2
\le p^2+q^2-\tfrac43(\gamma-1)E_pE_q.
$$

If $1/R\le E_p/E_q\le R$ with $R\ge1$, any $\gamma>1+3(R+1/R)/4$ suffices. At least one of the six changes then excludes each opposite component in the band. If each change has spacelike weight at most $\epsilon$, the opposite weight in the band is at most $6\epsilon$ by a union bound, assuming the same transported state. The code checks the inequality at $\gamma=4$ for $R=3$.

For unbounded packets, use a countable sequence of growing bands. The bad sets cover every nonzero opposite momentum component. A nonzero spectral measure on their union gives nonzero weight to at least one of those sets. This avoids choosing a different boost for each component of a single packet.

For $n$ inputs the commuting relative signs give a signed sum of momenta, up to an overall sign. For any mixed pattern, gather the positive terms into $P$ and the unsigned negative terms into $Q$. Each group is future causal and nonzero. Boost the entire second group while holding the first fixed and apply the same argument to $P-\Lambda Q$. The **total** spectrum suffices under this closure assumption. Without closure even three photons can fool the test. For $p_1=(1,1,0,0)$, $p_2=(1,-1,0,0)$ and $p_3=(1/2,0,1/2,0)$ the signed sum $p_1+p_2-p_3$ has square 2.

## 3. Second route — a single forbidden combination can suffice

This route needs no independent boost action on the hidden state. Consider a source that can emit either of two momentum modes or coherent superpositions of them. Let the first source choose rest or speed $+0.6$ along one axis, and the second rest or speed $-0.6$. Use masses 3 and 1.

| First source | Second source | Sum squared | Difference squared |
|---|---|---:|---:|
| Rest | Rest | 16 | 4 |
| Moving | Rest | 17.5 | 2.5 |
| Rest | Moving | 17.5 | 2.5 |
| Moving | Moving | 22.75 | **−2.75** |

Only the last combination forbids the opposite sector. All signs in the table persist for sufficiently narrow packets around these modes.

Each source can make the same 50/50 local mixture in two ways.

- Randomly emit the rest mode or the moving mode. Call this basis $Z$.
- Randomly emit the equal sum or equal difference of those modes. Call this basis $X$.

In the second ensemble, each pure input has weight $1/2$ in each mode. If the two local rays remain certain, **any opposite component of an $X/X$ preparation has one quarter of its own weight in the forbidden combination**. To see this, the moving-mode projector compressed to either local $X$ ray is half the identity on its real phase plane. The two projectors multiply and commute with $K$. The spectrum assumption therefore removes the entire opposite component from each of the four $X/X$ preparations.

Now require the same joint mixture for the two ways of randomizing independently. The $Z/Z$ mixture must have zero opposite weight too. All four contributions are nonnegative. Each must vanish, including for the two particles at rest.

The crucial premise is that no record of how a local mixture was assembled changes its joint state. In this example even equality of one statistic suffices. The weight below $\mathcal M^2=9$ equals the opposite fraction for these modes, because the two ranges in the table do not overlap. This is a diagnostic of the model. Implementing such a spectral test on physical independent sources is a separate problem.

### What breaks without equivalent mixtures?

Choose the opposite rule whenever a pure product's entire momentum support allows it and the shared rule otherwise. This prescription preserves the allowed local statistics and passes the spectrum test on every individual input. But it gives an opposite fraction of **75%** for $Z/Z$ randomization and **0%** for $X/X$. If momenta are exclusively classical labels and coherent alternatives cannot be prepared, there is no such contradiction. The spectrum hypothesis has genuine limits.

## 4. Which composition does this determine?

Here is a general form of the mixture argument. It also specifies exactly what goes into the result.

1. Each local pure preparation is a ray with a real two-dimensional phase plane. Write $P_u$ for the orthogonal projector onto $\mathrm{span}_{\mathbb R}(u,J_Au)$ for unit $u$. Its local real density is $P_u/2$. Use the analogous convention on the other side. Local densities and observables commute with their local $J$.
2. The prepared joint density $F(\rho,\sigma)$ is positive, real symmetric and trace one on the candidate real product. Its local pure-ray tests remain certain when those rays are prepared. Local tests act on their own tensor factor. We do not prescribe a joint product formula.
3. Preparing local mixtures acts separately affinely on $F$. Equivalent mixtures give the same joint density, including any hidden sector weights. This is stronger than merely observing the same local frequencies. Within each coherent family we allow arbitrary orthonormal bases, including complex superpositions defined by the **local** quarter-turn. Both local dimensions are at least two over their own phase structure.
4. At least one accessible pair of packets in these families has its entire difference spectrum spacelike. For example, choose two narrow momentum patches around the last row of the table.

**Claim.** Before assumption 4 and the spectrum restriction, every such composition is a fixed mixture of the two sector products. After applying them the only possibility is

$$
F(\rho,\sigma)=2\Pi_-(\rho\otimes\sigma)\Pi_-.
$$

### Proof by looking at the maximally mixed preparation

Take finite local subspaces of dimensions $d_A,d_B$ over their respective phase structures. The real dimensions are twice those numbers. Let $Z_0=F(I/(2d_A),I/(2d_B))$.

In any two orthonormal bases, $Z_0$ is the uniform average of the joint pure-input preparations. Positivity and local certainty force each contribution to be supported on its own $P_u\otimes P_v$ block. Different blocks are orthogonal. Thus $Z_0$ commutes with **every** local ray projector, and the pure-input output is its corresponding block times $d_A d_B$.

On a single side, the real operators commuting with all ray projectors are precisely $\mathrm{span}_{\mathbb R}(I,J)$. Basis projectors first make an operator block diagonal on the phase planes. Projectors onto equal sums of basis vectors make the blocks equal. Sums with a quarter-turn on the second vector force the common block to commute with $L$, the planar quarter-turn. Such a block is $aI+bL$.

Apply this reasoning to both factors. The symmetric part of their joint commutant is spanned by $I$ and $K$, since the single turns are skew. Consequently $Z_0$ is constant within each sector. Write $f=\mathrm{tr}(\Pi_+Z_0)$. Extracting the blocks and extending by affinity gives

$$
F(\rho,\sigma)=2(1-f)\Pi_-(\rho\otimes\sigma)\Pi_-
+2f\Pi_+(\rho\otimes\sigma)\Pi_+,\qquad 0\le f\le 1.
$$

The same $f$ applies to **every** local input in the family. The witness pair in assumption 4 forces $f=0$. If its forbidden weight is bounded by $\epsilon$, then $f\le\epsilon$ for all inputs under the exact preparation assumptions. No direct measurement of a hidden phase angle is used in the proof.

For packet spaces take a finite span containing the desired inputs and the witness packets on each side. The argument works on that span. It extends to trace-class mixtures by spectral decomposition and bounded positivity of the remainder. Disconnected superselection sectors require separate witnesses or a further consistency assumption.

### Numerical reconstruction without supplying the sign

The code starts from 136 real entries of an arbitrary symmetric 16 by 16 matrix. It builds the forbidden projector by diagonalizing the translation invariant. It then solves the homogeneous commutation and support equations by singular value decomposition. Neither $K$ nor a target density appears in those equations. The sign and positivity are checked afterwards.

| Local bases on each side | Linear dimension from mixtures | With spectrum condition |
|---|---:|---:|
| $Z$ only | 40 | 33 |
| $Z,X$ | 10 | 3 |
| $Z,X,Y$ | 2 | 1 |

These are dimensions before normalization, not counts of physical states. $Y$ uses the two relative quarter-turn superpositions. Already with $Z,X$ every surviving matrix is supported in the shared sector. Adding $Y$ leaves one dimension, whose trace-one solution is $\Pi_-/8$. Extracting its blocks reproduces all 36 input pairs. The ordinary real maximally mixed product would put **1/8** of its weight in the negative spectral subspace.

## 5. In what sense are the sources independent?

For the selected composition and compatible local effects $E,H$,

$$
\mathrm{tr}\big[F(\rho,\sigma)(E\otimes H)\big]
=\mathrm{tr}(\rho E)\,\mathrm{tr}(\sigma H).
$$

The term involving $K$ vanishes. For example, $\mathrm{tr}(\rho J_A E)=0$ since $J_A E$ is skew and $\rho$ symmetric. Both real partial traces are the input states. Every permitted local operation commuting with its own $J$ preserves the sector. Unrelated phase shifts or translations of the two sources are allowed. There is **no** shared emission time, shared random angle, communication channel or prediction of correlated local readings from this rule alone.

There is a cost. Any ordinary real product or convex mixture of such products has $\langle K\rangle=0$ by skew symmetry. The selected product has $\langle K\rangle=-1$. Thus independent preparation in this theory cannot simultaneously mean separability in the unrestricted real product theory [3,4]. The formula defines composition from the start. Using $\Pi_-$ as a physical filter on the ordinary product would succeed only half the time. Neither proof provides a device for locally repairing that product.

For $n$ systems let $J_j$ now denote the turn acting on factor $j$. The shared space has projector

$$
\Pi^{(n)}=\prod_{j=2}^n\frac{I-J_1J_j}{2}.
$$

It is the space where all turns act alike. Any spanning tree of pairwise equalities gives the same projector. The normalized product is $2^{n-1}\Pi^{(n)}(\bigotimes_j\rho_j)\Pi^{(n)}$. Sequential composition is independent of bracketing, and discarding factors gives the corresponding composition of those left. Each additional independent factor contributes one projector with trace weight $1/2$ because $\mathrm{tr}(\rho_jJ_j)=0$.

### Return to the two-source failure

Prepare singlets $AB$ and $CD$ at independent sources, composing the two source outputs by the selected rule. Each singlet input is the phase-invariant density $P_{\mathrm{singlet}}/2$ on its real two-plane. A fixed real vector representative would instead be averaged over its phase by the composition. The simulation assumes the singlets as inputs here. The proof concerns the relation **between** the two sources. It requires that the source families admit the preparations above, or the independent changes of motion from section 2.

| Check | Ordinary real product across sources | Selected composition |
|---|---:|---:|
| Opposite weight for $BC$ | 1/2 | 0 |
| Nine separate spin correlations on $BC$ | All zero | All zero |
| Reduced states on $AB$ and $CD$ | Original singlets | Original singlets |
| Weight of each of four specified Bell reports on $BC$ | 1/8 | 1/4 |
| No report with those same four effects | 1/2 | 0 |

The four effects are the rank-two Bell projectors of [note 04](../ProjectionGeometry/README.md) supported on $\Pi_-$. On the full real product we assign the complement to no report. For either preparation the outer pair $AD$, conditioned on a report, has the corresponding Bell parities. The unconditioned middle spins remain uncorrelated. The table compares this particular readout, not every conceivable real measurement. The selected composition gives the familiar complex prediction [5].

## 6. What remains open

The first route assumes independent transformations act on the full candidate state without changing its hidden sign. The second assumes coherent control and equality of equivalent mixtures at the joint-state level. They are alternative sufficient hypotheses. Neither follows from the Lorentz metric alone. A theory allowing the hidden composition to depend on the preparation procedure can evade the second route.

We still need a physical account of why the local phase operation represents spacetime translations and why the requisite controls or mixture equivalences should hold. Zero four-momentum, constrained mode families, interacting fields, gauge restrictions and identical-particle symmetrization are outside the derivation. The argument does not explain individual measurement outcomes, require a future boundary, or establish extra spatial dimensions. No claim of priority is made.

### Reproduce and compare

Run `python3 IndependentSources/check.py` from the repository root with NumPy installed. The [script](check.py) checks the numerical reconstruction, the countermodel, 500 local tests, three-source consistency, two-singlet swapping, 4,096 null pairs, 8,192 bounded-energy pairs and 120 relative sign patterns. See the [expected output](results.txt). These are algebraic checks and synthetic data.

1. [M. Keyl, lecture notes on quantum field theory](https://exqm.de/wp-content/uploads/2018/03/Keyl_Course_QFT1and2.pdf), remark 1.28, on the spectrum condition. [W. N. Polyzou, *Cluster properties in relativistic quantum mechanics of N-particle systems*](https://arxiv.org/abs/nucl-th/0201013), equation 32, on free translation generators.
2. [V. Moretti and M. Oppio, *Quantum theory in real Hilbert space*](https://arxiv.org/abs/1611.09029). Poincaré symmetry and a preferred complex structure for an elementary relativistic system. The independent composition question here requires additional assumptions.
3. [M.-O. Renou et al., *Quantum theory based on real numbers can be experimentally falsified*](https://arxiv.org/abs/2101.10873). Independent-source restrictions for ordinary real composition.
4. [M. Weilenmann, N. Gisin and P. Sekatski, *Partial independence suffices to rule out Real Quantum Theory experimentally*](https://arxiv.org/abs/2502.20102). Resources required to recover complex correlations while keeping ordinary real composition.
5. [*Completion principles, real commutants, and positive-frequency geometry for orthogonal Hilbert representations*](https://pisrt.org/psr-press/journals/oms/01-vol-10-2026-issue-1/completion-principles-real-commutants-and-positive-frequency-geometry-for-orthogonal-hilbert-representations/), §8, definition 9 and theorem 6. The balanced tensor product is established mathematics. The question here is which physical and preparation assumptions select it.
