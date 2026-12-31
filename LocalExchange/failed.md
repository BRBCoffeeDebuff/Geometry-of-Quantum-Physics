# 62C · Energy changes on launches that leave no mark

[Index](README.md) · [Prior work and test design](failed-protocol.md) · [Program](failed.py) · [Data](failed-data.csv) · [Exact cases](failed-tests.csv) · [Mixed tests](failed-mixed.csv) · [Controls](failed-controls.csv) · [Replay](README.md#replay)

When two different starts can lead to the same finish, a reversible wave evolution has to keep them distinguishable somewhere. Their unsuccessful parts must overlap in a particular way. That forces some of the failures to change energy too.

For a receiver with four incident modes, let the two starting labels have odds four to one and require success at least 15% of the time for every wave. Of all launches, at least 7.5% must both succeed and change bare energy. **Including unsuccessful launches raises the minimum to 9.19%.** If the wave transmission probabilities are the same in each direction, the minimum rises to **12%**. Devices reaching the last two values have exactly the same success statistics on every input.

![The success contribution understates the minimum chance of a bare energy change. At unequal weights reciprocity raises the minimum further.](failed.png)

The elementary optical origin is [Schnabel et al., Eq. 12](failed-protocol.md). Two inputs sharing a third port in a symmetric lossless three-port scatterer cannot be completely isolated. The question here is whether arbitrary mixing among many such inputs can evade the bound.

## Exact setting and result

In [62B](detuned.md) specialize to $N=2k$ incident modes, two ready labels with weights $q_0=q$ and $q_1=1-q$ strictly between zero and one, and $k$ accepted output configurations. Initial total bare energies differ by $\delta>0$. Each accepted output has one of those two energies. The only failure outputs are the original two incident blocks of size $N$ each, with their original energies. The joint evolution is unitary. Measure initial and final total bare energies with the acceptance flag. Sample the incident modes uniformly. Specify a success floor $p>0$ on all pure input shapes.

Set
$$
a=p/q,\qquad b=p/(1-q),\qquad c=\sqrt{1-a-b}.
$$
Feasibility requires $p\le q(1-q)$ from [62B](detuned.md#when-every-pair-is-needed). The least **total probability of a bare-energy change per launch** is
$$
R_{\rm free}=\frac{1-\sqrt{1-4p}}4 .
$$
Restrict the unweighted sums of transition probabilities from one incident block to the other to be equal in the two directions. This follows, for example, from a symmetric unitary in the specified basis. The sharp result then is
$$
R_{\rm balanced}=\frac p2+\frac{ab}{2(1+c)^2}.
$$
The rate on successes alone is at least $p/2$ in either case. Both optima reach that contribution. The joint second moment of the energy change including failures is $\delta^2 R$ because the only possible changes are zero and $\pm\delta$. This does not specify the sign or the net work.

### Overlap forced by the accepted amplitudes

Let $C_i$ be the $k$ by $N$ matrices into the accepted block. The square argument of 62B gives $C_0 C_0^\dagger\succeq aI$ and $C_1 C_1^\dagger\succeq bI$. Every accepted row therefore receives at least $p/N$ per launch from each label, of which exactly one label changes energy. This proves the successful lower bound.

For each accepted unit vector $e_j$ of an orthonormal basis choose incident vectors
$$
v_{ij}=C_i^\dagger(C_i C_i^\dagger)^{-1} e_j .
$$
They have individual norm at most $1/\sqrt a$ or $1/\sqrt b$, but are generally **not orthogonal**. To avoid counting the same incident direction twice, use instead a singular vector decomposition of $C_0^\dagger C_1$. Its $k$ positive singular values are at least $\sqrt{ab}$ since both factors on their active subspaces have the indicated minimum singular values. Each pair of left and right singular vectors $u_{0j},u_{1j}$ belongs to the corresponding row spaces of $C_i$. Each family is orthonormal.

Launch such a pair from its two different ready labels. Their full output vectors must be orthogonal. Their accepted components have overlap of magnitude at least $\sqrt{ab}$. Thus their failure components $f_{0j}, f_{1j}$ have opposite overlap of the same magnitude. Their squared lengths are at most $1-a,1-b$ because the inputs are in the row spaces. This reasoning pairs columns for a proof only. The uniform test ensemble need not know the singular vectors.

### Unrestricted lower limit

For each pair call a failure in the other energy block an error in identifying the starting label. With $h_i=\sqrt{q_i} f_{ij}$ we have $S=\|h_0\|^2+\|h_1\|^2\le1-2p$ and $|\langle h_0,h_1\rangle|\ge p$. Even the best binary projective measurement makes errors of total weight at least
$$
\frac{S-\sqrt{S^2-4|\langle h_0,h_1\rangle|^2}}2
\ \ge\ \frac{1-2p-\sqrt{1-4p}}2 .
$$
This is the [Helstrom formula](failed-protocol.md). Diagonalize $h_0h_0^\dagger-h_1h_1^\dagger$ and assign its positive part to label zero. The trace norm is the square root in the formula. Summing over $k$ pairs, dividing by $N=2k$ and including at least $p/2$ on successes gives the stated result. Unused columns contribute nonnegative errors.

### Balanced lower limit

Let $kx$ be the common unweighted sum of failure transition probabilities in one direction, summed over **all** incident columns of that label. For the selected $k$ columns of label $i$ let $x_i$ be the average probability of going to the other failure block. Both obey $x_i\le x$. Split the failure overlaps into the two blocks and apply Cauchy–Schwarz over all selected columns. Then
$$
\sqrt{ab}\le\sqrt{(1-a-x_0)x_1}+\sqrt{x_0(1-b-x_1)} .
$$
Write $x_0=(1-a)\sin^2 s_0$ and $x_1=(1-b)\sin^2 s_1$, with angles in $[0,\pi/2]$. The right side is $\sqrt{(1-a)(1-b)}\sin(s_0+s_1)$. At $x_0=x_1=z=ab/(1+c)^2$ it equals $\sqrt{ab}$ with $s_0+s_1\le\pi/2$. Indeed the complementary square roots are $1-a/(1+c)$ and $1-b/(1+c)$ and their product minus $z$ is $c$. If $x<z$ both angles are smaller, a contradiction. The failed contribution per launch is $x/2$ so the result follows. The scalar bound agrees exactly with the earlier three-port result. Unrestricted mixing cannot improve it under this aggregate balance assumption.

### Why both limits can be reached

Choose a separate triple for each accepted row $j$. In the label-zero block use incident coordinate $2j$ and in the label-one block use $2j+1$ with indices starting at zero. Let $v=(\sqrt a,\sqrt b)^T$. The symmetric unitary in each triple is
$$
U_*=\begin{pmatrix}
I_2-vv^T/(1+c)&-iv\\
-iv^T&c
\end{pmatrix}.
$$
It rotates the bright direction $v/\|v\|$ and the accepted coordinate through angle $\arcsin\|v\|$, leaving the other direction unchanged. Leave every unused incident coordinate unchanged. Then $G=pI$ and each cross probability on failure is exactly $z$. This realizes the reciprocal optimum with a real constant generator when one may choose the common active diagonal. Fixing the diagonal to the split bare energies adds a constraint. The construction could require local energy shifts.

For the unrestricted version rotate just the two failure outputs of each triple into the Helstrom basis, taking the positive eigenvector to block zero. This leaves the complete accepted map untouched. These rotations achieve the separate minima simultaneously. At equal weights the two rates coincide. The lower rate with unequal weights can require unequal transmissions. Both devices are reversible as unitary evolutions.

## Checks, failed shortcuts and a proposed comparison

[Program](failed.py) evaluates the full unitaries, diagonalizes the two-state discrimination problem and independently optimizes a scalar rotation. [Exact cases](failed-tests.csv) include small success probability $10^{-5}$ and the feasibility endpoint. [Mixed tests](failed-mixed.csv) use 1,280 random matrices and 1,280 rotated attaining contacts through $k=5$. Seed 620307, tolerance $10^{-9}$. Run [62B](detuned.py) first. Its [detuned star](failed-controls.csv) at $q=2/3,p=1/8$ gives 0.0757952 versus a balanced lower limit of 0.0752360 and a free lower limit of 0.0732233. That particular static star misses both optima. Extra accepted outputs can reduce the change probability to zero by absorbing all four coordinates within their own energies.

For the preselected $q=0.8,p=0.15$ alternatives the successful contribution is 0.075. The failed contributions are 0.0168861 and 0.045. Compare total rates at the midpoint 0.1059431 on 16,000 independent uniform launches. With absolute bias at most 0.001, either directional error is bounded by $\exp[-32000(0.0140569-0.001)^2]<0.005$. Leave exact equality open. The less asymmetric comparison has almost no remaining margin at the same bias and would need over 65 billion launches by the same bound. Use only the larger-contrast comparison as confirmatory. Verify the resolved energies, weight, basis sampling, failure sector completeness, timing and losses separately. A low rate excludes the specified balanced model given these premises. A higher one does not prove reciprocity.

**Assessment.** Ordinary unitary geometry forces an observable contribution from rejected signals and explains it by the overlap of their waves. Classical lossless networks have the same intensity constraint. This comparison assumes the two energy levels, the mode count and the measurement law. It neither selects the levels nor establishes irreversible records.
