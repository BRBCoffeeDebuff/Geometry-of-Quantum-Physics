# One inaccessible coefficient separates mixture recipes

[Reader](oneslot.md) · [Prior work](oneslot-protocol.md) · [Tests](oneslot-check.md)

## Change one question into an input

Represent the [50L table](zeropair-proof.md) at a fixed aligned input by
$$W=\tfrac18[I+r(ZII+IZI+IIZ)-\tfrac r3(3ZZZ+ZXX+XZX+XXZ)],\qquad r=3/\sqrt{40}.$$
Juxtaposition denotes tensor product. This matrix gives nonnegative probabilities on every real product projector by 50L. It need not be a density matrix. Its first marginal is $(I+rZ)/2$. For a new real input $\tau=(I+zZ+xX)/2$ set
$$D=(I+rZ)^{-1/2},\qquad S(\tau)=2\operatorname{tr}_1[(D\tau D\otimes I)W].$$
The remaining trace is one. All real product probabilities are nonnegative by decomposing the positive input factor into real projectors. They are affine in the new input. This change of variables is mathematical, with no physical postselection assumed.

In full,
$$4 S=I+a(ZI+IZ)+b(ZZ+XX/3)+d(XZ+ZX),$$
$$a=r(1-rz)/(1-r^2),\quad b=-r(z-r)/(1-r^2),\quad d=-rx/(3\sqrt{1-r^2}).$$

## The missing coordinate

Every real completion has form $\rho=S+yYY/4$. Taking the real part of a complex completion retains positivity and the visible probabilities. This deletes every odd-$Y$ string, leaving only $y=\langle YY\rangle$ undetermined. By the [two-reader theorem](statecut-proof.md) a positive completion exists separately for each input. A common channel would require an affine choice of $y$.

For the two $Z$ endpoints the matrix splits into even and odd blocks. In the even block the diagonal entries are $1+b\pm2a$ and the coupling is $b/3-y$. In the odd block both entries are $1-b$ and the coupling is $b/3+y$. Determinants give
$$y(+Z)\le r/[3(1+r)],\qquad
 y(-Z)\le(1-7r/3)/(1-r).$$
Their equal-weight mean is at most $-0.04796235\ldots$.

For input $x=\pm1,z=0$, use $v=(0,1,1,-4x)^T$. Then
$$0\le v^T(4S+yYY)v=(690-192\sqrt{10}-16\sqrt{31})/31+2y.$$
This implies $y>0.1$ for either endpoint. Their mean is positive. Since the two equal mixtures have identical input $I/2$, no affine completion exists. Appending an independent maximally mixed third qubit preserves per-input feasibility. A common channel for all three would give one for two by discarding the spectator, which is impossible.

There is also a check by inverting the transformation. A normalized Choi matrix for a realizing channel, filtered on the reference by $D^{-1}$ on both sides, would be a state with the measured probabilities of $W$. The first marginal assures normalization and the real projector transpose changes nothing. This contradicts [50M](statecut-proof.md).

## Failed first choices

The original $X$ questions transform to $z=r$, $x=\pm\sqrt{1-r^2}$ after filtering. Their average has the same barycenter as a biased mixture of the $Z$ endpoints, but the possible intervals **overlap**. This particular comparison does not detect the failure of a common channel. Moving the intersection to the center makes the intervals disjoint. This is a deterministic search for a mathematical counterexample, with no use of measured data.
