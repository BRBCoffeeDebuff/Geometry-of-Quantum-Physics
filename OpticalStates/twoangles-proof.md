# A constructive bound at occupation two

[Picture](twoangles.md) · [Originality screen](twoangles-protocol.md) · [Numerical controls](twoangles-check.md)

Use the [48Y apparatus and independent exit rule](phasecards-proof.md) at a fixed positive integer delay $d$. The second input is empty. Markers of amplitude overlap $\rho\in[0,1]$ act identically and separately on each particle. Retain the complete timing and sign record. A time and an arrow $v$ in the closed real unit disk are assigned to each mark before the phase scan. Given the list, the signs are independent and have means $e_\phi\cdot v$, where $e_\phi=(\cos\phi,\sin\phi)$. Timing and arrows may have arbitrary correlations. A disk arrow is also a randomized unit arrow by mixing antipodal directions independently.

**Result.** Every input supported on zero, one and two photons admits some such list law giving all ideal output statistics precisely in the range $\rho\le1/\sqrt2$. Outside it at least one source fails. If the law itself must be affine on the full set of source states, the limit is $1/2$. The first threshold is implicit in [known two-body results](twoangles-protocol.md). Here is a direct construction.

## Reduce to a pair of real planes

In each number sector use tensor coordinates on the symmetric input and randomly order the records. Dropping that order gives the physical counts. Different total numbers cannot interfere in a number-preserving circuit followed by counting. Omitting basis vectors outside the input window, put

$$K_t=(|0\rangle\langle t|+|1\rangle\langle t-d|)/\sqrt2,\qquad \sum_t K_t^\dagger K_t=I.$$

The two-dimensional coordinate indexes coherent alternatives at the specified arrival. There is no measurement of which path. For times $t,u$ apply $K_t\otimes K_u$ to the two factors of the input density operator on both sides, with adjoints on the right, and trace over unmeasured source labels. The trace of the resulting positive matrix is the probability of these times. Skip zero mass. Call the normalized matrix $R$. The signs on it have local effects

$$F_\sigma(\phi)=\tfrac12[I+\sigma\rho(\cos\phi\,X-\sin\phi\,Y)],$$

with $X,Y,Z$ the Pauli matrices, $Y_{01}=-i$. Pulling this back by $K_t$ gives precisely the direct time effect in 48Y. In particular the off-diagonal coefficient in row $t$, column $t-d$ is $\sigma\rho e^{i\phi}/4$.

Let $U=\mathrm{diag}(1,-i)H$ with $H$ the normalized Hadamard matrix. Conjugation sends $(X,-Y)$ to $(Z,X)$. In these coordinates every product effect is real symmetric. Replacing the transformed density by its entrywise real part leaves its trace against every such effect unchanged. The real part is real symmetric and positive on all real vectors, hence positive. Take its real orthonormal spectral decomposition.

## Four choices for a pure component

The real singular value decomposition of a normalized component reshaped as a two-by-two matrix yields the vector

$$(A\otimes B)(c|00\rangle+s|11\rangle),\qquad A,B\in O(2),\quad c,s\ge0,\quad c^2+s^2=1.$$

In the local Schmidt axes ordered $(Z,X)$ both means before marking are $(c^2-s^2,0)$. The correlation matrix is $\operatorname{diag}(1,2cs)$ by applying each Pauli product. Each local mean acquires one factor of $\rho$ and the joint moment two.

Draw $h=\pm1$ with $\Pr(h=1)=c^2$, and independently a fair $k=\pm1$. In these axes assign both photons the same arrow

$$v=\rho(h,k\sqrt{2cs}).$$

Its first moment and its second moment matrix are exactly the required moments. Its length is $\rho\sqrt{1+2cs}\le\sqrt2\rho$. To return to the measured axes transform the two copies separately by $L(A)$ and $L(B)$, where

$$L(A)_{ij}=\tfrac12\operatorname{tr}(\sigma_i A\sigma_j A^T),\qquad (\sigma_1,\sigma_2)=(Z,X).$$

Conjugation preserves the real symmetric traceless plane and its trace inner product, so these are orthogonal matrices. This transforms both means and the correlation correctly. A binary pair law is determined by the two means and the product moment since its probability at $(a,b)$ is $(1+a\mu_1+b\mu_2+ab\mu_{12})/4$. Thus the list works even for separately chosen phases on the two formal factors. Only a common dial is required in the instrument. A single photon uses its planar mean and a vacuum uses the empty list.

## Why we cannot raise either limit

For the coherent equal pair of early and late groups, the all-middle event has mass $1/4$. On that event the product of signs has mean $\rho^2\cos(2\phi)$. A product of two unit-bounded sinusoidal means has second-harmonic amplitude at most $1/2$ by the product-to-sum identity. Mixing preserves the bound since the times precede the phase. This proves necessity even on one common dial. Orthogonal source labels distinguishing the two histories erase this fringe. A diagonal conditional density has a trivial zero-arrow representation.

Now impose one affine rule. Randomizing preparations must randomize their hidden laws with the same weights, and two decompositions of the same state must give the same law. Restrict to one photon in the span of $|t\rangle,|t-d\rangle$. For every set of arrows the probability of time $t$ and membership in the set is a bounded affine functional on density operators. In finite dimensions it is the trace against a positive effect, obtained by linear extension on positive matrices after multiplying by their trace. Additivity in every state gives an operator measure $M_t(dv)$. Time mass and signed means require

$$\int M_t=I/2,\quad \int v_x M_t=\rho X/2,\quad \int v_y M_t=-\rho Y/2.$$

The integral of $v_x+i v_y$ equals $\rho|1\rangle\langle0|$. Its $(1,0)$ entry has absolute value at most $\sqrt{\int M_{11}\int M_{00}}=1/2$ by positivity, $|v|\le1$, and Cauchy–Schwarz on the densities relative to the trace measure. Conversely the explicit positive angle measure in [48Y](phasecards-proof.md) supplies an affine assignment for every occupation when $\rho\le1/2$.

This second obstruction depends on the one-photon states being allowed. It says nothing about the optimum affine rule on an isolated fixed two-photon sector. The first construction may depend nonlinearly on the input density. A hidden representation of a mixed preparation computed afresh can therefore differ from the mixture of the representations of its constituents. Neither argument explains why action is discrete.
