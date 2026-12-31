# Note 23B · When do all the pairs describe one wave?

[Research record and reproduction](README.md) · [Prior art and test design](pairs-protocol.md) · 27 December 2026

## The question at the bench

A three-path interferometer has three pairwise fringes. Put a different experimenter at each pair, let each choose a zero and a clockwise direction on their dial, and ask them to describe a single preparation. Can every report be correct on its own and the three reports together be impossible?

**Yes.** Imagine equal power in each arm. Arms 0 and 1 are exactly in step. So are 0 and 2. Now report that 1 and 2 are exactly out of step, using the same conventions throughout. Each pair can produce its own perfect fringe. A mixer that combines 0 and 1 destructively can leave an empty arm still showing interference with arm 2. That would let the next mixer report negative power. The inconsistent prescription has failed before anyone builds it.

**What fixes this?** Allow each neighboring pair of arms to mix in every reversible way available to a two-path system. Require the other arms to keep their individual intensities. Assume the pair readings describe the whole state. These conditions force compatible phase conventions and exactly the finite-dimensional complex density matrices. We can infer how a mixer has to change the fringes involving a third arm. We need no advance rule for that change.

This is a conditional reconstruction. [Hardy and Chiribella, D'Ariano and Perinotti](pairs-protocol.md) already addressed higher-dimensional states and relative phases. Here we keep the same coordinate system throughout and use overlapping mixers on a **single system**. The proof uses strong experimental premises. The frequencies we predict for this equipment are already given by ordinary quantum mechanics and classical wave coherence.

## What has become simpler?

For one fully coherent preparation the many pair readings collapse to one complex amplitude per arm. Choose a nonempty reference arm 0. Set its amplitude to $\sqrt{p_0}$ and use the fringe with each other arm to recover $\psi_i=\overline{z_{0i}}/\sqrt{p_0}$. Then $z_{ij}=\overline{z_{0i}}z_{0j}/p_0$. A statistical mixture can violate that last equality. There is no separate amplitude for each possible route between two detectors.

| Description | Real preparation coordinates | Prediction after a mixer $U$ |
|---|---|---|
| Direct pair measurements | $n-1$ weights and $n(n-1)$ fringe numbers | Need a compatibility rule |
| Recovered pure wave or conventional pure quantum state | $2n-2$ after normalization and common phase | $\lvert(U\psi)_a\rvert^2$ |
| General state or classical mutual intensity normalized to unit total | $n^2-1$ | $(U\rho U^\dagger)_{aa}$ |

The ordinary calculation starts with a complex amplitude or a positive matrix and the mixer. Our route accounts for that representation with four groups of premises below. It still needs each mixer's calibration, three real rotation parameters on its face plus possible phases on outside paths. One local fringe frame per pair is measured once. No individual timing, detector selection, energy spacing, length in spacetime or universal time law follows. The construction simplifies the list of pure-state coordinates. **It has yet to simplify the physical assumptions of conventional theory.**

## The theorem

Take $n\ge3$ paths numbered from 0. Write $e_a$ for the preparation entirely in path $a$. These assumptions concern all allowed preparations and operations, beyond any finite set of tests.

1. **Mixtures and complete readings.** A compact convex normalized body $\Omega$ is specified fully by $p_a\ge0$ with $\sum_a p_a=1$ and a vector in a real plane $V_{ab}$ for every unordered pair. Denote the vector by $z_{ab}$ in any local orthonormal frame. These are affine coordinates. A change of phase origin or reflection in one plane initially says nothing about any other plane.
2. **Two-path geometry.** Every input obeys $|z_{ab}|^2\le p_ap_b$. One physical motivation is a filter that keeps the pair's weights and fringe, with a valid conditional bit whenever transmission is nonzero. On the face supported on a pair, *all* points satisfying this inequality occur. This is the three-dimensional ball of [23A](dial.md). The filter behavior for larger inputs is extra.
3. **Reversible controls.** Affine reversible operations on a connected graph of pairs realize every proper rotation of each active face, with each outside weight fixed on every input. We can compose and invert operations. We may take limits for tests of closed state constraints. No promise is made about other fringes.
4. **Readout.** Path weights are directly testable and probabilities of other tests are affine. To implement arbitrary binary effects we also allow classical randomization of output labels.

**Conclusion.** In suitable fixed orthogonal frames put $\rho_{aa}=p_a$, $\rho_{ab}=z_{ab}$ for $a<b$ and $\rho_{ba}=\bar z_{ab}$. Then $\Omega$ is precisely the set of complex positive semidefinite matrices of trace one. The closure of the controls contains all special unitary conjugations. The possible binary effects, up to limits under premise 4, are $\mathrm{tr}(E\rho)$ with $0\le E\le I$. This last statement alone gives no instrument for a general joint measurement or update after an outcome.

## Proof

### 1. Keeping other intensities fixed rules out feedback from their fringes

The path states and differences of opposite balanced pair states span the unnormalized real vector space. An affine automorphism therefore extends uniquely to a linear map preserving the trace, by adjoining the normalization coordinate. The automorphism group is compact. Indeed images of a fixed affine basis are bounded, as are images under inverses. Taking convergent subsequences for maps and inverses preserves invertibility and the body. Work in the closed group generated by controls. It is a compact matrix Lie group.

Take an edge named $0i$ for now. Its subgroup fixing all outside populations preserves the active ball in both directions. On that ball it acts orthogonally in the coordinates

$$
(2\Re z_{0i},2\Im z_{0i},p_0-p_i).
$$

This follows from the affine symmetries of a Euclidean ball. Each outside path $e_j$ is fixed because a zero population kills every incident fringe. A plane $V_{jk}$ of two outside paths maps to itself orthogonally by restricting to that face and fixing the two poles.

For a remaining plane $V_{0j}$ choose the pure pair input

$$
(1-\epsilon)e_j+\epsilon e_0+\sqrt{\epsilon(1-\epsilon)}\,v,
\qquad v\in V_{0j},\quad |v|=1 .
$$

The output has support in $0,i,j$, total active weight $\epsilon$, and $|z_{0i}|\le\epsilon/2$. Subtract the images of the two weighted poles, divide by $\sqrt{\epsilon(1-\epsilon)}$ and let $\epsilon$ decrease to zero. The active coordinates of the image of $v$ vanish. The same proof works for $V_{ij}$. Hence the four-dimensional space $V_{0j}\oplus V_{ij}$ is invariant and cannot change active readings. In particular the face action determines the active readings on *all* inputs.

A rotation exchanging two poles thus exchanges their weights for every state. Edge swaps in a connected graph generate every permutation of the populations. Conjugating the original controls by such swaps supplies the full connected rotation group on any desired pair, including every pair with a common pivot 0. The conjugating map takes the relevant face bijectively to a face and restricts there to a ball isometry.

### 2. Outside fringes have to rotate without distortion

Fix a reversible mixer and a spectator $j$. Let $\alpha$ be the fraction sent from $e_0$ to path 0. Then $e_i$ sends $1-\alpha$ to path 0. The pair inequality on the input of step 1 gives bounds $\sqrt\alpha,\sqrt{1-\alpha}$ for the two component lengths of the image of each unit vector from $V_{0j}$. The bounds interchange for a unit vector from $V_{ij}$. Thus every column of the four-dimensional block has length at most one. The same holds for its inverse. Hadamard's determinant inequality in both directions forces equality and orthogonality. For any unit vector from either plane, the two separate bounds must both be attained.

### 3. Infinitesimal mixers leave two possible senses of rotation

The differential of the restriction to the active face maps onto $\mathfrak{so}(3)$. Indeed the compact subgroup has closed image containing $SO(3)$, and the differential has the Lie algebra of that image. Choose a real-linear lift $K_i(g)$ of the following two infinitesimal rotations, with $g\in\mathbb C$ and $\mathrm i$ the imaginary unit in the chosen local frame.

$$
\dot p_0=2\Re(\bar g z_{0i}),\quad
\dot p_i=-\dot p_0,\quad
\dot z_{0i}=g(p_i-p_0).
$$

The active phase drift is **zero** in these lifts. Other planes can have unknown drifts. A generator fixing all weights rotates each plane separately, by the face argument. Thus changes of lift with the same active restriction cannot change the off-diagonal block $B$ below. On $V_{0j}\oplus V_{ij}$ the generator has the form

$$
\begin{pmatrix} A & B_{ij}(g)\\ -B_{ij}(g)^t & F\end{pmatrix}
$$

with $A,F$ skew. An initial $e_i$ sends $\sin^2(|g|t)$ to path 0 after control parameter $t$. By step 2 a unit input in $V_{ij}$ has component length $|\sin(|g|t)|$ in $V_{0j}$. Dividing by $|t|$ near zero gives $B(g)^t B(g)=|g|^2 I$.

Let $J(x,y)=(-y,x)$. By real linearity $B(1)=O_{ij}$ is orthogonal and $B(\mathrm i)O_{ij}^t$ is skew orthogonal, using the mixed coefficient of $B(1+t\mathrm i)^tB(1+t\mathrm i)$. In two dimensions the latter is $s_{ij}J$ with $s_{ij}=\pm1$. Denote $\det O_{ij}$ by $e_{ij}=\pm1$, distinct from a path state $e_a$. For now **both** ordered controls use exactly the same raw frame on the unordered plane $V_{ij}$.

### 4. All senses can be aligned

Write $[A,B]=AB-BA$ and form $H_i=[K_i(1),K_i(\mathrm i)]/2$. This fixes all weights by step 1. Its rotation rates in the raw frames follow by multiplication.

| Plane | Rate in units of $J$ |
|---|---|
| $V_{0i}$ | $2$ |
| $V_{0j}$ | $s_{ij}$ |
| $V_{ij}$ | $-s_{ij}e_{ij}$ |
| Two outside paths | $0$ |

The unknown diagonal rotations commute in each plane. For example the two cross-block contributions on $V_{0j}$ are $(-B(1)B(\mathrm i)^t+B(\mathrm i)B(1)^t)/2=s_{ij}J$.

For any generator $D$ fixing every population, let $d_{ab}$ be its rate on each plane. The bracket $[D,K_i(1)]$ has active action $K_i(\mathrm i d_{0i})$ and preserves the outside weights. Uniqueness of the off-diagonal block and $O J=(\det O)J O$ give

$$
d_{0j}=s_{ij}d_{0i}+e_{ij}d_{ij}.
$$

Taking $D=H_j$ yields $2=s_{ij}s_{ji}-e_{ij}s_{ji}e_{ji}$. Both signed terms must contribute $+1$. Therefore

$$
s_{ij}=s_{ji},\qquad e_{ij}e_{ji}=-s_{ji}.
$$

For a third distinct nonpivot index $k$, $D=H_k$ gives $s_{kj}=s_{ij}s_{ki}$. Hence $s_{ij}=\tau_i\tau_j$, choosing $\tau_1=1$ and $\tau_j=s_{1j}$ for $j>1$. This includes the three-path case with just two nonpivot indices.

Reverse the pivot planes with $\tau_i=-1$, including the corresponding conjugation of the active parameter. This multiplies $s_{ij}$ by $\tau_i\tau_j$ and $e_{ij}$ by $\tau_j$. Now all $s$ are positive and opposite determinants on the shared raw plane are required. Choose the sense on $V_{ij}$ for $i<j$ making $O_{ij}$ proper, and use $z_{ji}=\bar z_{ij}$ for the reverse direction. Both ordered transfers are now of the form $a_{ij}g z_{ij}$ into $z_{0j}$, where $|a_{ij}|=1$.

### 5. The two choices of phase origin on a shared plane agree

Any Lie generator has zero first derivative of $p_0$ on the face $p_0=0$, since its flow is admissible for both signs of time. By subtracting opposite balanced inputs this also annihilates the $p_0$ row on vectors confined to $V_{ij}$. Apply it to $[K_i(g),K_j(h)]$ there.

$$
2\Re\left(\bar g a_{ji} h\bar z_{ij}-\bar h a_{ij}g z_{ij}\right)=0
$$

for every $z_{ij},g,h$. Consequently $a_{ji}=\bar a_{ij}$. Replace $z_{ij}$ by $a_{ij}z_{ij}$ for $i<j$ with conjugation for the reverse. Both offsets disappear. This step does not assign a phase to a zero fringe.

### 6. The allowed rotations enforce global positivity

The generator

$$
L_i(g)=\tfrac12[H_i,K_i(-\mathrm i g)]
$$

has the requested active action, the same uniquely determined cross transfers as $K_i(g)$ and no diagonal drifts on any outside plane, since planar rotations commute. In matrix coordinates this is exactly $[h,\rho]$ with $h_{0i}=g$, $h_{i0}=-\bar g$ and other entries zero. In particular $\dot z_{0j}=g z_{ij}$ and $\dot z_{ij}=-\bar g z_{0j}$. These skew-Hermitian generators give $\mathfrak{su}(n)$. Bracketing two distinct pivot mixers produces the other pair mixers with entries $-\bar g h'$ in position $ij$ for parameters $g,h'$. The two quadratures on the same edge generate the imaginary diagonal differences. Thus the closed group contains all special unitary conjugations.

For every unit vector $v$ rotate it to path 0. Then $v^\dagger\rho v$ is a nonnegative measured population. This proves positivity on every vector. Conversely the orbit of $e_0$ includes every rank-one projector and their convex hull includes every positive trace-one matrix by spectral decomposition. Both inclusions are necessary.

Finally the real trace pairing on Hermitian matrices represents every affine probability functional, absorbing the constant with $\mathrm{tr}(\rho)=1$. Its values on rank-one states require $0\le E\le I$. A spectral rotation followed by labeling path $a$ as success with probability equal to the corresponding eigenvalue realizes it. Pure preparations give the squared projection rule. This conclusion uses the operational probability meaning of path weights from the start.

## Attempts to break the proof

* **Keep all pair bounds, lose mixing.** The maximal pair-valid body contains $(2I-\mathbf1\mathbf1^t)/n$, with each pair positive and a global eigenvalue $2/n-1$. Independent changes of any local frame leave this entire body invariant, so no choice of frames can repair it. Even allowing an arbitrary phase flip on just fringe 12 of the equal three-arm wave produces an eigenvalue $-1/3$.
* **Disconnect the controls.** Partition four paths into $\{0,1\},\{2\},\{3\}$. Take the convex hull of ordinary pure states supported on at most two blocks. It has every full pair face and admits the 01 mixers. The equal wave on $0,2,3$ is missing. Its overlap with any allowed preparation is at most $2/3$ by projection. This shows why connectivity matters. Some disconnected examples may still have the full state space.
* **Lose complete readings.** Attach an extra coordinate $b$ with $-\rho\le bI\le\rho$, equivalently $|b|\le\lambda_{\min}(\rho)$. This convex body admits all the conjugations keeping $b$ fixed, and $b$ vanishes on every two-path face for $n\ge3$. Yet the affine test $(1+nb)/2$ can distinguish two states with identical pair data. Pair filters can discard $b$. Universality of pair tomography needs a separate physical argument.
* **Fit just two active coefficients.** A first numerical reconstruction of two lifts matched only the two coefficients changing $p_0$. It missed an active phase drift. The first seeded three-path case had maximum generator error **1.2127414868**. Matching all three face coefficients using the two lifts and their bracket fixed it. In the generator test those three columns are independent because the two rotations have independent transverse parts and their Lie bracket supplies the perpendicular direction.
* **Require opposite raw determinants immediately.** This failed the direct bracket check. The directed labels $(s,e)=(-1,-1)$ on both directions pass with zero residual. The determinant condition in step 4 depends on $s$ until the pivot senses agree. Both failed variants remain executable in [pairs.py](pairs.py).

## A measurable consistency test

A residual phase twist **after local calibration** differs from a coordinate change. Consider a proposed mixer on 01 with $g=-1$ run for angle $\pi/4$. Give its transfer from 12 to 02 an extra factor $e^{\mathrm i\delta}$ and the reverse the conjugate required by orthogonality. Keep the active action and the other mixer 02 conventional. The input with all entries $1/3$ can be prepared from path 0 by first leaving $1/3$ weight in 1 using only the 01 face, then splitting the rest equally between 0 and 2 with the right phases. The twisted gate would give

$$
p'_0=0,\qquad p'_2=1/3,\qquad z'_{02}=(1-e^{\mathrm i\delta})/(3\sqrt 2).
$$

The smaller eigenvalue of this 02 block is

$$
W_{\rm twist}=\frac{1-\sqrt{1+8\sin^2(\delta/2)}}6.
$$

It is negative for any nonzero twist modulo a turn. This is an impossibility for the stated model. No instrument needs to report negative counts.

**Bench design.** Before taking data choose $\delta=\pi/3$ and fix the final 02 analyzer to the normalized lower eigenvector of the displayed block. Do not refit it for each input. Use narrowband mutually coherent beams, matched polarization and pulse shape, independently calibrated phases, splitting ratios, total incident power and dark baseline. Apply the same sequence to the three single paths and the three balanced in-phase pairs. Record the selected output's power divided by fixed unit incident power. Keep every scheduled trial including no output. With $r_{ab},r_a$ the six means, form

$$
W=\tfrac23(r_{01}+r_{02}+r_{12})-\tfrac13(r_0+r_1+r_2).
$$

Under complete pair readings the target preparation has this same affine expansion in the six calibration states, as is verified entry by entry. A seventh direct preparation can check the identity separately. Every individual prediction for the six preparations in [the adverse example](triangle.csv) lies in $[0,1]$. Together they give **−0.122008**. A physical affine test on the target requires $W\ge0$. The ordinary mixer and the reconstructed model at this *same fixed analyzer* give $(1-1/\sqrt3)/6=$ **+0.070442**, because only the 2 component survives in that block. With the zero-twist analyzer both would give zero. A mismatch of input phases, variable loss, preparation-dependent drift or an analyzer changed between settings can corrupt the comparison.

**Prospective precision.** Use one primary contrast. For independent bounded readings in $[0,1]$, 20,000 trials per input give simultaneous 99% two-sided Hoeffding radii $\sqrt{\log(1200)/40000}$ on the six means. The sum of absolute coefficients is 3, so the radius on $W$ is at most 0.03995. Require a separate deterministic allowance at most 0.010 in the contrast for all systematic errors including reference and phase preparation. A coordinate discrepancy changes any allowed effect by at most $\sum_a|\Delta p_a|+\sum_{a<b}|\Delta z_{ab}|$ by testing the path poles and opposite balanced pair states. Propagate this with the same absolute weights. If the bounds need statistical calibration, allocate error probability to that calibration as well. Do not clip noisy data to force the assumed range.

Reject a specified prediction when the extended interval excludes it. An upper endpoint below zero would challenge the combined compatibility premises and calibration. A lower endpoint above −0.1220085 rejects the specified twist up to rounding (use the exact formula in analysis). This is a sensitivity estimate for a consistency check, with six simulated angles and **one** primary contrast. It does not distinguish classical coherent optics from quantum mechanics.

## Independent checks and limits

[Protocol commit 5cb0057](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/5cb00579ee6f3da13dd8c588930b52a1a3043c03) preceded calculation. The [script](pairs.py) receives real generators with arbitrary offsets, reflections and phase drifts. It reconstructs the frames from those operators alone. For 48 seeded cases at each of 3, 4 and 5 paths, compare held-out mixtures and combined evolutions via a real matrix exponential, the inferred complex evolution and the original complex reference. The largest coordinate error was $1.96\times10^{-14}$ or less, below the frozen $10^{-10}$ threshold. [All residuals](frames.csv). This checks recovery on a known input family. The proof supplies the converse.

For the [orientation checks](orientations.csv), direct real block multiplication tests all 16 local assignments first. Factor out every failure before checking the remaining triangles, with independent search over all pivot reflections.

| Paths | Raw assignments | After two-direction tests | Consistent |
|---|---:|---:|---:|
| 3 | 16 | 4 | 4 |
| 4 | 4,096 | 64 | 32 |
| 5 | 16,777,216 | 4,096 | 512 |

These are exact combinatorial counts, with pruning. They are not observations or independent trials. The continuous offsets are covered algebraically in step 5. The [triangle table](triangle.csv) compares indirect reconstruction, diagonalization and the closed formula. No laboratory data or fitted parameters enter.

**Next.** Determine which continuous time evolutions preserve the recovered body, what identifies the generator with energy, and what distance minimization adds to that prediction. Keep the time dial, physical elapsed time and the scale of action distinct.
