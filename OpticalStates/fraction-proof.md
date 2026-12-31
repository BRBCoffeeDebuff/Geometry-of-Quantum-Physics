# 40O · Exact fractions and separate energy spaces

[Reader](fraction.md) · [Precedents](fraction-protocol.md) · [Measurement](fraction-check.md)

## 1. A support theorem, independent of dilation

Use nonnegative self-adjoint energies $X$ on light and $Y$ on a receiver, acting on separate factors of a separable tensor product. Include degeneracies and allow any joint density operator. Let $E=X+Y$ and, on $E>0$, let $R=Y/E$ by joint functional calculus. In this note $R$ denotes an energy fraction, unrelated to the original adjustment race. Assume the total spectral probability on $(0,\infty)$ has **no atoms**. One way to ensure this is exact total energy conservation with the receiver initially at zero and an incident packet with no energy atoms.

**Claim.** For every fixed $0<r<1$ the probability of $E>0,R=r$ vanishes. This also excludes countably many prescribed interior values. It does not exclude a partial transfer with a continuous distribution.

Choose finite scalar control measures for each spectral resolution, for instance by summing the probabilities of an orthonormal basis with positive summable weights. The joint spectral resolution on the tensor product is dominated by their product. Indeed all basis product vectors have this property and a projection that kills all of them vanishes. This applies also to entangled states. On the graph $y=rx/(1-r)$, the product measure is carried entirely by pairs of point atoms. Integrate first in $y$ and only its countably many atoms can contribute. Each then fixes just one $x$. Each atom pair implies a single total energy. The assumed total law gives zero probability to the resulting countable set. This also handles singular continuous individual spectra. At $r=0$ or $1$ a single zero eigenvalue can coexist with an entire continuum in the other factor. Without that zero eigenvalue the corresponding endpoint is impossible too. Account for joint vacuum $E=0$ separately.

The same conclusion holds on a subsystem if its reduced state is normal and the *observed pair's* total law is atomless. A hidden reservoir need not preserve that latter premise. Equality of means is insufficient.

## 2. Which laws survive dilation and conservation?

For an explicit single-mode realization take each factor to be the direct sum of a zero state and $L^2(\mathbb R_+,dx)$ with energy multiplication. The positive total space is
$$
L^2(\mathbb R_+,dE;\mathcal M),\qquad
\mathcal M=\mathbb C_{\rm escape}\oplus\mathbb C_{\rm store}\oplus L^2((0,1),dr).
$$
In the last summand change variables $x=(1-r)E$, $y=rE$. The Jacobian is $E$, so the unitary transformation of a joint amplitude is $\sqrt E\,\psi((1-r)E,rE)$. The first two summands come from the axes with one factor in its zero state. This is the positive sector of the affine decomposition in the screen.

The dilation $D_a f(x)=a^{-1/2}f(x/a)$ fixes the zero state and is applied to both factors. In the new coordinates it acts just on $E$ by the same formula. A unitary receiver conserving the entire $E$ spectral measure acts fiberwise by a measurable family $U(E)$ on $\mathcal M$. This standard direct-integral result also follows by commuting with every interval indicator, first on simple functions in a countable basis. If it commutes with every joint dilation then $U(E)=U(E/a)$ almost everywhere for each $a$. Each bounded matrix entry in $\log E$ is translation invariant. Convolution with a smooth approximate identity gives constants, so the entry is constant almost everywhere. One nontrivial scale alone permits periodic entries in $\log E$.

Consequently a packet incident on the first axis with amplitude $f$ has output
$$
f(E)(b_0,b_1,g(r)),\qquad
|b_0|^2+|b_1|^2+\int_0^1 |g(r)|^2dr=1.
$$
Conversely any such unit vector can be the first column of a fixed unitary on $\mathcal M$ by completing orthonormal bases. Leave joint vacuum alone. This is a reversible kinematic construction, without a claim of local realizability. Even real, symmetric involutions suffice for real first columns by reflection about their difference from the initial column.

The ratio law is independent of the incident packet and equals
$$
|b_0|^2\delta_0+|b_1|^2\delta_1+|g(r)|^2dr .
$$
Any pair of endpoint masses with any remaining integrable probability density is allowed. Even exchange symmetry of the final probabilities merely equates the masses and reflects the density about one half. Setting $g=0$ must be justified independently. Under the extra requirement that fractions lie in a countable set almost surely the law reduces to the endpoints, and a separately specified mean then fixes the storage probability. Nothing fixes that mean here.

Full storage sends $f(E)$ to the same amplitude in the other factor up to a constant phase. Two orthogonal incident packets remain orthogonal. Calling the whole receiver state a single fixed final vector would erase information that unitarity must preserve somewhere. A coarse flag can still be identical for every packet.

## 3. What had to be assumed?

* **Separate spectra.** On just one $L^2(dE)$ define $X=(1-r_*)E$ and $Y=r_* E$. These commute and scale correctly. Every launch has exactly the desired fraction. This is one shared continuous variable with two readouts. A direct integral of composite sectors with the shared variable in the center also evades the tensor-product premise. The distinction is physical access to independent output systems, not the number of columns printed on a screen.
* **Continuous input.** With input values $5k$ one can encode $|5k,0\rangle$ as $|3k,2k\rangle$ by swaps within each total, for $k\ge1$. This conserves the total but changes the spectral hypothesis. All positive dilations are incompatible with such nonzero point levels in a separable space.
* **Normal states and resolution.** An amplitude proportional to $\delta(y-2x/3)$ is not square integrable. Narrow normalized approximants converge in their measured probability laws to an ideal classical graph without providing an ordinary limiting vector on that graph. Any one positive tolerance can be passed with probability one by taking $g$ supported inside it. Classical stochastic energy bookkeeping admits singular joint laws directly.
* **Relation to action.** To infer $R=I_*/I_{\rm in}$ requires an operational family with $E=I_{\rm in}\omega$, constant $I_{\rm in}>0$ across the family, and the definition $I_* =Y/\omega$ using the same input frequency. If $I_{\rm in}$ varies continuously at fixed frequency, a fixed debit can instead be a constant $Y$, and §1 does not forbid a receiver eigenvalue. For two different outgoing frequencies one must specify which clock defines each action. In particular a different energy fraction in a frequency converter does not automatically imply fractional photon number. Conventional quantum optics supplies its own action scale from the start.

The support theorem uses ordinary joint spectral probabilities. It places a restriction on a proposed geometric account built with those premises. It is not a derivation of those probabilities.
