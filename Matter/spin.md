# 25D · Two turns can leave a sign

28 December 2026 · [Research record and reproduction](README.md) · [Literature and tests](spin-protocol.md) · [The earlier phase dial](../StateGeometry/dial.md)

Turn a book halfway around a horizontal axis, then halfway around a vertical axis. Try the two turns in reverse order, keeping the axes fixed in the room. The book ends up the same way. So does the direction of a spin measured on either path.

Now send a wave through both histories. If its internal state transforms like a spin of one half, the two waves reach the end with **opposite signs**. A combiner that sends matching waves to one exit sends these waves to the other. A detector can reveal something no final photograph of the book could show.

Why compare the orders? Each path encounters each device once. Any fixed extra phase attached to one device appears on both paths and cancels. This makes the sign easier to isolate than it would be with an extra full turn placed in just one arm. A phase error particular to one *path* still matters.

![Sign change with spin, calibrated output guarantee and four devices with identical individual axis tests](spin.png)

The ideal sign and the order experiment are [established results](spin-protocol.md). We asked a practical follow-up. **If the two devices each score 99% against their intended half-turns, at least 96.04% must reach the difference exit** under the specified two-state order comparison. We allowed ordinary quantum noise and even a shared classical fluctuation in the calibrations. The guarantee assumes the apparatus preserves coherence between the orders.

The last panel shows why we need a bound. When the individual readings are much less informative, six identical readings can go with anything from zero to full signal. We give explicit devices for those outcomes below.

## What geometry buys us

The half angle follows once physical rotations act faithfully on the three coordinates of a two-state wave. One turn around a fixed axis of this sphere lifts to half a turn of the two-component amplitude. Two turns restore the amplitude. The construction relates the two descriptions. It leaves the choice of a physical system with this response to experiment.

The same two-component algebra works on a classical optical bench. A pair of wave plates can simulate the sign. That demonstration alone would not establish that a photon is a massive spin-one-half particle. In particular a physical rotation about a beam rotates the linear polarization by its physical angle and rotates the corresponding Stokes coordinates by twice that angle. The identification of a laboratory rotation with a specific internal transformation requires calibration.

There is a second, independent sign. Exchanging the locations of two identical particles is a different experiment from turning one. The nonrelativistic geometry so far allows either exchange choice at either spin. This is a failure of that geometry as a complete explanation of the observed spin–statistics connection.

## Technical appendix

### 1. Which rotations?

Use the complex two-state description of [23B](../StateGeometry/pairs.md). A density matrix has the form $(I+\mathbf r\cdot\boldsymbol\sigma)/2$. The three Pauli matrices $X,Y,Z$ obey

$$
 (\mathbf a\cdot\boldsymbol\sigma)(\mathbf b\cdot\boldsymbol\sigma)
 =(\mathbf a\cdot\mathbf b)I+i(\mathbf a\times\mathbf b)\cdot\boldsymbol\sigma .
$$

Assume continuous reversible physical rotations act on the Bloch vector as the corresponding rotations of space in a fixed frame. Their action is implemented up to scalar phase by

$$
 U(\mathbf n,\theta)=\cos(\theta/2) I-i\sin(\theta/2)\,\mathbf n\cdot\boldsymbol\sigma .
$$

Direct conjugation gives Rodrigues' rotation formula. Any two unitaries with that action differ by a scalar because their ratio commutes with the whole matrix algebra. Fixing determinant one and lifting continuously from the identity leaves no further sign choice on a given path. The lift of $2\pi$ ends at $-I$ and of $4\pi$ at $I$. On a single ray $-I$ is invisible. A scalar dynamical phase on a separately controlled arm could disguise or imitate it. The lift itself supplies no stopwatch or unit of action.

More generally take a finite irreducible continuous unitary representation of the rotation cover $SU(2)$. With dimensionless angular momenta $[J_x,J_y]=iJ_z$ and cyclic relations, a highest $J_z$ weight $j$ gives Casimir $j(j+1)$ using $J_+|j\rangle=0$. Lowering from weight $m$ gives norm squared $(j+m)(j-m+1)$ on a normalized weight vector. Termination requires bottom weight $-j$, so $2j$ is a nonnegative integer. Exponentiating $-2\pi i J_z$ thus gives $(-1)^{2j}I$. This is the standard angular momentum argument, conditional on the representation. A reducible device with unresolved sectors may mix responses.

