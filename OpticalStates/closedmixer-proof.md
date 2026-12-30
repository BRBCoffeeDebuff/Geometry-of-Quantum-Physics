# Three meanings of a return

[Reader](closedmixer.md) · [Checks](closedmixer-check.md) · [Literature and protocol](closedmixer-protocol.md)

### The same settings at the endpoints

Use a dimensionless time $s\in[0,1]$ during a common physical duration $\tau$. Changes of carrier phase are referenced to the idle experiment. Let $R(a)$ be the real two-path rotation with first column $(\cos a,\sin a)$ and determinant one. Set $g(s)=R(2\pi s)$ or its inverse. A stored isolated state with propagator $g(s)$ evolves with angular-frequency generator $i g'(s)g(s)^\dagger/\tau$. Both controls and waiting have terminal propagator $I$. Every fixed subsequent measurement agrees. Merely returning a Hamiltonian knob to its initial value would not imply this equality of propagators.

For a passing pulse the operator is instead $f(s)\mapsto g(s)f(s)$ in an ideal instantaneous, narrowband envelope description. Use a normalized incoming scalar mode $u$ in path one, $w=|u|^2$ and $\int w\,ds=1$. The physical flux amplitude carries an extra $\tau^{-1/2}$. Assume no dispersion or loss and sufficient bandwidth for the modulation. The real field can be described by two quadratures about a high carrier. Modulation can exchange energy with a drive. Normalization here is by mode norm, not conservation of all laboratory energy.

Put $x(s)=g(s)e_1$. For time-blind path measurements after arbitrary static mixers the entire prediction is the matrix
$$\rho=\int w(s)x(s)x(s)^*\,ds.$$
This is the usual temporal partial trace for one excitation, or normalized first-order coherency for a classical field. The idle answers for all mixers are recovered exactly when $x(s)$ is parallel to $e_1$ for $w\,ds$ almost every $s$, since leakage $L=\int w(1-|x_1|^2)$ is nonnegative. In contrast matching the **full pulse ray** requires $x(s)$ to equal $e_1$ up to a single constant phase. Indeed $b=\int wx_1$ is the complete overlap and equality in $|b|\le1$ requires this condition. With a calibrated reference the dark fraction is $D=(1-\Re b)/2$. Thus
$$L\le1-|b|^2\le4D(1-D).$$
These formulas refer to interference of the pure propagated pulses under a fixed relative phase convention.

For the flat pulse $w=1$ a full real rotation gives $\rho=I/2$ and $b=0$. Its inverse gives the same matrix. In the plus analyzer $(1,1)/\sqrt2$ the instantaneous fractions are $(1\pm\sin(4\pi s))/2$. The joint probability of that port **and** the first quarter of the duration is $1/8\pm1/(4\pi)$. A phase ramp $\mathrm{diag}(e^{2\pi is},e^{-2\pi is})$ has $L=0,b=0$. It shifts the temporal frequency by one cycle over the gate. Each example ends with $g(1)=I$.

### An entire optical channel can return unchanged

Use two slots of equal total duration in a stored system and one initially blank auxiliary bit. In the path basis let $C=\mathrm{diag}(I,X)$ flip the bit in the second path. Apply, in chronological order, $C,R(a),C,R(-a)$ with rotations on the light only. In the idle control take $a=0$ with the same two interactions. At $a=\pi/2$, conjugating $C$ by the path rotation interchanges its two diagonal blocks. Thus
$$V_0=I,\qquad V_{\pi/2}=\mathrm{diag}(X,I)\mathrm{diag}(I,X)=I\otimes X.$$
The optical map is identity on **every input**, even with a reference. The total operation differs on the memory. This is a specialization of the [established temporal parity circuit](closedmixer-protocol.md). It requires neither a collapse partway through nor a particular underlying route. A classical reversible path bit and latch already suffice on basis inputs.

A device receiving only the reduced light state has identical outcome laws. A separate terminal measurement of the auxiliary bit distinguishes perfectly. Interfering coherently controlled implementations including their memories would probe the whole joint states. Orthogonal memory states erase that fringe even though separate optical mode tests pass with certainty. A fringe in the enlarged apparatus and an optical state match are different conditions.

### A quantitative failure criterion

Suppose the two optical states independently have overlap probability at least $1-\epsilon$ with the same pure target including time, path and all available optical degrees of freedom. The trace distance to the target is at most $\sqrt{\epsilon}$ by the [pure-state estimate](isolatedport-proof.md), so every fixed reader acting on the optical system alone has record distance at most $2\sqrt\epsilon$ by the triangle inequality. Include vacuum and any other detectable sector before taking this overlap. The result requires a calibrated target measurement or an independent bound. Knowing a single path count or the final knob setting does not suffice.
