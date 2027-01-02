# Ordered rows, fixed detector biases and two calibration settings

[Reader](isolatedport.md) · [Checks](isolatedport-check.md) · [Literature and protocol](isolatedport-protocol.md)

### Premises and conclusion

For each $g\in SU(m)$, $m\ge3$, let $q_i(g)\ge0$ sum to one over $m$ labelled outputs. Assume the same matrix has the same probabilities regardless of implementation. Require **isolation**
$$q_i(kg)=q_i(g)\quad\text{whenever }k\in SU(m),\quad k e_i=e_i.$$
This leaves the selected complex row exactly fixed. No assumption of invariance to its phase, permutation symmetry, continuity or a microscopic state is made.

Then there are $T\ge0$ and $c_i\ge0$ with $\min_i c_i=0$ and $\mathrm{tr}\,T+\sum_i c_i=1$ such that
$$q_i(g)=(gTg^*)_{ii}+c_i.$$
Conversely every such family satisfies the premises. This representation is unique with the indicated convention. For two settings routing the first column to distinct output labels up to phase, let $e$ be the mean probability of a wrong label. If $0\le e\le1/16$, then
$$\boxed{\ \sup_g\|q(g)-(|g_{i1}|^2)_i\|_{\rm TV}\le\sqrt e.\ }$$
The constant is attained. At zero error this recovers the ordinary first-input rule.

### Reduction to the known theorem

Write $x_i=g^*e_i$. Any two settings with the same $x_i$ differ on the left by a matrix fixing $e_i$. Thus $q_i(g)=f_i(x_i)$, initially for a different bounded function on each unit sphere. Fix any frame realized by $g$ and write $b_j(t)=f_j(e^{it}x_j)-f_j(x_j)$. Independent row phases of total zero preserve the determinant. Two opposite phases give $b_i(t)=-b_j(-t)$. A third index shows that all $b_i$ agree for this frame. Applying three phases $t,u,-t-u$ gives additivity. Boundedness forces zero by iteration. Every unit vector occurs in each position. Hence the functions descend to rays. Any ordered orthonormal frame is now allowed by a determinant correction.

Swap two rays in positions $i,j$. The sum rule gives $f_i(x)-f_j(x)=f_i(y)-f_j(y)$ for perpendicular $x,y$. Any two rays have a common perpendicular, so the difference is constant. Choose a pointwise least function $f$ among these translates. Thus $f_i=f+c_i$ with $c_i\ge0$ and some zero. Put $C=\sum c_i$. The nonnegative $f$ has constant frame sum $1-C$. Apply [Gleason's theorem](isolatedport-protocol.md) to $f/(1-C)$ when positive in total weight. At $C=1$ the common part is zero. This gives $T$ and the displayed formula. The differences fix all $c_i$ and polarization fixes $T$. The passage from a common ray function to the Born form is prior work. The ordered and phased setting description accounts for the additional offsets.

### Why two labels matter

Let $a,b$ be the distinct calibration labels and $d=\mathrm{tr}\,T-T_{11}\ge0$. Then
$$e=C+d-(c_a+c_b)/2\ge C/2+d.$$
For $C<1$ take $\rho=T/(1-C)$. Every diagonal measurement on this normalized matrix differs from the ideal pure first input by at most $\sqrt{1-\rho_{11}}$ in total variation. For a direct proof take an eigenvector mixture. The difference of two rank-one projectors has nonzero eigenvalues $\pm\sqrt{1-|\langle u,v\rangle|^2}$ unless they coincide. Summing any subset of the diagonal differences cannot exceed the positive eigenvalue. Convexity followed by concavity of the square root gives the mixed bound.

Combining with arbitrary offsets gives
$$\mathrm{TV}\le C+\sqrt{(1-C)d}\le C+\sqrt{e-C/2}\le\sqrt e.$$
The last inequality uses the tangent bound $\sqrt{e-C/2}\le\sqrt e-C/(4\sqrt e)$ for $0<e\le1/16$. At zero all errors vanish directly. A pure tilted column $(\sqrt{1-e},\sqrt e,0,\ldots)$ with zero offsets reaches the bound in an eigenbasis of its projector minus the ideal one. These linear algebra estimates are applied **after** the representation result.

With only a single calibration at port one, $q_i=(1-C)|g_{i1}|^2+C\,1_{i=1}$ passes for any $C\in[0,1]$. With a third outcome such as a blank **in addition** to the path labels, taking $q_i=|g_{i1}|^4$ leaves a nonnegative blank and passes isolation and all sharp calibrations. With two paths the complement group is trivial. None of the above proves isolation from absence of faster-than-light signalling. In particular different realizations of the same matrix could leave distinguishable histories inside a detector.