A particularly useful loop compares $U_x U_z$ and $U_z U_x$ for half-turns. In the defining representation they are products of $-iX$ and $-iZ$, so the group commutator is the central element $-I$. It maps to $(-1)^{2j}I$ in spin $j$. Multiplying either lift by any scalar phase leaves the commutator unchanged, as in [Pollmann and Turner Eq. 9](spin-protocol.md). The two ordinary spatial rotations commute. A description retaining only the final direction cannot supply this relative sign.

For two lossless qubit gates with rotation angles $a,b$ and axes enclosing angle $\gamma$, an ideal balanced comparison gives

$$
 p_-=\sin^2(a/2)\sin^2(b/2)\sin^2\gamma .
$$

Indeed the difference amplitude is half the commutator and the Pauli product formula gives its squared norm for **any** normalized input. For perfect orthogonal half-turns and arbitrary spin with relative path phase $\delta$ and real environment overlap $v$ the reading is $(1-(-1)^{2j}v\cos\delta)/2$. Losing the path coherence gives $1/2$. These statements use the specified histories and do not certify indefinite causal order.

### 2. What three axis readings per device tell us

For the noisy calculation assume independent trace-preserving completely positive qubit channels with Kraus matrices $A_i,B_j$. Use a maximally mixed target, an independent balanced coherent path and the same pair of environment labels $i,j$ attached to the two orders. This **pairing** is a physical assumption. Merely building different noisy copies in two arms need not implement it. The established [switch formula, Gao et al. Eq. 8](spin-protocol.md) gives

$$
 p_-=\tfrac18\sum_{ij}\|A_i B_j-B_j A_i\|_F^2 .
$$

Write $A_i=a_{i0}I+\mathbf a_i\cdot\boldsymbol\sigma$ with possibly complex coefficients. Define $C=\sum_i\mathbf a_i\mathbf a_i^\dagger$ and analogously $D$ for $B$. Use $p_\ell=\sum_i |a_{i\ell}|^2$ for $\ell=0,x,y,z$, and $q_\ell$ for $B$. They are nonnegative and sum to one per channel by the trace of the completeness condition. The spatial triples are the diagonals of $C,D$. These quantities are unchanged by a unitary remixing of Kraus labels.

Prepare both signs of axis $j$ equally and measure the probability $s_j$ of retaining the sign after the device. Averaging the squared amplitudes $a_{i0}\pm a_{ij}$ gives $s_j=p_0+p_j$, even for a nonunital device. Hence

$$
 p_0=(s_x+s_y+s_z-1)/2,\qquad p_j=s_j-p_0 .
$$

Equivalently $p_x$ is the probability of the $X$ Bell outcome if one half of a normalized maximally entangled pair goes through the device and the joint readout is the Pauli Bell basis. This follows from $\langle\Phi|(X^\dagger A_i\otimes I)|\Phi\rangle=\mathrm{Tr}(X^\dagger A_i)/2$. This target score is entanglement fidelity, distinct from the mean pure-state gate fidelity.

The Hermitian norm of the complex bilinear cross product obeys $\|\mathbf a\times\mathbf b\|^2=\|\mathbf a\|^2\|\mathbf b\|^2-|\mathbf a^\dagger\mathbf b|^2$. Thus

$$
 p_-=\alpha\beta-\mathrm{Tr}(CD),\quad
 \alpha=1-p_0,\quad \beta=1-q_0 .
$$

**Sharp interval for independent channels.** Let $w_j=\sqrt{p_j q_j}$ for the three axes, $S=\sum_j w_j$, $L=\max(0,2\max_j w_j-S)$. Then the entire possible range is

$$
 \boxed{\quad \alpha\beta-S^2\le p_-\le \alpha\beta-L^2 .\quad}
$$

