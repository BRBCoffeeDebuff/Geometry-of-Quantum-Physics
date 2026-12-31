# Sharp bound for unresolved lossless output groups

[Reader](returnmodes.md) · [Checks](returnmodes-check.md) · [Literature and protocol](returnmodes-protocol.md)

## Apparatus

Let $U:H\to\bigoplus_{i=1}^4 K_i$ be an isometry, $\Pi_i$ the output projections and $E_i=U^\dagger\Pi_i U$. Thus $E_i\ge0$ and $\sum E_i=I$. Conversely any such effects have a realization by stacking their square roots. A unit vector $v$ denotes an incident pulse with total action scaled to two, so $q_i=2\langle E_i\rangle_v$. Let $L$ be the sum of the two smallest $q_i$. Use the three masks, up to overall sign, with a plus on 1 and $j$, minus elsewhere, $j=2,3,4$. Their input return matrices and residual score are
$$
 B_j=2(E_1+E_j)-I,\qquad
 D(v)=\sum_j\|(B_j^2-I/3)v\|^2.
$$
These are dimensionless. Project back onto $H$ between successive passes. Just reversing twice with the entire external space would undo the masks. Each $B_j$ is a self-adjoint contraction. For mixed pulse descriptions take the expectation of the positive operator defining $D$, and use the same density matrix for $q$. Below, all inequalities also hold in that convention by positivity of variance.

## Sharp estimate

Write $x_+=\max(x,0)$. Then
$$
 D\ \ge\ c\,[(1-L)^2-1/3]_+^2,\qquad
 c=\begin{cases}3/2 & E_i\le I/2\text{ for every }i,\\
 1 & \text{without that premise.}\end{cases}
$$
Indeed $\max_j|\langle B_j\rangle|=1-L$ by complementation. Set $a_j=\langle B_j^2\rangle$. Then $\max a_j\ge(1-L)^2$ and $D\ge\sum_j(a_j-1/3)^2$ by two variance inequalities. This proves the unrestricted claim. With the extra cap, orthogonality of the four sign patterns including the all-plus pattern gives
$$
 \sum B_j^2=4\sum E_i^2-I\le I
$$
since $E_i^2\le E_i/2$. If the largest $a_j$ exceeds $1/3$ by $d$, the other two deviations sum to at most $-d$. Their squared contributions are at least $d^2/2$.

For $0\le \ell<1-1/\sqrt3$, with $h_\ell=c((1-\ell)^2-1/3)^2$,
$$
 \Pr(L\le\ell)\le \min(1,\mathbb E D/h_\ell).
$$
This includes all pairs, with no extra multiplicity correction. It also bounds the event of two **balanced** high readings and low total at most $\ell$. At $\ell=0$ balance follows under the cap, and is a separate test otherwise. To transfer a mean score between two ensembles requires equal mean normalized coherency, since the score is a linear functional of that matrix. Matching mean meter readings alone does not suffice.

## Attainability

Let $r=1-\ell$ between $1/\sqrt3$ and 1. Label the three masks $x,y,z$ and use $s_i$ for their signs at output $i$. Define $E_i=(I+\sum_j s_{ij}B_j)/4$, the inverse transform. Use a positive $\sigma_x$ eigenstate in both constructions.

1. Take $(B_x,B_y,B_z)=(r\sigma_x,t\sigma_y,t\sigma_z)$ with $t^2=(1-r^2)/2$. Each signed sum squares to $I$ by anticommutation of the Pauli matrices, hence each effect is half a projection. This is within the [known four-projection family](returnmodes-protocol.md). The score is exactly $3(r^2-1/3)^2/2$.
2. Without the cap take $(rI,\sigma_z/\sqrt3,\sigma_z/\sqrt3)$. The first two effects have eigenvalues $(1+r\pm2/\sqrt3)/4\ge0$, the others $(1-r)/4$. Only $B_x$ contributes and $D=(r^2-1/3)^2$.

Both give two readings $(1+r)/2$ and two $(1-r)/2$. Mix pulses occupying one of these blocks with pulses occupying an ideal tetrahedral block of score zero. This attains the frequency bound up to saturation for every mean budget in $[0,h_\ell]$. Relabeling copies supplies all six pairs. The proof does not require a modal basis or finite dimension.

## Why trace calibration fails

Use six orthogonal input shapes $e_{ab}$, one for each unordered pair. Put $E_i e_{ab}=\tfrac12 \mathbf1_{i\in\{a,b\}}e_{ab}$. With normalized trace $\tau$, both this model and three copies of the ideal qubit have
$$
 \tau(E_i)=1/4,\quad\tau(E_i^2)=1/8,\quad\tau(E_iE_j)=1/24\quad(i\ne j).
$$
For the first model count the three pairs containing a given label and the one containing both. For the second use the tetrahedral squared overlap $1/3$. The two tracial input ensembles also match the mean returned power $1/3$ for each mask. Yet in the first device each $B_j^2$ is a coordinate projection and they sum to $I$, giving $D=2/3$ for every input. In the second $B_j^2=I/3$ and $D=0$. A single pulse chosen uniformly among the six coordinate vectors in the first device yields all six whole pairs with equal probability. No assertion is made about other settings or the consistency required in [58A](wholeframe-proof.md).
