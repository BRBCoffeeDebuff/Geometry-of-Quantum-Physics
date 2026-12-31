# Clock instability and a bound from two harmonic fillings

[Reader](turntail.md) · [Checks](turntail-check.md) · [Literature and protocol](turntail-protocol.md)

### Two bounded-energy sequences with identical clock readings

Recall the [57S](twoturnmatrix-proof.md) two-channel winding-two model. Use its notation for the velocity $D$, mean $A$, energy $E$ and scalar $J$. The opposite-root minimum $U_{\rm sep}=\operatorname{diag}(B_{1/2},B_{-1/2})$ has $A=I,E=5/3,J=68/15$. Its Pauli-averaged clean split probability is $59/75$.

For integers $n\ge2$ take $z=e^{i\theta}$ and
$$
 U_n=z\,\operatorname{diag}\left(\exp(i c_1\sin(n\theta)/n),
                     \exp(i c_2\sin(n\theta)/n)\right),\qquad
 (c_1,c_2)=(6,-2)/\sqrt{15}.
$$
The signed winding is two. Velocities are $1+c_j\cos(n\theta)$, so $A=I$, $E=1+(c_1^2+c_2^2)/4=5/3$, $J=4+(c_1+c_2)^2/2=68/15$ exactly. The signs of the instantaneous velocities need not be positive.

In the [57R normalization](oneturnmatrix-proof.md) $F(W)=\sum |k|\|W_k\|_F^2$. For the diagonal perturbation $W_n=z^{-1}U_n$,
$$
 F(W_n)\le\|W_n-I\|_{L^2}\|\partial_\theta W_n\|_{L^2}
 \le (c_1^2+c_2^2)/(2n).
$$
This is Fourier Cauchy–Schwarz with normalized angular measure. The extra cost $F(U_n)-2$ is twice the negative-frequency mass with weight $|k|$. Shifting by $z$ can only reduce this mass, and $W_n$ has zero winding, so the excess is at most $F(W_n)$. The perturbation even tends uniformly to identity.

In the filled system the clean split for $z I$ is certain in every constant basis. The change of the many-body ray under $W_n$ has squared infidelity at most $F(W_n)/2$ against the filled reference, since a nonblank occupation at zero net charge requires at least one particle. Apply the same shift $zI$ to both states. Implementer phases drop out and every split test accepts the ideal state with certainty. Hence the clean split rate for $U_n$ tends to one in every basis. Its limiting difference from the clock answer is $16/75$. This refutes even continuity of that shortcut in the excess cost at bounded energy. It does not refute its exact minimum statement.

### A stable substitute in the filled model

For **any** smooth two-channel winding-two drive let $H$ be the number of holes. Use [32O](../Receivers/leviton-proof.md) and [57R](oneturnmatrix-proof.md) to get
$$
 \mu=E[H]=(F(U)-2)/2,\qquad E[H(H-1)]\le\mu^2 .
$$
Here expectations use the ideal occupation record. The hole correlation operator is a positive trace-class contraction. Diagonalizing it in the negative-frequency space gives independent Bernoulli hole populations by the Slater determinant rule, proving the factorial bound including deterministic holes. The particle count is $H+2$.

For the rank-one channel projector $P_j$ onto the first output of basis $j$ put
$$
 M_j=U^\dagger P_j U,\qquad m_j=\operatorname{tr}(P_j A),\qquad
 V_j=\tfrac12 F(M_j),\qquad S_j=1-(m_j-1)^2-V_j .
$$
Then $m_j$ and $V_j$ are the mean and variance of the net number $Q_j$ in that channel. For variance, applying the number operator minus its mean to a filled determinant produces the one-pair amplitudes given by its occupied-to-empty block in the input basis. Their squared norm is $\sum_{k>0} k\|(M_j)_k\|_F^2$. The negative and positive sums are equal by Hermiticity. Normal ordering subtracts a scalar and leaves variance unchanged. This is the [Makhlin–Mirlin harmonic extension formula, Eq. 18](https://arxiv.org/pdf/cond-mat/0105414#page=3) in projector normalization. Nonzero source winding changes the mean and requires the reservoir convention. The variance concerns net charge, including any holes.

For $H=0$, $Q_j$ is 0, 1 or 2. The score $1-(Q_j-1)^2$ is exactly the clean split indicator. With $h\ge1$ holes the indicator vanishes, and the score lies between $1-(h+1)^2$ and 1. Thus with $p_j$ the actual unconditional probability of a clean split,
$$
 S_j-\mu\le p_j\le S_j+3\mu+\mu^2.
$$
This uses no fixed upper cutoff on the number of excitations.

### Three axes lower the worst-case correction

Average over the three Pauli bases, denoting averages by bars. In the sector $H=h$, the net channel imbalance $Q_j-1$ is the $j$ component of the total channel spin. Each particle contributes a fundamental spin half and each hole the conjugate spin half. This follows by writing the channel number difference on the two-particle species as a sum of Pauli matrices divided by two, with the negative transpose on holes. The reference has zero imbalance. Antisymmetry can restrict the allowed spins but cannot enlarge the maximum $(2h+2)/2=h+1$. The sum of the three squared components has eigenvalues $\ell(\ell+1)$, with $\ell\le h+1$. All these operators preserve the hole number, so coherent cross terms between sectors drop out.

The mean of the three scores in any sector $h\ge1$ is therefore between $1-(h+1)(h+2)/3$ and 1. Since $(h+1)(h+2)/3-1\le h+2h(h-1)/3$ at integer $h\ge1$,
$$
 \boxed{\bar S-\mu\le\bar p\le\bar S+\mu+\tfrac23\mu^2 .}
$$
Intersect with $[0,1]$. These are uniform error estimates once the full surface costs and means are known. If only their intervals are known, take the lower and upper endpoints of the realizable score bounds and the upper endpoint for $\mu$. The simple common ripple $U_n=z e^{i\sin(n\theta)/n}I$ gives $\bar S=1$ but a nonzero chance of holes. Here $\Pr(H>0)\ge\mu-\mu^2/2$ using the factorial bound, so the lower endpoint is sharp to first order. A common phase alone cannot replace the first surface.

The result remains conditional on the sharp filled sea and its observation. For classical continuous charges $Q_j$, $1-(Q_j-1)^2$ need not be any event indicator. It is precisely the allowed count spectrum at $H=0$ that makes the argument work.