To prove it, write the overlap as the squared norm of the sum of three arrays with entries $\overline{a_{ij}}b_{kj}$, indexed by $i,k$ with fixed axis $j$. Their lengths are $w_j$. The triangle and reverse triangle inequalities give the bounds. These inequalities alone do not guarantee physical channels attaining them.

For attainability choose $A=\sqrt{p_0}I+i\sum_j\sqrt{p_j}\,\sigma_j$, which is unitary. For $B$ choose $B_0=\sqrt{q_0}I$ and $B_h=\sum_j\sqrt{q_j}\,u_{jh}\sigma_j$ for $h=1,2$, where each $u_j$ is a real planar unit vector. Each real Pauli combination squares to its squared length times $I$, so completeness holds and the required diagonal weights are exact. The overlap reduces to $\|\sum_j w_j u_j\|^2$. Parallel vectors reach $S$, opposing the longest reaches $L$ if it dominates, and otherwise a closed triangle reaches zero. Zero lengths pose no problem. Continuous planar rotation fills every intermediate value. The [polygon condition](spin-protocol.md) is familiar. Trace-preserving attainment is important here.

**Worked ambiguity.** Put $A=(X+Y+Z)/\sqrt3$ and require $q_0=0$, $q_x=q_y=q_z=1/3$. Each sign survival is then $1/3$ for both devices. Using $B=A$ gives 0, changing the sign of $Z$ in $B$ gives $8/9$, and uniformly random Pauli turns give $2/3$. Two Kraus matrices $(X-Y)/2$ and $(X+Y-2Z)/\sqrt{12}$ give 1. The last two examples are mixtures. A single qubit unitary alone cannot fill this interval with these fixed diagonal readings.

### 3. A guarantee with two scores that survives shared classical drift

Let $f=p_x$ and $g=q_z$. Use only the $y$ component of the cross product, up to sign $a_{ix}b_{jz}-a_{iz}b_{jx}$. The norms of its two arrays are $\sqrt{fg}$ and $\sqrt{p_z q_x}\le\sqrt{(1-f)(1-g)}$. Thus

$$
 p_-\ \ge\ H(f,g)=\left[\max(0,\sqrt{fg}-\sqrt{(1-f)(1-g)})\right]^2 .
$$

For $f+g\ge1$ take half-turns about unit directions $(\sqrt f,0,\sqrt{1-f})$ and $(\sqrt{1-g},0,\sqrt g)$. They reach this bound exactly. If $f+g\le1$, both can use the single direction $(\sqrt f,\sqrt{1-f-g},\sqrt g)$ and give zero. The algebra resembles the fidelity composition bound of [Carignan-Dugas et al.](spin-protocol.md), applied here to the antisymmetric output of two orders.

Suppose the channels vary together with a classical variable drawn before each run, and conditional on it have the same switch pairing and independent channel description above. Require the same distribution in the separate calibrations and paired test. The bound persists for the **mean** scores. To see this set $x=2f-1,y=2g-1$, $a=\sqrt{1-x^2}, b=\sqrt{1-y^2}$. Where $x+y>0$, $H=(1+xy-ab)/2$. Twice the Hessian there has diagonal $b/a^3,a/b^3$ and off-diagonal $1-xy/(ab)$. Its determinant is $[1-(ab-xy)^2]/(a^2b^2)\ge0$ by Cauchy. The gradient goes to zero across the interior boundary $x+y=0$, matching the zero function on the other side. Continuity gives joint convexity on the closed square. Jensen gives $\mathbb E p_-\ge H(\mathbb E f,\mathbb E g)$. Constant choices still attain equality.

**Failure of the finer guarantee with memory.** Let the first gate choose $I$ or $X$ and the second $I$ or $Z$, each with equal probabilities. Independent choices force $p_-=1/4$ by the full interval. Using the same coin gives $1/2$ and using opposite coins gives 0, with unchanged marginal calibrations. The two-score floor here is zero. No bound for arbitrary path-dependent or quantum memory follows.

### 4. Why this does not yet explain exchange

