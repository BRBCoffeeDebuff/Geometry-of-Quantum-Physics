# The price of erasing time information in an additive meter

[Guide](quietsum.md) · [Search and scope](quietsum-protocol.md) · [Numerical checks](quietsum-check.md)

## Model and claim

Use the [48A meter](sumwave-proof.md) with source histories now represented by orthogonal states $|q\rangle$, $q=(q_1,\ldots,q_M)$ nonnegative in coherent displacement units. They control $W(q)$ on distinct incident modes and remain unchanged on a definite history. Compare two histories of equal total at most fixed $A>0$. Include all extreme histories $A{\bf e}_j$. Test a balanced superposition in their source subspace. Define visibility $V$ as twice the modulus of the off-diagonal entry after the meter, averaged over every result **before** taking the modulus. Permit conditional phase corrections preserving the history labels, arbitrary measurements of the accessible port plus a protected partner, no postselection and no operation on the lost port. The initial meter state is independent of the history. Count all incident mean excitations $n$ before the displacements.

If $V\ge1-\epsilon$ for every equal-total pair, then as $M\to\infty$ and $\epsilon\downarrow0$, along any joint sequence,

$$
\liminf \epsilon n/M\ \ge A^2/4 .
$$

The coefficient can be attained while also implementing [48A](sumwave.md) on a fixed additive lattice with $A$ an allowed total. The lattice is not needed for the coherence calculation. This theorem concerns all pair fringes under one preparation. It does not infer an entire quantum instrument from a few intensities.

## 1 · A lost quadrature sets the limit

The two output streams of the balanced device are $c=Ca+De$ and $d=Da+Ce$, with $C=(1+S)/2$, $D=(1-S)/2$ for the one-tick delay $S$. Only $c$ is accessible. For any measurement on $d$ let $p,q$ denote the two outcome laws. The all-start corrected visibility is at most their affinity $\int\sqrt{pq}$. To see this, refine the calculation by also recording the imagined lost outcome. At each joint outcome the absolute cross term is bounded by the geometric mean of the two branch probabilities by positivity. Sum absolute values over the accessible outcomes and apply Cauchy–Schwarz at fixed lost outcome. Integrate. Phase corrections cannot increase this bound. The lost measurement is a mathematical witness, with no physical need to perform it.

If the two laws have common variance $\sigma^2$ and mean difference $\Delta$, their affinity $b$ obeys

$$
\Delta b\le 2\sigma\sqrt{1-b^2}
$$

for $\Delta\ge0$, the equal-variance case of [Nishiyama's bound](quietsum-protocol.md). Indeed subtract the two centered cross matrix elements of multiplication by the outcome between $\sqrt p$ and $\sqrt q$. Each is bounded by $\sigma\sqrt{1-b^2}$ by projecting off the vector used for centering.

For positions $j<k$, put $v=({\bf e}_j-{\bf e}_k)/\sqrt2$, $s=k-j$. Pick $u$ equal to $-\sqrt2$ on $j+1,\ldots,k$ and zero elsewhere. Then $D^*u=v$ and $\|C^*u\|^2=2s-1$. The lost position weighted by $u$ contains the incident quadrature $Q_v$ plus independent vacuum noise of variance $s-1/2$. For the pair $A{\bf e}_j,A{\bf e}_k$ its mean difference is $2A$. Thus

$$
\operatorname{Var} Q_v\ge H-s+1/2,\qquad
H=\frac{A^2(1-\epsilon)^2}{1-(1-\epsilon)^2}.
$$

This lower bound uses only a single lost observable for each pair, so it applies even with a different optimal correction attempted on each pair. Exact visibility at nonzero $A$ is impossible at finite energy. For arbitrarily large totals at fixed $M\ge2$, the same pair with $s=1$ forces the worst visibility to zero for every finite-energy design.

## 2 · Add the costs without counting a mode twice

In a block of $b\ge2$ consecutive bins the sum of the projectors $vv^*$ over all pairs is $(b/2)$ times the projection onto the constant-orthogonal subspace. The average pair distance is $(b+1)/3$. Thus the trace of the position covariance on that subspace is at least $(b-1)(H-(b+1)/3+1/2)$. Each orthogonal mode costs at least half its position variance minus $1/2$. Using disjoint blocks,

$$
n\ \ge\ \left\lfloor M/b\right\rfloor\frac{b-1}{2}
 \left[H-(b+1)/3-1/2\right]_+ .
$$

Take any growing $b=o(\min(M,1/\epsilon))$ to get the claim. This explains why one pair alone is insufficient to estimate the total price.

## 3 · Simultaneous readout and preservation

The [48A](sumwave-proof.md) input mode is constant over the $M$ active times. All $M-1$ real difference modes supported there are orthogonal to it. Prepare them independently with squeezed momentum and position variance

$$
V_Q=\max\left(\frac12,\frac{A^2}{-2\log(1-\epsilon)}\right),\qquad V_P=1/(4V_Q).
$$

Other than the sum mode use vacuum elsewhere. The sum output depends only on its original input mode and vacuum from the unused port, so 48A's error guarantee holds unaltered. Without any feedback, displacements commute and the unconditional source visibility is the overlap of the full meter alternatives. For equal totals the displacement difference $h$ is in the difference subspace. The overlap is $\exp[-\|h\|^2/(4V_Q)]$ by the Gaussian characteristic. Nonnegativity and the total cap give $\|h\|^2\le2A^2$, proving the required visibility. Each squeezed mode costs $(V_Q+1/(4V_Q)-1)/2$. The sum mode is $O(M)$ at fixed step, so the combined construction attains the leading coefficient. The broad position uncertainty hides the displacement from the lost field, with a large energy cost.

**Failure with an ordinary blank.** If the difference modes start in vacuum the sum distribution is identical, but visibility between the two extreme histories with no correction is $e^{-A^2}$. The lost-port witness also bounds the best correction for neighboring bins by $1/\sqrt{1+A^2}$. With the full output pair available instead, reverse the passive mixer. Read out the sum mode and measure all orthogonal momenta. A position translation adds just a known momentum-dependent phase for each branch. Apply its inverse on the source using the observed momenta and the known history operators, independently of the unknown amplitudes. Equal totals then have identical conditional sum state and corrected phase. This last control assumes coherent access to the source for phase corrections. It is a standard erasure protocol. No information travels backward.
