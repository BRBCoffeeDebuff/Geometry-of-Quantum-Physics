# Ordered short trials on one cyclic subspace

[Reader](steporder.md) · [Checks](steporder-check.md) · [Literature and protocol](steporder-protocol.md)

## Definitions and observable claims

Use the seven-way reference of [55O](smallturns-proof.md) without assuming commutation. The same three repeatable unitaries $V_i$ act on a unit input $\psi$ (purify if necessary). Relative phases of controlled alternatives, the inverse and the input are fixed across trials. Write

$$
F_i=I-V_i,\quad F_i^+=F_i,\quad F_i^-=F_i^\dagger,\quad
C_i=F_i^\dagger F_i=F_i+F_i^\dagger,\quad v_i=C_i\psi.
$$

The selected reference probability is $Z=\|(\psi-\sum_i v_i)/11\|^2$. In a pair trial apply a controlled step or inverse on $i$, then a controlled forward step on $j\ne i$, with separate plus qubits. Projection on minus twice has probability $p_{ij}^\pm=\|F_j F_i^\pm\psi\|^2/16$. Let $M$ be the uniform mean over twelve tests. On fresh trials apply each controlled $V_j^3$ in a fixed order to the common signal, one plus qubit per site. Let $q$ be the chance of other than one minus. For any of the six orders

$$
\sqrt q\le152\sqrt Z+189\sqrt M .
$$

All quantities are dimensionless. The operations are ordered products. No simultaneous interaction Hamiltonian is inferred.

## Exact structure

When $Z=M=0$, $\sum_i v_i=\psi$ and $F_jv_i=0$ for $j\ne i$. Hence $C_i v_i=v_i$. Also $v_i\perp v_j$ by self-adjointness and $C_i v_j=0$. Multiplying by $V_i$ shows $(V_i^2-V_i+I)v_i=0$. Thus $v_i$ splits into at most two components with phases $\exp(\pm i\pi/3)$, and $V_i^3 v_i=-v_i$.

Every other step fixes both components. Indeed $V_i v_i=v_i-F_i\psi$, and $F_j F_i\psi=0$. Together $v_i,V_i v_i$ span the two components when both occur. Different arms are orthogonal since each active eigenphase differs from the idle one. This reducing subspace contains the input and is generated from it, with dimension at most six even with purification. The long probes give one minus with probabilities $\|v_i\|^2$. With the additional perfect nine-pattern reader of [55M](oneorder-proof.md), applied to powers $V_i^{2s_i}$, the offset argument there applies to the two signs and gives its Fourier response on integer repetitions. No inference between step settings follows.

## Stability for the count

Set $z=11\sqrt Z$ and $E_{ji}=\|F_j v_i\|$ for different sites. Then

$$
E_{ji}\le4(\sqrt{p_{ij}^+}+\sqrt{p_{ij}^-}),\quad
\sum_{j\ne i} E_{ji}^2\le384 M,\quad
\eta_i=\|F_i(\psi-v_i)\|\le2z+\sum_{k\ne i}E_{ik},
$$

where the middle sum covers all six ordered pairs. The exact identity

$$
\tfrac12(I-V_i^3)-C_i=(I+V_i/2)F_i(I-C_i)
$$

gives $\|V_i^3\psi-\psi+2v_i\|\le3\eta_i$. Factoring the cube difference gives $\|(V_j^3-I)v_i\|\le3 E_{ji}$.

In computational branch $b$ of the three qubits compare the running signal with $\psi-2\sum_{i\ \mathrm{already\ used}} b_i v_i$. Each actual update is unitary. The additional error at $j$ is bounded by

$$
b_j\left(3\eta_j+6\sum_{i\prec j}b_i E_{ji}\right).
$$

Take the root mean square over uniform bits and use the triangle inequality. The final comparison signal is $\psi-\sum_i v_i+\sum_i(-1)^{b_i}v_i$. The last sum is entirely in the one-minus sector in the Hadamard basis. Projection off that sector is contractive, so

$$
\begin{aligned}
\sqrt q&\le z+\tfrac3{\sqrt2}\sum_j\eta_j+3\sum_{i\prec j}E_{ji}\\
&\le(1+9\sqrt2)z+
\sqrt{3[(3/\sqrt2)^2+(3/\sqrt2+3)^2]}\sqrt{384M}.
\end{aligned}
$$

Rounding both constants up proves the claim. This is a count bound only. The exact subspace conclusion is not a uniform finite-error gate guarantee.

## Two failed simplifications

*Keep only ascending pairs.* Use orthonormal $e_i$, $\psi=(e_1+e_2+e_3)/\sqrt3$. Let $P_2,P_3$ be their respective coordinate projections and $P_1$ project onto $e_1$ and $(e_2-e_3)/\sqrt2$. Set $V_i=I+(e^{i\pi/3}-1)P_i$. Then $C_i=P_i$, $P_i\psi=e_i/\sqrt3$, and all ascending pairs pass either sign. In final order $2,1,3$ the three single-minus probabilities are $1/12,1/3+1/12,1/12$ in order of operation, by successively applying $P_i$ for minus and $I-P_i$ for plus. Their sum is $7/12$. Order $1,2,3$ passes.

*Keep only forward first steps.* Take three orthonormal $e_i$ and three unit $h_i$ orthogonal to the entire first triple with Gram matrix $I+it(T-T^\top)$, $T$ the cyclic permutation. Its eigenvalues are $1,1\pm\sqrt3 t$ and row sums are one. Use $0<t<1/\sqrt3$. Rotate by $\pi/3$ in each complex plane $(e_i,h_i)$, sending $e_i$ toward $h_i$, and act identically outside the plane. Then $C_i$ is the plane projector. Put

$$
\psi=\sum_i (e_i/2+\sqrt3 h_i/2)/\sqrt3 .
$$

The Gram row sums give norm one and $v_i$ equal to summand $i$. Since $F_i\psi=e_i/\sqrt3$, every forward pair passes. But $F_i^\dagger\psi=v_i-e_i/\sqrt3$ gives $p_{ij}^-=t^2/64$. The first two long probes alone give two minuses with probability $\|C_jC_i\psi\|^2=t^2/4>0$. These examples disprove the indicated omissions for this particular test.
