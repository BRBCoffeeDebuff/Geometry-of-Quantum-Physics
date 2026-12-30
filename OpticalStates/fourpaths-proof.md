# An absolute-order minimum on three and more paths

[Reader](fourpaths.md) · [Checks](fourpaths-check.md) · [Literature and protocol](fourpaths-protocol.md)

Let $m\ge2$ and $S=\sum_i Q_i$. Use the [lifted phase filling](zerocost-proof.md) and passive cover representation. The input density operator is supported on $Q_1-Q_i=2$ for every $i>1$. Define $F=(S-2)/m$. On the input the joint values are $(2+f,f,\ldots,f)$ at $F=f$. The criterion is
$$\mathcal E=\int_{SU(m)}\sum_i\mathrm{tr}\left(U(g)\rho U(g)^*|Q_i|\right)dg.$$
The measure is normalized. This prices a vector history, not a ray with its phase discarded. Conventional optics assumes a symmetric pair on the first path. Its cost is 2 in every basis and its return amplitude is $V_{11}^2$. We minimize over all admissible sectors and mixtures.

## The lattice behind the argument

By [relative closure](emptyarm-proof.md), $\exp(2\pi iQ_i)$ is the same central unitary for all $i$. On the input it equals $\exp(2\pi iF)$, also central. Equality persists on its cyclic space. Equivalently twist away $F$ by multiplying a lifted control by $\exp(-iF\Theta)$ where $\Theta$ is the unwrapped determinant angle. The new generators $A_i=Q_i-F$ have integer spectra on the entire orbit, sum to two, and have input weight $(2,0,\ldots,0)$. This does not set the physical offset to zero. Costs still use $Q_i=A_i+F$.

The representation after untwisting descends to $U(m)$. We can decompose by the central spectral measure of $F$ and the compact irreducible blocks. Equivalently the following pointwise estimates use only the joint spectral law after each rotation. Infinite energy cannot improve a finite minimum.

## Four or more paths

For integers $a_i$ summing to two and $0\le u\le1$,
$$\sum_i|a_i-u|=\sum_i|a_i|+u(m-2r),\qquad r=\#\{i:a_i\ge1\}.$$
At $u=0$ the sum is at least two. At $u=1$ it is at least $m-2$ by the triangle inequality. Interpolate, and use the same triangle inequality outside this interval, to get
$$\boxed{\quad\sum_i|a_i+f|\ge2+(m-4)|f|\quad(m\ge4).\quad}$$
For $f>0$ the stronger bound is $2+mf$. For $f<-1$ use $m|f|-2$. Thus $m>4$ forces $f=0$ at the minimum. At $m=4$ a negative offset between $-1$ and zero would require equality after almost every rotation. At the input weight the cost is $2+2|f|$, strictly larger. The input-weight projection has continuous probability equal to one at identity in each occupied fibre. Its neighborhood has positive Haar measure. The strict excess therefore persists in the average for every such negative offset. Equivalently restrict first to $|f|\ge\epsilon$ and use continuity of that bounded joint projection. The same argument works for any orientation distribution with full support, even one with no atom at identity.

With $f=0$ equality forces no negative orders anywhere on the orbit. Indeed a negative spectral projection has continuous expectation and would increase the cost on an open set. This condition extends to the cyclic span. Every rotation on just the last $m-1$ arms preserves the first and total orders, so those other orders still sum to zero. Nonnegativity makes each zero. Diagonal rotations there fix every such rotated input vector. Every unitary on those arms is a conjugated diagonal rotation, hence the whole stabilizer fixes the original vector. Apply [52J](onearm-proof.md) to each pure input in the support. The orbit is the ordinary symmetric square, up to a multiplicity space on which controls act trivially. In particular the output orders follow the multinomial pair rule if these generators are read out. This argument needs no classification of the other representations.

## Why three is a tie

After untwisting, an irreducible three-path block containing the input has dominant integer weight $\lambda=(p+q+r,q+r,r)$ where $p,q\ge0$ and $p+2q+3r=2$. Haar averaging makes its weights equally likely **with multiplicities**. This follows from Schur averaging also with spectator multiplicities. The [interlacing formula](fourpaths-protocol.md) gives rows $(u,v)$ and $k$ with
$$\lambda_1\ge u\ge\lambda_2\ge v\ge\lambda_3,\qquad u\ge k\ge v.$$
Each pattern contributes weight $(k,u+v-k,2-u-v)$. Summing $u-v+1$ gives dimension $(p+1)(q+1)(p+q+2)/2$. At fixed weight, $k$ and $u+v$ are fixed. Its multiplicity is at most $1+\min(p,q)$.

At $f=-1$ the cost is an odd integer, at least three except on permutations of $(1,1,0)$ before shifting, where it is one. Their probability is at most
$$6/[(1+\max(p,q))(p+q+2)]\le1/2.$$
Indeed $\max(p,q)\ge2$. With smaller indices the sum condition permits only $(0,1)$, whose weights are just permutations of $(1,1,0)$, excluding the input. Equality in the bound within the allowed class requires $(p,q)=(2,0)$. The mean cost at $-1$ is consequently at least two. It is at least two at zero by the triangle inequality. It is affine between consecutive integer shifts, and at all other integer shifts the bound $|2+3f|$ is strictly larger than two. At zero equality again gives the ordinary orbit. In $\mathrm{Sym}^2$ the six weights consist of three doubled and three split patterns. Hence both endpoints and the entire segment $[-1,0]$ cost two. The minimizing states are exactly mixtures or coherent superpositions supported on the indicated shifted copies with the relative input fixed. The two-path case is [52W](zerocost-proof.md).

## What the choice of mixer changes

In the symmetric square, let $B$ be the average probability of a double at a single output. Then the mean cost at $f=-1$ is $m-2+2B$. With Haar mixing $B=2/(m+1)$ by counting patterns. At $m=3$, a balanced splitter with $B=1/3$ lowers that shifted cost to $5/3$. Even a small admixture of this setting into Haar breaks the tie. With $m\ge4$, the lower bound is pointwise and full support supplies strictness. The three-path tie is a property of the stated averaging law.
