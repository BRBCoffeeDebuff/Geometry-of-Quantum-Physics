# 26A · What two separated regions reveal about spin and exchange

[Plan](../RESEARCH_PLAN.md) · [Prior results and frozen tests](sign-protocol.md) · [Reproduction](README.md)

## The physical idea

Suppose two laboratories act at the same time, far enough apart that a light signal from either could not yet reach the other. Two observers moving relative to each other can disagree about which operation came first. The predictions for independent local operations should be compatible with either order.

A [half-turn comparison](../Matter/spin.md) can reveal a sign under rotation. It left open what happens when two identical particles trade places. Here the relativistic field brings in another restriction. Each local field contains both a way to remove a particle and a way to create an antiparticle. At separated points their contributions must fit together so that the order of local observations makes no difference. For the two free fields below, a scalar needs Bose exchange and a spinor needs Fermi exchange for that cancellation.

**This is established physics.** [Greenberg, Eqs. 5–8](https://arxiv.org/pdf/hep-th/9707220) describes the failure for both currents. We work out a quantitative example for two finite regions. The new question in the [protocol](sign-protocol.md) concerns a compact way to compare both failures.

![Two disjoint balls, two commutator norms under reversed exchange, and a cutoff that produces a spurious effect](sign.png)

**An instructive failure.** Start in empty space and average the difference of the two orders. The average vanishes even for the wrong exchange rules. The difference can still create a particle and its antiparticle together. That state has zero overlap with empty space. Measuring only the average in the vacuum misses the whole effect.

**A worked example.** Give each ball a radius of one reduced Compton wavelength $\hbar/(mc)$ and separate their centers by 2.25 radii. For both accepted rules the order difference acting on empty space is zero. With the reversed rules the lengths of the difference vectors are 0.001382 for the scalar and 0.003661 for the spinor in the normalization below. A crude numerical cutoff produced 0.006158 even for a conventional spinor. Increasing the range of wave numbers brought this artifact below $2\times10^{-16}$. None of these lengths is a probability of sending a signal.

## What the argument assumes

Use flat spacetime in three spatial dimensions and $\hbar=c=1$. Take the conventional free complex Klein–Gordon and Dirac fields at mass $m>0$, a positive inner product, vacuum and separate particle and antiparticle modes with positive excitation energies. Compare ordinary bosonic and fermionic Fock rules for each. We require charge-neutral products of fields smeared within each region to belong to that region's observable algebra. Effects in spacelike separated regions must commute. This last condition is a physical locality premise.

Write $E(p)=\sqrt{m^2+|p|^2}$ and $M=m/\sqrt{m^2-\nabla^2}$. Use two real, nonnegative, normalized $L^2$ translates $f,g$ with compact disjoint supports at equal time. Take smooth profiles or the finite-energy profiles below obtained by approximation. Set

$$
s=\langle f,Mf\rangle=\langle g,Mg\rangle,\qquad
r=\langle f,Mg\rangle .
$$

Both are dimensionless. One has $0<r<s<1$. The multiplier is strictly positive and strictly below one except at zero momentum, and the two translates are linearly independent. Strict positivity of the cross term follows from the positive heat kernel in

$$
M=\frac{m}{\sqrt\pi}\int_0^\infty t^{-1/2}e^{-m^2t}e^{t\nabla^2}\,dt .
$$

The resulting spatial kernel at distance $\ell>0$ is $m^2 K_1(m\ell)/(2\pi^2\ell)$, where $K_1$ is the modified Bessel function. This follows by inserting the three-dimensional Gaussian heat kernel. Thus two nonoverlapping regions can have nonzero vacuum correlations.

### One common calculation

Let $F_i=a_i+b_i^\dagger$ for $i=f,g$, where $a$ and $b$ annihilate particle and antiparticle wave packets. Define their one-particle Gram matrices by $U_{ij}=\langle0|a_i a_j^\dagger|0\rangle$ and $V_{ij}=\langle0|b_i b_j^\dagger|0\rangle$. Here both are real symmetric. Write $I$ for the two-profile identity and $H$ for the matrix with diagonal $s$ and off-diagonal $r$.

| Smeared field | $U$ | $V$ | Reason |
|---|---|---|---|
| Complex scalar multiplied by $\sqrt m$ | $H/2$ | $H/2$ | Both frequency signs have squared coefficient $m/(2E)$ |
| Upper Dirac component | $(I+H)/2$ | $(I-H)/2$ | Upper diagonal entries of the energy projectors |

For the spinor the projectors are $(1\pm(\boldsymbol\alpha\cdot p+\beta m)/E)/2$. An upper basis vector is a $+1$ eigenvector of $\beta$ with zero expectation of each $\alpha_j$. The momentum reversal on the antiparticle term leaves the diagonal multiplier unchanged. The scalar's extra factor makes both smeared fields dimensionless and sets a **relative normalization by choice**.

Let $[X,Y]_\epsilon=XY-\epsilon YX$, with $\epsilon=1$ for Bose rules and $-1$ for Fermi rules. Then $[F_f,F_g]_\epsilon=0$ and the bracket with the adjoint is the number

$$
k=[F_f,F_g^\dagger]_\epsilon=U_{fg}-\epsilon V_{fg}.
$$

The scalar gives zero for Bose rules and $r$ for Fermi rules. The spinor gives zero for Fermi rules and $r$ for Bose rules. The opposite signs of the spinor projector contributions are what change the required exchange sign. In the usual fields the full spacelike cancellation also follows from the causal Klein–Gordon difference of positive and negative frequencies. It vanishes at equal time away from coincidence, hence on the open spacelike region by Lorentz invariance. The Dirac anticommutator is a first-order Dirac differential operator applied to the same distribution, with a constant matrix for the adjoint convention. Differentiation preserves the zero there.

### A test on neutral observables

Take $A=F_f^\dagger F_f$ and $B=F_g^\dagger F_g$. These preserve charge. Subtracting the vacuum constants would make no difference. Even in the fermionic case locality requires their **ordinary** commutator to vanish. On finite-particle vectors the quartic terms cancel, giving

$$
C=[A,B]=k(F_f^\dagger F_g-F_g^\dagger F_f),\qquad
C|0\rangle=k(a_f^\dagger b_g^\dagger-a_g^\dagger b_f^\dagger)|0\rangle .
$$

The two vacuum contractions cancel by symmetry. The pair terms are ordered with the particle first for both signs. Taking the squared norm gives

$$
L^2=\|C|0\rangle\|^2=2k^2(U_{ff}V_{ff}-U_{fg}V_{fg}).
$$

This is a witness on a common domain. Commuting spectral measures of the two intensities would force equality of both products there. For the incorrect associations,

$$
 L_{\rm scalar}^2=\tfrac12 r^2(s^2-r^2),\qquad
 L_{\rm spinor}^2=\tfrac12 r^2(1-s^2+r^2).
$$

Both are strictly positive. **Their sum is $r^2/2$.** This compresses two calculations to one common kernel. It compares different hypothetical fields in fixed units. There is no conservation law transferring a defect from one field to the other.

## What fails when assumptions change?

* **Change the spin component.** For the unit spinor $(1,0,i,0)/\sqrt2$ in the Dirac basis the expectations of $\beta$ and all three $\alpha_j$ vanish. Both Gram matrices reduce to $I/2$. This one readout misses the wrong spinor sign entirely. A passive basis change of both field and probe leaves all results unchanged.
* **Change mass or normalization.** At the example spacing, using $mR=4$ for the spinor and $mR=1$ for the scalar changes the sum from $1.532\times10^{-5}$ to $1.923\times10^{-6}$. Changing the scalar amplitude by a factor $\lambda$ changes its squared commutator norm by $|\lambda|^8$. The sum is specific to the agreed convention. The massless limit of this test loses sensitivity as $M$ tends strongly to zero.
* **Overlap.** A profile overlap $h$ changes the spinor identity matrix to the Gram matrix with off-diagonal $h$. The correct spinor bracket becomes $h$, and the wrong-sign sum becomes $r^2(1-h^2)/2$. At $D/R=1.5$ the correct spinor gives $L=0.003236$. These observables no longer have disjoint supports.
* **Drop stability or a positive norm.** Treating both energy signs as annihilation modes for a bosonic Dirac field restores a local equal-time bracket but permits unlimited occupation of a negative-energy mode. An indefinite metric can supply cancellation signs at the cost of the ordinary probability interpretation. Ghost fields in gauge calculations do not furnish physical particle counterexamples.
* **Restrict the accessible algebra.** The witness requires the proposed neutral products. Assigning a smaller set of observables is a new physical choice. A bilinear spread over a ball need not be an instantaneously implementable detector operation. See [Buchholz–Summers and Simmons et al.](sign-protocol.md#priority-screen). Neither a spacelike vacuum correlation nor a nonzero formal commutator by itself specifies a laboratory signal.

## Can a meter see a difference in a simulator?

Take the scalar with Fermi rules in a four-mode emulator. Set $P=A/s$, $Q=B/s$. Since $\{F_f,F_f^\dagger\}=s$ and $F_f^2=0$, $P$ is a projection, as is $Q$. Prepare the neutral state

$$
|v\rangle=\frac{|0\rangle+i|p\rangle}{\sqrt2},\qquad
|p\rangle=\frac{C|0\rangle}{L}.
$$

This preparation uses the specified pair of wave packets with opposite order and relative minus sign. On the two-dimensional particle and antiparticle mode spans the pair is the normalized antisymmetric combination of one particle mode and the other antiparticle mode. This follows by subtracting the two products after Gram–Schmidt. The normalization can thus be implemented without measuring the proposed response first.

Apply $e^{-i\theta P}$ and measure the binary output $Q$. Use both signs of $\theta=\pi/2$ and retain every trial. Since $e^{-i\theta P}=1+(e^{-i\theta}-1)P$, the signed change is

$$
\langle Q\rangle_{+\theta}-\langle Q\rangle_{-\theta}
=2i\sin\theta\langle v|[P,Q]|v\rangle=2L\sin\theta/s^2 .
$$

The last step uses the real mode basis, in which $C$ is real antisymmetric and $|p\rangle$ is real. Thus both diagonal matrix elements of $C$ vanish and $\langle v|C|v\rangle=-iL$. The vacuum-only contrast is zero. In particular a nonzero response exists for these bounded observables in the wrong scalar model. This is an unconditioned change in the second meter. It does not require sorting by a remote outcome.

For the primary profiles, the [computed probabilities](pulses.csv) are 0.5110784 and 0.4889216. The vacuum control gives 0.5 twice. Four simultaneous 95% Hoeffding intervals at $n$ independent launches per setting and verified absolute bias 0.002 per mean give contrast half-width

$$
 w=2\sqrt{\log(160)/(2n)}+0.004 .
$$

The predeclared half-effect target needs **202,587 launches per setting**. Reject the emulator prediction if either contrast deviates by more than $w$, about 0.01108 at that size. Independently characterize the two mode transformations, pair phase, relative pulse angles, leakage and binary readout, including any missed records in the bias budget. If calibration or independence fails, this coverage does not apply. One should use all errors, including common coherent errors, when bounding the accumulated bias. Empty sample-size entries in the table mean the stipulated bias alone prevents the target precision. Only the primary case and its vacuum control enter the test family.

The emulator implements nonorthogonal field combinations on shared modes. The controls physically have access to common degrees of freedom. An optical or circuit implementation cannot use this construction to communicate faster than light. A classical random field with pointwise commuting readouts has zero algebraic order difference. Its response to a pulse depends on a separate equation of motion. The numerical experiment implements the stated quantum operator model only.

## Numerical audit

In radius units let $\mu=mR$, $d=D/R$ and $f(x)=a(1-|x|^2)_+^2$ with $a^{-2}=2\pi\,\mathrm{B}(3/2,5)$. This profile and its first derivative are continuous, and compact smooth approximations converge in the energy norm. [The first script](regions.py) uses two calculations.

1. Compute the autocorrelation $H(z)$ of the radial profile by polynomial integration across the lens where two unit balls intersect. The angular integral of the Bessel kernel then gives
$$
 s=\frac{2\mu^2}{\pi}\int_0^2 z H(z) K_1(\mu z)\,dz,\qquad
 r=\frac{\mu}{\pi d}\int_0^2 zH(z)[K_0(\mu|d-z|)-K_0(\mu(d+z))]\,dz.
$$
   Split at the integrable logarithmic singularity for overlapping balls.
2. Use the radial transform $\int_0^1 x^2(1-x^2)^2 j_0(qx)\,dx=8j_3(q)/q^3$, by integrating the sine polynomial. The weight is $8a^2 q^2(8j_3(q)/q^3)^2\,dq$. Integrate it against $\mu/\sqrt{\mu^2+q^2}$ with an extra $\sin(qd)/(qd)$ for the separated term. Removing the mass factor checks the norm and spatial overlap independently.

[Refinement](region-checks.csv) varies Gauss order, Fourier cutoff and wave-number quadrature separately. Maximum final disagreement over the dimensionless self, cross, overlap and norm terms was $3.28\times10^{-13}$ or smaller. This is a numerical comparison, not a certified error enclosure. For $mR=4$, $d=5$ the response is only $1.92\times10^{-9}$. Absolute accuracy does not establish useful relative precision on a very small difference.

[The operator check](sign.py) constructs the four independent mode matrices from Cholesky factors of the two Gram matrices. It uses fermionic occupation parity or bosonic square roots and multiplies both neutral products directly, without the commutator identity driving them. Occupations through total number four suffice for two quadratic operations on the vacuum. Exponentiation is used only for the full finite Fermi space. The maximum norm disagreement in [90 cases](brackets.csv) was below $2.8\times10^{-17}$. [Changed premises](variants.csv) and the [false positive from a cutoff](cutoff.csv) are retained. The two checks share the assumed free-field projectors.

## Decision

The geometric picture explains the importance of order independence at spacelike separation. Standard free-field theory already supplies the one-line projector cancellation. This reconstruction still assumes the spacetime causal order, the two field representations, the positive-energy vacuum, the Fock alternatives, the accessible neutral observables and their locality. It adds one common normalization for the squared-norm comparison. No independent law of shortest travel time, action unit or individual outcome has followed. The next test concerns light itself. Which properties of a free electromagnetic field are fixed by causal propagation, and which need a choice of physical state and action scale?
