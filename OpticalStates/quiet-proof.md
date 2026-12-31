# 40Z · Minimum energy, equality and stability

[Reader](quiet.md) · [Screen](quiet-protocol.md) · [Numerical and experimental checks](quiet-check.md)

## 1. What is held fixed?

Adopt the half-step chiral ladders of [40Y](chargecost-proof.md), now with any finite $m\ge2$ and a smooth multiplication loop $U:S^1\to SU(m)$. Apply its number-conserving free-fermion implementer to the filled reference $F$ to obtain the pure Slater state $\Psi$. This is a state in the total relative charge zero sector. The trace current commutes with the traceless current generators. Let
$$
 p=1-|\langle F|\Psi\rangle|^2,\qquad
 E=\langle\Psi|H|\Psi\rangle=\frac1{4\pi}\int_0^{2\pi}\|U'(\theta)\|_F^2 d\theta .
$$
Energy is in units $\hbar\Omega$. The clock period is fixed. With equal priors and unrestricted discrimination, [Helstrom's formula](quiet-protocol.md) gives error $(1-\sqrt p)/2$. Thus $p=1$ is a perfectly distinct signal. A direct reference projection instead misses the signal with probability $1-p$. We impose neither a mean charge nor a preferred port.

**Result.** The minimum cost is $p$. For $p>0$ every pure output reaching it has the form, up to a global phase,
$$
 \sqrt{1-p}\,|F\rangle+e^{i\gamma}\sqrt{p}\ c^\dagger_{u,0}c_{v,-1}|F\rangle ,
 \qquad \|u\|=\|v\|=1,\qquad v^\dagger u=0 .
$$
The phase is redundant at $p=1$. The channel directions can be found by a calibration on independent copies before analyzing later trials. No optimization over the measured port after a trial is allowed.

## 2. Proof and near-minimal states

Let $A_{ij}$ be the amplitude of $c^\dagger_{i,0}c_{j,-1}F$, and write $g=\|A\|_F^2$. These $m^2$ orthonormal states span energy one in the total-zero sector. All other nonvacuum states have energies at least two. Constant energy offset and signs of the filled reference are as in 40Y. Therefore
$$
 E\ge p,\qquad g\ge p-\varepsilon,\qquad
 \varepsilon=E-p\ge0 .
$$
These elementary estimates hold even for non-Slater states. Two further constraints use the apparatus.

1. **Trace.** The state with matrix proportional to the identity is the first excitation of the total density. Its amplitude vanishes. Indeed the positive lowering mode of the density annihilates $F$ and commutes with every loop generator of traceless matrix type. The one-body commutator is zero and the possible central term is proportional to the matrix trace. The smooth $SU(m)$ loop group is connected by simple connectedness of $SU(m)$. Following a smooth contraction integrates the commutation statement, with any implementer phase immaterial. Thus $\operatorname{Tr} A=0$.
2. **Minors.** For two distinct particle indices $i,k$ and two distinct hole indices $j,l$, the determinant of the corresponding two-by-two submatrix of $A$ equals, up to sign, the vacuum amplitude times the amplitude of the two replacements. This is the Plücker identity. For finitely many orbitals take a matrix of occupied columns. The unchanged filled rows give a square block. Replacing a row once gives each single amplitude. If that block is invertible, divide columns on the right by it and expand the new minors about the identity. Multiplying back gives the formula, and polynomial continuity covers the singular case. For the infinite sea the same identity holds by norm approximation with finite Slater vectors. To see this, the off-diagonal crossing blocks are Hilbert–Schmidt by the Fourier sums in 40Y. The occupied subspace decomposes relative to the filled subspace into common directions, finitely many complete swaps and paired rotations with square-summable sines. This follows by diagonalizing the compact positive crossing product and projecting each occupied eigenvector onto the two sides to get orthogonal partners. The zero index pairs the complete swaps. Truncating the rotations converges in Fock norm after aligning phases, since the omitted product of cosines tends to one. Each finite family of partners can itself be approximated in the separate orbital bases and orthonormalized there. Every fixed occupation amplitude then converges.

Let $s_j$ be the descending singular values of $A$. Summing squared two-row minors, or using the second exterior power of the singular value decomposition, yields
$$
 \sum_{i<j}s_i^2s_j^2\le(1-p)\varepsilon .
$$
Indeed the distinct double replacements lie outside the vacuum and energy-one subspace. For $\varepsilon=0$ and $p>0$ this forces rank one. The trace then makes the two singular directions perpendicular. Conversely $V_1(z,p)$ from [40Y](chargecost-proof.md) acting in the span of $u,v$ affects precisely one occupied-empty pair, the rest completely filled or empty, up to constant frames. A fixed relative phase in its off-diagonal entry provides $\gamma$. It realizes the claimed superposition at cost $p$. At $p=0$ minimum cost is zero and the loop is constant.

**Stability.** For $a=p-\varepsilon>0$, a single normalized orthogonal transfer state has squared overlap with $\Psi$ at least
$$
 \max\left(0,\ a-\frac{2m(1-p)\varepsilon}{a}\right).
$$
To prove this, $g(g-s_1^2)\le g^2-\sum s_j^4\le2(1-p)\varepsilon$. Write $A=s_1uv^\dagger+B$ with $u^\dagger B=0$ and $Bv=0$. Then $s_1|v^\dagger u|=|\operatorname{Tr} B|\le\sqrt{m-1}\|B\|_F$ by the singular value bound on trace. Keep $u$ and project $v$ perpendicular to it, normalizing the result. With that hole direction the overlap squared is $s_1^2(1-|v^\dagger u|^2)\ge g-m(g-s_1^2)$. If the projection vanishes this gives only a trivial lower bound. Substitute $g\ge a$ to conclude.

For $m=3$, $p\ge.99$, $E\le1.02$, use $\varepsilon\le.03$, $a\ge.96$, giving $.958125$. This is an existence and calibration result. It does not promise that the selected direction is a particular wire. At $p=1$ the first excited component has rank at most one even when the cost is larger. It may be zero.

## 3. What a local observer can see

For the optimal $p=1$ state, set $a_R=\|P_R u\|^2$, $b_R=\|P_R v\|^2$ in the predetermined receiver space $R$. The particle and the vacancy occupy different energy levels. The indicators for observing each in $R$ are independent Bernoulli variables in this state. This follows by resolving the product amplitude $u_i\bar v_j$ in a basis adapted to $R$. In particular
$$
 P_{\rm blank}=(1-a_R)(1-b_R),\quad P_{+}=a_R(1-b_R),\quad
 P_{-}=b_R(1-a_R),\quad P_{\rm zero}=P_{\rm blank}+a_Rb_R .
$$
The receiver reference vector is an eigenvector of the reduced density matrix with eigenvalue $P_{\rm blank}$. The external occupation pattern in the blank branch is orthogonal to those of every other branch. Hence the optimal equal-prior local error is $P_{\rm blank}/2$, achievable just by checking for any receiver change.

For a one-dimensional complement to the receivers, Bessel's inequality gives $(1-a_R)+(1-b_R)\le1$, so $P_{\rm blank}\le1/4$. The tilted example in the [test](quiet-check.md) attains this. Two unobserved directions can hide the entire transfer. With one unobserved direction and **independently guaranteed absence of receiver holes**, $b_R=0$ implies $a_R=1$. Only this last condition fixes the sign and location. It can be checked by measuring negative levels, even if no incident source label was supplied to the minimization.

## 4. Limits

* With four directions, the equal superposition of $1\leftarrow3$ and $2\leftarrow4$ at the two edge levels has $E=p=1$ and traceless amplitude of rank two. Its best overlap squared with a transfer is $1/2$ by its largest singular value. A classical mixture of those two transfers gives the same obstruction to a unique direction. Both violate the pure Slater premise.
* A free boson mode with gap one has the same energy bound and the vacuum plus one-particle superposition attains it. There is no forced vacancy. A coherent bosonic displacement instead gives $p=1-e^{-E}$ and never reaches $p=1$ at finite amplitude. In classical field theory with arbitrarily precise noiseless readout even a nonzero infinitesimal change is distinguishable. A noise model is essential.
* No fixed dimensional energy minimum survives arbitrary rescaling of the clock. Sending $\Omega$ toward zero removes the energy gap in laboratory units. A current algebra and an ideal projection have been assumed, and there is no derivation of an irreversible event, the action conversion or the Born rule.
