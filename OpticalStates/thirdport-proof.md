# Rigidity on the one-excitation subspace

[Reader](thirdport.md) · [Checks](thirdport-check.md) · [Literature and protocol](thirdport-protocol.md)

### Channel statement

Let $|i\rangle$ mean one excitation at site $i$, all others empty, and $|\psi\rangle=\sum_{i=1}^m a_i|i\rangle$ with $a_i=\sqrt{p_i}>0$, $\sum_i p_i=1$, $m\ge3$. Local phases are absorbed in the input and output bases. Apply independent local isometries to these modes and an arbitrary common finite pure state independent of the signal. No messages or further interaction between sites. Keep a specified output mode per site and call everything else the environment. Assume the reference output on these modes is the same **pure** $\psi$. Then on the entire one-excitation input subspace, for a single $0\le b\le1$,

$$
\mathcal E(\rho)=(1-b)\rho+b\,|\psi\rangle\langle\psi|\,\mathrm{Tr}\rho .
$$

The identification between input and output uses the same local basis convention that makes the two reference waves positive. The identity holds completely, including external entanglement. No conservation or catalyst assumption is needed for this version. It constrains the channel on this subspace only.

### Local projectors and the triangle

Write $V$ for the isometry on the signal after adjoining the shared state. By purity, $\Phi=V\psi=\chi\otimes\psi$ for a pure final environment $\chi$. Write $Q_i$ for the local output image of the incoming occupation projector at $i$, extended by zero outside the isometry range. Then

$$
Q_i\Phi=a_i V|i\rangle,\qquad \sum_i Q_i\Phi=\Phi,\qquad Q_iQ_j\Phi=0\quad(i\ne j).
$$

Restrict to the product of the supports of the local reduced states of $\Phi$. Each such support is the local environment support times the span of the empty and occupied signal vectors. The restriction is legitimate. In $Q_i\Phi=(I-\sum_{j\ne i}Q_j)\Phi$ the right side acts only at other sites. Thus $Q_i$ preserves the local Schmidt support at $i$ by linear independence of the Schmidt partners. It is self-adjoint, so its restriction is still a projector.

Write $C_i$ for the block of $Q_i$ raising its local signal from zero to one. Project the sum identity onto two occupied sites $i,j$. After stripping off the signal vectors this gives

$$
a_j C_i\chi+a_i C_j\chi=0.
$$

The vectors $C_i\chi/a_i$ are therefore pairwise negatives. Any triangle forces them to vanish. Full local Schmidt support of $\chi$ on the restricted spaces makes each $C_i$ zero there. Its adjoint vanishes too. This step fails for exactly two populated paths.

### Where the one parameter comes from

Write $P_i,R_i$ for the remaining diagonal blocks at local occupation zero and one. They are local projectors. In $Q_iQ_j\Phi=0$ select a third occupied site. It gives $P_iP_j\chi=0$ whenever $i\ne j$. Thus $\chi_i=P_i\chi$ are mutually orthogonal, and $\chi_*=\chi-\sum_i\chi_i$ is orthogonal to all of them. Selecting signal $|i\rangle$ in the sum identity gives $R_i\chi=\chi_*+\chi_i$. Therefore

$$
a_i V|i\rangle=a_i\chi_*\otimes|i\rangle+\chi_i\otimes\psi .
$$

Taking norms gives $\|\chi_i\|^2=p_i b$ where $b=1-\|\chi_*\|^2$. Linearity and the orthogonality of the environment components prove the channel formula by tracing out the environment. No measurement of those components is required. Every $b$ is attainable by a coherent shared control, the same bit at each lab in superposition with weights $1-b,b$, and an extra copy of $\psi$ locally swapped into the output in the second branch.

### Return and geometry of timing marks

Projecting the environment onto its reference state $\chi$ gives the signal operator

$$
(\langle\chi|\otimes I)V=(1-b)I+b|\psi\rangle\langle\psi|.
$$

For any normalized incident density $\rho$ in the subspace put $r=\langle\psi|\rho|\psi\rangle$. The recombined signal passes the reference test with probability $b+(1-b)r$. The environment passes with probability $1-b(2-b)(1-r)$. A single arm calibration gives $b=[1-P(i\mid i)]/(1-p_i)$. For a phase or timing mark $\sum_i a_i |i\rangle e_i$ with unit vectors $e_i$,

$$
1-r=1-\left\|\sum_i p_i e_i\right\|^2
=\sum_{i<j}p_i p_j\|e_i-e_j\|^2.
$$

This is a measured variance of wave histories. It does not require minimizing a spatial travel distance. For $b\in[0,1]$ the return coefficient $b(2-b)$ increases strictly, so an ideal scan with $r<1$ also identifies $b$. Its inverse is poorly conditioned near complete replacement.

### When exact energy return supplies the premise

In the energy model take a finite pure reserve at sharp total, initially independent, and local conserving isometries with product ground blanks. Count all energy apart from the returned shares, in nonnegative integer units. Perfect return of that reserve on $\psi$ gives a product $\chi\otimes\phi$ with total terminal energy one and local means $p_i$ by conservation. Across each cut of one site versus the others, the initial Schmidt rank is twice that of the reserve. Local isometries preserve it. Cancel the same finite rank on output to get rank two for $\phi$ across **each** cut. Empty and occupied sectors at that site are orthogonal on both sides of the cut and both have nonzero weights. Each therefore has local rank one. Using those two local vectors as the output basis gives exactly the required pure reference wave, with phases absorbed. Here environmental return tests the returned reserve, and a coherent signal measurement must retain access to all other local records. Ignoring unmeasured waste can destroy the premise.

With only two parties [54W](armexchange-proof.md) supplies counterexamples. A dark third input with zero reference weight does not close the triangle. An independent external mark already present during the reference calibration can destroy the pure-wave premise. Exact statements alone give no tolerance for these errors.
