# What a complete optical instrument fixes about a transfer

[Explanation](splitloss.md) · [Literature checkpoint](splitloss-protocol.md) · [Independent checks](splitloss-check.md)

## 1. The retained quantity

Take a finite-dimensional signal with energy operator $H$ before and after the interaction. Allow degeneracies. Subtract ground energies. The apparatus begins in a fixed pure state of energy zero, the sum $H+H_M+H_B$ is conserved during capture, and all interactions vanish at both endpoints. $M$ is a named meter, $B$ contains all other sinks and both are nonnegative. A classical flag $y$ is stored in a degenerate register, or read by a projective test commuting with both final energies. Include every result. Assume the full optical instrument $\Phi_y$ is known, meaning the unnormalized output channel per flag, including its action on coherences. Characterizing just one input is generally weaker.

In an environment energy basis, the optical Kraus operators obey
$$
 H K_{y,e,j}-K_{y,e,j}H=-e K_{y,e,j}.
$$
Here $e\ge0$ is the apparatus gain. An input eigenvector of energy $E$ has optical output only at $E-e$, by the conservation law. With vectorized matrices define $P_e$ as projection onto components with input energy minus output energy equal to $e$. Then the Choi matrix $C_y$ of $\Phi_y$ has
$$
 C_y=\sum_e C_{y,e},\qquad C_{y,e}=P_e C_yP_e=\sum_j |K_{y,e,j}\rangle\!\rangle\langle\!\langle K_{y,e,j}|.
$$
Thus the transfer instrument and hence the joint probabilities of flag, total gain and any further optical readout are fixed. This is the finite shift decomposition of [Janzing](splitloss-protocol.md), expressed with the sign of the **gain**. The same reasoning works for different input and output Hamiltonians. Coherences within each shift block are retained. There is no preliminary destructive measurement of the incident energy. This is an ensemble prediction. For a known sharp input and a measured sharp output it reduces to subtraction on that launch.

## 2. Exact freedom inside a block

Within each nonzero block and each flag choose any finite list of proposed gains $x$ in the named meter such that it has a level $x$ and the other body has a level $e-x$. Thus $0\le x\le e$. With enough degeneracy in the unobserved apparatus, the possible local refinements are **exactly**
$$
 C_{y,e,x}\succeq0,\qquad \sum_x C_{y,e,x}=C_{y,e}.
$$
Necessity follows by resolving the two final energies. For sufficiency take a positive factorization of every matrix in the sum. Each factor vector is supported on $P_e$, since each summand is bounded above by the block. Reshape the factors as Kraus operators $L_{y,e,x,j}$. Use their labels as orthogonal ancillary states with local energies $(x,e-x)$ and degenerate flag and multiplicity registers. The map
$$
 |\psi\rangle\longmapsto \sum_{y,e,x,j} L_{y,e,x,j}|\psi\rangle\,|x\rangle_M|e-x\rangle_B|y,e,x,j\rangle
$$
is an isometry because summing over everything reproduces the original trace-preserving channel. It preserves total energy on every energy eigenspace. Complete orthonormal bases separately at each total energy to obtain a conserving unitary on the common signal and apparatus space with the given ready state. This uses arbitrary allowed couplings and sufficient blank memory. It is the [standard freedom of completely positive refinements](splitloss-protocol.md) with explicit energy labels.

In particular one can choose $C_{y,e,x}=p(x\mid y,e) C_{y,e}$ for **any** distribution on the permitted finite set. This choice works at once for every input and any retained reference. For one-dimensional blocks these scalar refinements exhaust the freedom. Whenever both endpoints are permitted, the sharp bounds on the mean local gain are zero and the mean total gain. For an arbitrary finite spectrum the sharp bounds are obtained by taking the least or greatest allowed $x$ in each block. Fixed finite degeneracies, selection rules, locality and time constraints can obstruct these constructions. If a block has no allowed pair of levels, such a device cannot implement it.

## 3. A passive example requiring no custom spectrum

Use three resonant oscillators with excitation energy $\varepsilon=b\omega$ where $b$ is a supplied action unit in joule seconds. Two auxiliary modes start empty. A rotation diverts a fraction $1-\tau$ of input power from the visible path. A second rotation sends fraction $s$ of the diverted part to the meter. In the creation-operator description the occupied input becomes
$$
 a^\dagger \longmapsto \sqrt\tau\,o^\dagger+
 \sqrt{(1-\tau)s}\,m^\dagger+\sqrt{(1-\tau)(1-s)}\,b_{\rm aux}^\dagger .
$$
The remaining columns complete the unitary. The rotations conserve total excitation and energy. The bit says whether the total diverted number is nonzero. It can be copied to a zero-energy flag by a controlled flip commuting with both energies. Nothing here supplies persistent memory, a costless reset or macroscopic amplification.

For $n$ incident excitations the multinomial expansion gives a meter number distributed as $\mathrm{Binomial}(n,(1-\tau)s)$. Given total loss $k$, the local outcome is $\mathrm{Binomial}(k,s)$. The optical operator for losing $k$ has
$$
 K_k|n\rangle=\sqrt{{n\choose k}(1-\tau)^k\tau^{n-k}}\,|n-k\rangle,\quad n\ge k
$$
and vanishes below $k$. The joint optical channel and bit are $\Phi_0(\rho)=K_0\rho K_0^\dagger$ and $\Phi_1(\rho)=\sum_{k\ge1}K_k\rho K_k^\dagger$, independent of $s$. Equivalently the second rotation is entirely inside the discarded space and commutes with its total count. This proves indistinguishability for arbitrary input superpositions and reference entanglement, also for repeated uses with fresh auxiliaries. Any later coherent access to those auxiliaries changes the experiment.

## 4. Removing premises

* If $\tau=1$ the hidden gain vanishes. With a single energetic sink, a closed account and no work, its gain is exactly $e$. With two identical ladders and one incident excitation the options at total loss $\varepsilon$ are zero or $\varepsilon$. The local quantum here is already built into those spectra. A different apparatus with levels $\lambda\varepsilon$ and $(1-\lambda)\varepsilon$ can divide **one** loss in a fixed fraction by the construction above. This requires a different material spectrum and coupling.
* If controls supply work $W$ then $x+B_{\rm gain}=E_{\rm in}-E_{\rm out}+W$ in a sharp energy account with interactions off at the ends. An independently driven heater attached to the meter changes its gain without changing the light. The passive bound need not apply. A hot support may give up energy. A flag that fails to commute with the final energies requires its own measurement protocol.
* For a coherent superposition of two frequencies, even perfect absorption of one excitation gives different possible energies $b\omega_1,b\omega_2$. Dividing every reading by one carrier frequency does not give exact action. If frequencies lie in $[\omega_0-\delta,\omega_0+\delta]$, the relative error of that conversion is at most $\delta/\omega_0$ for single-frequency energy outcomes of the assumed one-excitation model. If internal conversion changes frequencies, energy conservation alone does not conserve the sum of energies divided by their individual frequencies.
* The interval concerns energy at a specified endpoint. Subsequent phonon escape or heating of the support is a new evolution. Using final stored energy as evidence about the first microscopic recipient requires a separate retention model.

No new rule for outcome selection or quantization follows. A system channel, even augmented by a total-loss flag, supplies less information than a closed account for each body.
