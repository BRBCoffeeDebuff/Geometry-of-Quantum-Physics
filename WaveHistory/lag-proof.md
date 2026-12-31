# 27D · An exact count for lossless time-bin guides

[Physical picture](lag.md) · [Prior work](lag-protocol.md) · [Tests](lag-test.md)

## Apparatus and theorem

There are $N\ge1$ input time bins numbered from zero with orthogonal translated shapes and two polarization modes per bin. For ideal time readings take disjoint identical shapes with the same within-bin centroid, or an instrument that reports the bin index. A normalized ensemble of waves is represented by $2\times r$ matrices $X_k$, with columns the pure amplitudes multiplied by square roots of ensemble weights. Zero-extend outside the bins. The block matrix $\rho_{kl}=X_kX_l^\dagger$ is any positive unit-trace state on $2N$ modes. Power at bin $k$ is $\operatorname{tr}(\rho_{kk})$. Standard quantum theory gives this law for one excitation. This is an assumption on readout.

A section delays the positive eigenpolarization of $\sigma_n=n\cdot\sigma$ by $d\ge1$ integer slots. The other has zero relative delay. The three Pauli matrices use $\sigma_x$ for the diagonal sum versus difference, $\sigma_y$ for the two circular states and $\sigma_z$ for horizontal versus vertical. With $P=(I+\sigma_n)/2$ the transformation is

$$
 Y_k=(I-P)X_k+PX_{k-d}.
$$

Allow arbitrary constant polarization unitaries, identical in every slot. A known common delay merely adds to the time reference. Fix integer $D\ge0$ and allow any number of sections with $\sum d\le D$. No selective loss, time-dependent switches, setting information at the source or free repeated passage through an uncounted delay. A query returns exactly one number, the total mean slot, summed over polarizations. The goal is to answer every query on the same unknown preparation.

**Theorem.** For arbitrary mixtures, the least number of exact means is

$$
 K(N,D)=\mathbf1_{N>1}+
 \begin{cases}
 0 & D=0,\\
 3+6\min(N-1,D-1) & D\ge1 .
 \end{cases}
$$

The upper bound uses fixed settings. The lower bound applies to deterministic adaptive selection of settings too. It counts scalar expectations, not photons, run time or raw readings available in a more informative experiment.

## Which correlations survive

Write the initial mean and lag matrices as

$$
 \mu=\sum_k k\operatorname{tr}(X_kX_k^\dagger),\qquad
 B_m=\sum_k X_kX_{k+m}^\dagger,\qquad
 C_j(m)=\operatorname{tr}(\sigma_j B_m).
$$