For two distinct points in three spatial dimensions use their center, positive separation and an unoriented relative direction. The configuration space is $\mathbb R^3\times(0,\infty)\times\mathbb{RP}^2$. The covering $S^2\to\mathbb{RP}^2$ has two sheets and simply connected total space. A swap takes a lifted vector to its antipode. Twice around returns it, so a scalar flat phase for exchanges can be either $+1$ or $-1$. In two spatial dimensions the unoriented angle instead has fundamental group $\mathbb Z$. More phases become possible. The argument assumes separated points, a scalar holonomy and no extra curvature phases.

In the ordinary nonrelativistic construction let $S$ swap the full one-particle factors, each carrying spatial and spin variables. For any spin representation $U$, $S$ commutes with $U\otimes U$. Both $(I+S)/2$ and $(I-S)/2$ define consistent sectors as long as there are at least two one-particle modes. For instance two spin-zero particles can occupy the antisymmetric combination of two distinct orbitals, and two spin-half particles can mathematically occupy the symmetric product of the same spin orbital. Both admit positive norm, bounded-below free nonrelativistic energy and the correct transformation of each spin under rotation. These are countermodels to a deduction from these premises, outside the observed elementary particle assignments. Changing a basis or imposing single-valued sections by itself cannot remove that choice. This is a known limitation of the [transported-basis approaches](spin-protocol.md).

If the antisymmetric sector **is** selected, the projection annihilates $|\phi\rangle\otimes|\phi\rangle$. That is exclusion for a complete one-particle state. Two particles in the same spatial orbital with orthogonal spin states do not violate it. The additional role of locality, spectral positivity and relativity needs a field argument.

## Reproduction and proposed measurement

[Angular-momentum matrices](spin-turns.csv) · [Axis scan](spin-axis.csv) · [Calibration ambiguity](spin-ambiguous.csv) · [Independent channels](spin-random.csv) · [Two-score saturation](spin-floor.csv) · [Drift](spin-drift.csv) · [Shared-coin failure](spin-memory.csv)

The [code](spin.py) exponentiates angular momentum generators independently of the predicted sign. It propagates a purification through the two histories, keeps channel environments and a separate path label, and recombines the paths. Direct Kraus commutators, Pauli overlaps, survival measurements, changed environment bases and extremizers agreed within $8\times10^{-16}$ on 256 random pairs. The 512 shared-drift mixtures obeyed the weaker guarantee. These numerical checks do not prove the channel assumptions. Complete path marking gave $1/2$ and an extra path phase $\pi$ reversed the ideal result.

**Instrument.** Use a calibrated interferometer with two shared rotation devices and an independent two-level reference for the Bell tests. The target entering the order comparison is maximally mixed. Verify orientation, path phase and visibility with bypass, same-axis and marked-path controls. Interleave the two individual Bell calibrations and the difference-port trials randomly. Report every incident trial and record the other port and misses separately. The three primary counts are binary. Bound bias from imperfect state preparation, analyzer, differential loss, path marking, drift and background independently. If loss can act inside the channels in an uncontrolled way, the trace-preserving two-state model is not justified. An ideal switch in a photonic simulator tests an algebraic representation. Real spatial spin calibration is a separate premise.

At 50,000 independent shots per setting with absolute systematic error at most 0.005 on each probability, Hoeffding plus a union bound gives simultaneous 95% half-width $d=\sqrt{\log(120)/(2\cdot50000)}+0.005\le0.01192$. This allows correlations within a trial as above. Correlations between trials need new intervals. Reject the specified model if $\hat p_-+d < H(\max(0,\hat f-d),\max(0,\hat g-d))$. At both measured scores 0.99 the conservative floor is about 0.9142. A measured difference fraction below about 0.9023 would challenge the model. No such data are claimed. A discrepancy would first motivate checking path-specific phases, extra internal states and channel pairing. It would not refute all spinor geometry.

**Assessment.** The conventional calculation uses two $2\times2$ matrices, one relative path phase and one overlap. It is already short. The group argument explains why signs on the individual devices cancel and why the relative sign remains. The calibration result turns two independently measured probabilities into a noise-tolerant prediction for a third. It does not derive which particles carry each representation, the origin of action, or a single irreversible event.
