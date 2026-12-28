# 29X · Time translates, a surface mark and a measurable return bound

[Reader's account](translate.md) · [Prior theorems and predeclared comparison](translate-protocol.md)

## 1. A pair of genuine delays

Let $T(u)=\exp(-iuH_S/\hbar)$ and $E(u)=\exp(-iuH_A/\hbar)$ be strongly continuous free time translations. The signal Hamiltonian $H_S$ is bounded below. Use normalized pure inputs $\psi_j=T(t_j)\psi$. The apparatus starts in a fixed normal state independent of j. Purify it as a, with an inert reference included throughout. Require a unitary U commuting with **all** $T(u)\otimes E(u)$, or an isometry intertwining corresponding input and output translations. Free common transit has been removed. The apparatus must include any clock, controller, reservoirs and scattered modes excluded from the returned signal. The comparison is at common reference planes with the same apparatus preparation. This is stronger than equality of mean input and output energies on the two trials.

**Claim.** If the returned signal state on each of the two named inputs equals the original pure state, the full output vectors have the form $\psi_j\otimes a_*$ with the **same** auxiliary vector, including phase. There is no residual dephasing on their span and no accessible timing information in any part of the apparatus. Neither a sharp measurement nor a pointer commuting with energy was assumed.

**Proof.** Purity first gives $\Psi_j=U(\psi_j\otimes a)=\psi_j\otimes a_j$. Conservation and unitarity give for every real u
$$
s_{01}(u)\langle a|E(u)|a\rangle
=s_{01}(u)\langle a_0|E(u)|a_1\rangle,\qquad
s_{01}(u)=\langle\psi|T(t_1-t_0+u)|\psi\rangle.
$$
For possibly different input and output apparatus, use their respective translations on the two sides. The scalar factor is a shifted Fourier transform of a probability measure on a half-line. Subtracting a constant from $H_S$ only adds a phase. With nonnegative spectrum the transform extends continuously to the closed lower half-plane and analytically to the interior, by the spectral theorem and exponential damping. If it vanished on a real open interval, Schwarz reflection across that interval followed by the identity theorem would force it to vanish identically. At zero delay it equals one. This is the [positive-energy argument of Hegerfeldt](translate-protocol.md).

Thus some sequence $u_k\to0$ allows cancellation, even if $s_{01}(0)=0$. Strong continuity gives $\langle a_0|a_1\rangle=1$. This fixes even a relative phase. Apply pairwise for any family. No finite energy moment of either system is needed. More generally the proof requires only that zero be an accumulation point of nonzero cross amplitudes. For two nonorthogonal inputs u = 0 alone suffices, as in the usual no-information argument.

The conclusion uses the **joint** symmetry. A phasor angle, a source phase drawn afresh, or a time-dependent controlled gate is not a proof of such symmetry.

## 2. Failure cases and a finite-error version

* A strictly degenerate socket label commuting with signal energy can be copied into degenerate storage, leaving the input wave intact. The alternatives cannot be related by time evolution of that label. This is how a controlled clock model can remain mathematically consistent.
* Swapping the pulse into an identical blank receiver commutes with summed energy and leaves the receiver in the pulse state. It sacrifices the return. Reading energy coherences later may need another reference.
* For a generator of translations on the line, $H_S=-i\hbar\partial_x$, take two translates of the same compactly supported wave packet and a second compact packet with $H_A=-i\hbar\partial_y$. Choose translations far enough apart that the two supports of $x-y$ are disjoint. Flip a degenerate memory bit on only the second relative interval. This pointwise unitary commutes with simultaneous translation, leaves both packets intact and writes an exact mark. Both generators are unbounded below. It is a counterexample to dropping the spectral restriction altogether, not a positive-energy optical device.
* Take a packet with energy probabilities $2^{-d}\binom{d}{k}$ at $k\Delta$, $0\le k\le d$. At half a beat the cross overlap vanishes to order d. At additional delay u its magnitude is $|\sin(u\Delta/(2\hbar))|^d$ by the binomial identity. For $d\ge2$ the matrix element of $H_S$ between the two states vanishes too. Copying these labels to a degenerate bit by a controlled operation preserves mean energy on their entire two-dimensional span because the compressed Hamiltonian is scalar. It violates strict conservation. The [overlap table](translate-overlap.csv) tests orders 1, 2, 3 and 5. This explains why the derivative at zero can miss the obstruction.

For an imperfect return write $\Psi_j=\psi_j\otimes\gamma_j+r_j$, projecting onto the named signal. Thus $\|\gamma_j\|^2=1-e_j$ and $\|r_j\|=\sqrt{e_j}$. By subtracting the projected cross matrix element one side at a time and using unitarity,
$$
|s_{ij}(u)|\left|\chi(u)-\langle\gamma_i|E(u)|\gamma_j\rangle\right|
 \le\sqrt{e_i}+\sqrt{e_j},\qquad
\chi(u)=\langle a|E(u)|a\rangle .
$$
This uses only contraction of the projection and includes the residual-residual term once. For example define
$$
D_{ij}(u)=\sqrt{2(1-\operatorname{Re}\chi(u))+
2(\sqrt{e_i}+\sqrt{e_j})/|s_{ij}(u)|}.
$$
Then $\|\gamma_0-\gamma_1\|\le D_{01}(u)+D_{11}(u)$ by inserting $E(u)\gamma_1$ and bounding both distances. Use a common scalar energy shift to make $\chi$ real and positive at the selected u if useful. On a coherent superposition tagged with two orthogonal reference states, projecting each tag onto its own correct signal and testing the antisymmetric combination of the two accepted branches gives probability $\|\gamma_0-\gamma_1\|^2/4$ per launch. There is no conditioning on acceptance. A small $s_{01}$ can make this bound vacuous. No uniform positive error floor independent of apparatus resources follows.

## 3. Two frequencies, four transition histograms

Assume a closed two-level signal at input and output. Subtract a common carrier energy. The levels are $0,\Delta$, with $\Delta=\hbar(\omega_1-\omega_0)>0$ under the quantum calibration. The two equal superpositions $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$ are time translates by $\pi\hbar/\Delta$, modulo a carrier phase. They are orthogonal even though a small shift mixes them. Let e be the mean probability of the wrong sign on these inputs, and f the mean change-of-level probability on the two energy inputs. In the earlier binary return model the Schur contrast $K_{01}=\kappa$ is real. That map is a random application of the frequency exchange X with weight $(1-\kappa)/2$, so $e=0$, $f=(1-\kappa)/2$. A controlled superposition of identity and X on a blank ancilla gives the same channel if strict energy accounting is waived.

For an arbitrary joint device use the purified output columns
$$
|0\rangle a+|1\rangle b,\qquad |0\rangle c+|1\rangle d.
$$
Here a now denotes the first output component. Direct expansion of the two time tests gives
$$
4 e=\|a-d\|^2+\|b-c\|^2,\qquad 2 f=\|b\|^2+\|c\|^2 .
$$
For a common measurement of the final apparatus energy with bins m, let $A_m,B_m,C_m,D_m$ be the subprobabilities of those four components in bin m. They are obtained in two experiments grouped by whether the frequency changed. The two input histograms for **stay and change**, in that order, are $(A,B)$ and $(D,C)$. Their total masses are both one. Projecting to the bins and using the reverse triangle inequality gives
$$
\boxed{ e\ \ge\ e_{\rm hist}
=\frac14\sum_m[(\sqrt{A_m}-\sqrt{D_m})^2+
              (\sqrt{B_m}-\sqrt{C_m})^2]. }
$$
This part is kinematic and holds even with no energy conservation. Discarding the stay/change flag weakens it to $(1-F)/2$, with $P=A+B,\ Q=D+C,\ F=\sum_m\sqrt{P_mQ_m}$. Use spectral measures with densities relative to their sum for continuous energies. Coarse binning weakens the bound.

**Tightness for resolved finite ladders.** Suppose apparatus input and output energy levels are $m\Delta$ for $0\le m\le N$, with degeneracy allowed. Write w for the input probabilities. Exact conservation gives the flux identities
$$
A_m+B_{m-1}=w_m=D_m+C_{m+1},\qquad B_N=C_0=0,
$$
taking absent indices as zero. For example, a low input and a flip seen at apparatus energy $m-1$ came from battery level m. Conversely any nonnegative normalized such data are possible with the optimal e if freedom to choose the input phases and a degenerate two-state flag is available.

Prepare $\sum_m\sqrt{w_m}|m,0\rangle$. In the energy shell of $|0,m,0\rangle$ rotate it toward $|1,m-1,1\rangle$ with squared sine $B_{m-1}/w_m$. Rotate $|1,m,0\rangle$ toward $|0,m+1,1\rangle$ with squared sine $C_{m+1}/w_m$. Skip zero denominators and forbidden transitions. These are disjoint pairs of basis vectors. Positive sine and cosine align a with d and b with c in every final energy bin. This is an explicit commuting unitary. It saturates the histogram bound with equal errors on the two signs. The flag indicates a frequency change. There is no assertion that this same flag is a correct arrival label. Fixed mixed inputs or restricted controls may do worse.

## 4. Width and spread without full histograms

With finite apparatus energy means, total conservation on the two frequency inputs gives
$$
\mathbb E_Q E-\mathbb E_P E=2\Delta f .
$$
The apparatus gains on downward transitions and loses on upward ones. Its net average gain for a uniform frequency input can be zero. A constraint on the difference of means is not a prescribed deposit.

Let $\sigma$ be the standard deviation of final apparatus energy in the pooled distribution $M=(P+Q)/2$. With $z=(Q-P)/(Q+P)$ on the common support, $\mathbb E_M z=0$, $F=\mathbb E_M\sqrt{1-z^2}$, and $\mathbb E_M z^2\le1-F^2$. Cauchy–Schwarz gives $\Delta f\le\sigma\sqrt{1-F^2}$. Thus, for positive spread,
$$
 e\ge\frac{1-\sqrt{1-(\Delta f/\sigma)^2}}2.
$$
For zero spread necessarily $f=0$. If all final energies are in an interval of width W, use $\sigma\le W/2$ by centering at the midpoint. Then
$$
\boxed{2\Delta f\le W,\qquad
e\ge\frac{1-\sqrt{1-(2\Delta f/W)^2}}2.}
$$
The width is a support bound on the **whole final apparatus**, not an initial clock range or the width of a typical observed subset. A zero width precludes a frequency change. Use the true energies for moment calculations, or bound binning error. The histogram-conditioned minimum in §3 is sharp. No sharpness of this width relaxation is assumed.

For $W=2\Delta$ the single-trial score has expectation $.8(1-e)+.2f\le.4+\sqrt{.4^2+.2^2}=.847213596$ by the unit-circle inequality. It does not require fitting f to .4. Compare to .88 for the unconstrained ideal, then move each rate adversely by .002 for the [binomial design](translate-cost.csv). Timing and frequency preparations and analyzers require a phase reference. They are outside the tested device, inaccessible during the interaction, and calibrated relative to the common transit. An uncounted reference coupling would defeat the proposed test.

## 5. Numerical checks

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/translate.py
python3 -B LoopPhase/translate_plot.py
python3 -B LoopPhase/verify.py
~~~

[Environment](README.md) · [Solver](translate.py) · [Designs](translate-data.csv) · [Fluxes](translate-flux.csv) · [Random devices](translate-check.csv)

The code launches both time states and both frequency states through complete unitary matrices. It checks the sector commutator, normalization, energy differences, subprobability reconstruction and each histogram inequality separately. For the external control only the kinematic histogram bound applies. The width column there shows the violated prediction, and zero spread with positive f already violates conservation. For 168 random unitaries in fixed energy blocks, the reconstructed histogram optimum agreed to below $7\times10^{-16}$. Random sampling only challenges the analytic bound. It never establishes optimality.

The wider example uses sine amplitudes on the interior clock levels and common swap probability .4 there. The overlap of a sine profile with itself shifted by two levels tends to one as the width grows, so the mismatch can approach zero. At width 128 the direct error is .00023903. With all phases erased the same device gives .2. Small-width recipes differ and need not give monotonically decreasing errors. Seeds 2912601 and 2912602. Absolute tolerance $10^{-9}$. Trial checks use 50,000 binomial replications per hypothesis. All results are mathematical or simulated.
