# A controlled return with a conservative phase-independent upper bound

[Reader](returnarm.md) · [Checks](returnarm-check.md) · [Literature and protocol](returnarm-protocol.md)

Assume the incoming system is supported on the joint two-mode weight $(2,0)$ in a unitary representation as in [52M](singleturn-proof.md). Allow any density matrix $\rho$ on that weight. Prepare the auxiliary control in the equal superposition of zero and one. The unitary is identity on the system in branch zero and $e^{\mathrm{i}\phi}U(g)$ in branch one. Measure the control in the equal-superposition basis, allowing dephasing that multiplies its off-diagonal by a real $v\in[0,1]$.

The [standard mixed-state interference law](returnarm-protocol.md) gives
$$
P_+=\big(1+v\operatorname{Re}(e^{\mathrm{i}\phi}\operatorname{tr}\rho U(g))\big)/2.
$$
Spin sectors do not mix, and compression to the fixed magnetic line in each copy is scalar on its multiplicity space. Consequently, absorbing the known diagonal convention into $\phi$,
$$
\operatorname{tr}\rho U(g)=\sum_{j\ge1}p_{j-1}d_j(t).
$$
Coherences between inequivalent copies make no contribution. The same holds for equal spins after choosing an orthonormal multiplicity basis. Define $\delta=1-p_0$ as before.

At $t=0.75$, $\phi=0$ and $v=1$, the largest competing positive amplitude is $81/256$. Therefore for $\delta\ge0.1$ the sharp ceiling is $(1+0.9(3/4)+0.1(81/256))/2=0.8533203125$. For $0.745\le t\le0.755$ allow any bypass phase and $v\le1$. The absolute bound of [52M](singleturn-proof.md) gives
$$
P_+\le(1+(1-\delta)0.755+\delta\,0.43)/2\le0.86125 .
$$
This conservative comparison even allows independent sector phase errors preserving the stated modulus bound. Perfectly aligned ordinary inputs at nominal transmission give $(1+0.75)/2=0.875$. For lower power estimates require $v\ge0.995$ and $|\phi|\le0.03$ radians. Transmission error, drift and source imperfections require separate accounting.

The unitary was stipulated including its control. An uncontrolled channel cannot distinguish $U$ from $-U$ whereas the controlled circuit can. Control of one known operation requires a physical realization, for example a calibrated conditional two-mode coupling and a degenerate auxiliary degree of freedom. An independently supplied control register is not explained by the optical orbit. If the switch does nothing, both branches carry identity and the bright probability can equal one, irrespective of $p_0$. A degree of freedom encoding the branch into the input, leakage into another system or an uncalibrated measurement can also invalidate the model.