Then $B_{-m}=B_m^\dagger$, $B_m=0$ at $|m|\ge N$, $\operatorname{tr}B_0=1$ and $C(0)$ is the real integrated Stokes vector. These are time-bin versions of [time-integrated coherence Stokes parameters](lag-protocol.md#prior-work). The proposed list consists of $\mu$ if unknown and, for $D\ge1$, $C(0)$ and the complex $C(m)$ at $1\le m\le\min(N-1,D-1)$.

For the section above, orthogonality of the two projectors kills the cross term in the trace **at every output time**. Thus power is conserved and

$$
 \mu'=\mu+\frac d2(1+n\cdot C(0)).
$$

The remaining lags follow by substitution, writing $P_0=I-P$ and $P_d=P$,

$$
 B'_m=\sum_{s,t\in\{0,d\}}P_s B_{m+s-t}P_t .
$$

A constant wave plate conjugates every $B_m$. A change in any $B_m$ by a scalar multiple of $I$ contributes only to the same scalar part of $B'_m$. Terms at unequal shifts vanish since $P_sP_t=0$ then. Hence no scalar lag other than the known normalization can ever affect any of these means. This assertion can fail for a selected output or loss.

If a cascade has $R$ steps remaining, storing lags $|m|\le R-1$ suffices. After a section costing $d$, every required index for the next $R-d$ steps reaches back at most $R-d-1+d=R-1$. The last step needs only the current integrated polarization. With no remaining steps only the mean is needed. This proves sufficiency, including delays larger than the input separation. Zero padding is needed initially, since later shifts can populate previously absent lags.

## Measuring the list

The bypass gives $\mu$ unless it is already zero by $N=1$. A unit shift along each of $x,y,z$ gives $\mu+(1+C_j(0))/2$. For each positive lag $m$ in the list take three cyclic triples $(n,b,q)=(x,y,z),(y,z,x),(z,x,y)$. First delay the positive state along $s n$ by $m$ for $s=1,-1$. Then delay along $b$ by one step. Denote the measured means by $M_s$. Form

$$
 R_s=2\left[M_s-\mu-\frac m2(1+s C_n(0))\right]-1.
$$

This is the polarization along $b$ just after the first step. Since $b\perp n$, the same-branch terms in that polarization vanish. With $P_\pm=(I\pm s\sigma_n)/2$ and $q=n\times b$,

$$
 P_-\sigma_bP_+=\sigma_bP_+=(\sigma_b-is\sigma_q)/2,\qquad
 R_s=\operatorname{Re} C_b(m)+s\operatorname{Im} C_q(m).
$$

Thus the half sum and half difference recover all six real coordinates at that lag. The signs depend on the order $X_kX_{k+m}^\dagger$ and on which state is delayed. The total delay used is $m+1\le D$. No intermediate measurement is made.

## Why fewer means cannot suffice

Each listed coordinate is a real linear functional of $\rho$. Modulo the constant trace functional, the listed functionals are independent. At lag zero the three traceless polarization matrices are independent. The mean has diagonal blocks $kI$, independent of trace for $N>1$. At each nonzero lag the corresponding block diagonal of a Hermitian test matrix is arbitrary complex in the three Pauli directions, with conjugate transpose on the opposite diagonal. Real and imaginary parts give six independent real directions. Different lags have disjoint support. This proves the count.

To see why positivity and adaptation cannot improve it in the stated class, run any putative method with fewer exact means on $\rho_0=I/(2N)$. The queried linear functionals on that branch cannot span the list modulo trace. There is a traceless Hermitian perturbation annihilating the queried functionals and changing at least one coordinate. Both signs of a sufficiently small perturbation of $\rho_0$ are valid states. They return the same means along the entire adaptive branch but some allowed target distinguishes them by the explicit reconstruction above. No nonlinear final processing resolves that ambiguity. The general span principle is [known prior work](lag-protocol.md#prior-work). The restricted class of pure states has no interior of this kind. No minimality for pure inputs is asserted.

For $N=4,D=3$, $K=1+3+12=16$ while the full mixed state has $8^2-1=63$ coordinates. For arbitrarily large $D$ the required number saturates at 22. For $D=1$ only the bare mean and total polarization matter. For $N=1,D=0$ the unique mean is zero.

## Exact blind spots

For $m\ge1$ compare $(|0,H\rangle\pm|m,V\rangle)/\sqrt2$. The entire input histogram and zero-lag polarization agree. The relative sign first enters at lag $m$. Budget $D\le m$ hides it from every mean. Delaying $H$ by $m$ then the sum by one yields means $m+1$ and $m$ exactly. This also shows why discarding the last included lag fails.

For a stronger failure consider
$\rho_\pm=|\psi_\pm\rangle\langle\psi_\pm|\otimes I_2/2$ with
$|\psi_\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$ in time. Only a scalar lag changes. Every mean agrees, regardless of $D$. Three one-step delays on axes $z,x,z$ have transfer polynomial

$$
 U(v)=\frac12\begin{pmatrix}
 v^2(1+v)&v(v-1)\\ v(v-1)&1+v
 \end{pmatrix}
$$

where $v$ delays by one. Multiply by $(1\pm v)/\sqrt2$ and take half the squared Frobenius norm of each coefficient for the two equally likely polarizations. The output distributions in slots 0 through 4 are $(1,6,2,6,1)/16$ and $(1,2,10,2,1)/16$. Both means are 2. The counterexample concerns ideal stationary optics. Switching an analyzer according to the slot, resolving the time distribution, or conditioning on a polarization changes the question.
