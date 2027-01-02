# Classification at fixed average pair score

[Reader](freecurves.md) · [Registration](freecurves-protocol.md) · [Exact certificate](freecurves-check.md)

## No assumed covariance

The input is a disk point $u$. Each of three binary questions is a planar direction. Retain normalization, consistent marginals, affine mixing of inputs and of each question independently in joint tests, and answer reversal on axis reversal. Thus, for signed axes $a,b,c$,
$$F(u,a,b,c)=8p_{+++}(u,a,b,c)$$
is separately affine in the four disk vectors and equals 1 at $a=b=c=0$. Every sign probability is obtained by changing the signs of its axes. Conversely every nonnegative such polynomial gives consistent normalized signs by this rule. Of the $3^4=81$ coefficients in the tensor of $(1,x,y)$ coordinates, three are fixed by normalization.

Define $R$ by averaging the mean sign with input and local dial matched over unit phases and readers. Define $C$ by averaging the pair product on input zero over same-axis angles and pairs. These averages are the mean half-traces of the corresponding bilinear tensors. No curve has been assumed.

Average the table over common rotations, reflections and permutations of readers. This preserves positivity, $R$ and $C$. A half-turn removes the single biases and input-dependent pair terms. Orthogonal invariance reduces the remaining single and pair matrices to scalar multiples of the identity. The [trine argument](trineforce-proof.md) then gives $R\le1/2+C/4$. At equality, the averaged nonnegative table is zero on each contact
$$u=-n_t,\qquad(a,b,c)=\operatorname{perm}(n_t,n_{t+\pi/3},n_{t-\pi/3}).$$
Continuity and full support of the average make **every original rate** zero there too. Each of the four angular partial derivatives vanishes there.

## Only three parameters survive contact

For a difference of solutions there are 78 unknowns. Evaluate the value and four angular partials at all six permutations and twelve multiples of $30^\circ$. Removing the columns for the $xx,xy,yy$ entries of the last pair on input zero leaves a matrix of rank 75. This is an exact lower bound by [a nonzero minor modulo 13](freecurves-check.md). Thus specification of those three entries fixes the whole table. This is a computer-assisted linear algebra step. A numerical rank alone would be insufficient.

To see the available directions, take the three [49C operators](phaseprice-proof.md) $K_0,K_1,K_2$. Replace them by
$$K_0+zK_2,\quad K_1,\quad \sqrt{1-|z|^2}K_2,\qquad |z|\le1.$$
Orthogonal ranges of the two outer operators preserve trace. The sign law is affine in the real and imaginary parts of $z$. For input phase $w=e^{it}$ and complex signed unit axes with sum $B$ and product $P$, the three original transition amplitudes are
$$A_0=(2+w\bar B)/16,\quad A_1=\sqrt3(\bar B+w B\bar P)/16,\quad A_2=(B+2w)\bar P/16.$$
These follow by expanding the normalized symmetric basis states. Sum the three squared moduli and add $2\operatorname{Re}(z A_2\bar A_0)$ to get the modified probability. Use affine extension for mixed inputs.

Expanding gives the same pair matrix on every pair and a common single response matrix
$$M=\tfrac12 I+\tfrac14\begin{pmatrix}\Re z&\Im z\\\Im z&-\Re z\end{pmatrix},\qquad
L=\tfrac38 I+\tfrac12 M.$$
Thus the pair mean is $a^TMb$ and the single mean $u^TLa$ with no bias. For example, averaging the cross term over opposite inputs gives $\operatorname{Re}(z B\bar P)/32$ in each probability, the sum of the three anisotropic pair terms. Half-traces stay $1/2$ and $5/8$. A third independent solution direction is obtained by subtracting the unmodified table from the pure central channel $|0\rangle\mapsto D_1, |1\rangle\mapsto D_2$, whose scores are $2/3,2/3$ by [49B](thirdreader-proof.md). Consequently the contact space is exactly three dimensional in differences. The trace direction changes $C$, so at $C=1/2$ only the two coordinates of $z$ remain.

## Positivity and a failed conjecture

Algebraically continue the affine cross term to arbitrary $z$. Rotate all directions so the strong eigenaxis of $M$ is horizontal. With all axes along it and input opposite, the rate is $(1-|z|)/128$, so positivity forces $|z|\le1$. This is precisely the realized disk. Every allowed optimal planar table at this value of $C$ has a quantum realization.

Zero pooled bias does not remove the freedom. It is already forced. For $z=1$ the two directional single contrasts are $3/4,1/2$. For $z=0$ they coincide. If instead one maximizes the worst aligned contrast over readers and phases, it cannot exceed the optimal average, which the isotropic law attains everywhere. Equality needs the same average and no directional loss, forcing $z=0$. The same conclusion holds with a cap $C\le1/2$ since the bound is strictly increasing in $C$.

This identifies the sign experiment only. Internal channels outside the tested plane, waveforms, stored energy and the reason for optimizing the contrast have not been identified.
