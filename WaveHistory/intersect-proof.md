# 27Q · Recovering a coordinate law with unknown mixture weights

[Reader first](intersect.md) · [Search](intersect-protocol.md) · [Finite certificate](intersect-test.md)

## Precise premises

Write $P_f$ for the law of the record on the **ray** of any nonzero complex wavefunction $f\in L^2(\mathbb R)$. Inputs in sums below retain their actual vector coefficients, and only the resulting preparation is normalized. All outputs live on a common space containing the line and possibly failure labels. Keep the global [metric inequality of 27P](narrow-proof.md#domain-and-claim),

$$
\mathcal A(P_f,P_h)\ge\frac{|\langle f,h\rangle|}{\|f\|\|h\|},
$$

where $\mathcal A$ is the affinity, the integral of the product of the square roots of the two probability densities relative to any common dominating measure. This implies continuity in total variation, because $\|P-Q\|_{\rm TV}\le\sqrt{1-\mathcal A(P,Q)^2}$ by Cauchy–Schwarz. Distance bounds are assumed, with no measurement operators or state update.

Calibrate just $g_y(x)=(2\pi)^{-1/4}e^{-(x-y)^2/4}$ for all $y$ at this one width. The records on these inputs have densities $g_y^2$. Take $\mathcal C$ to consist of finite positive sums of these **amplitudes**. Assume for every independent $u,v\in\mathcal C$ the existence of some $p,w\in[0,1]$ satisfying

$$
pP_u+(1-p)P_v=(1-w)P_{u+v}+wP_{u-v}. \tag{1}
$$

One pair of scalar weights must work for every measurable event, including missed readings and tails. We do not require that either ingredient occurs with a particular probability or even a positive one. The equality must hold for each required choice of coefficients of $u,v$, not just their normalized rays.

**Claim.** These premises force $P_f(dx)=|f(x)|^2 dx/\|f\|^2$ for every nonzero $f$. For independent $u,v$ in (1) the weights are then uniquely

$$
p=\frac{\|u\|^2}{\|u\|^2+\|v\|^2},\qquad
w=\frac{\|u-v\|^2}{2(\|u\|^2+\|v\|^2)}.
$$

The argument works on a separable space. A countable dense set of centers and positive rational coefficients suffices by continuity and compactness of the weight square. This is an exact conditional theorem. It does not assert a uniform error bound on that infinite family.

## 1. The positive sums cost no new calibration laws

Suppose the squared response holds for two unit positive rays $a,b$. Their input angle equals the angle of the square roots of their two readout laws, since $\langle a,b\rangle\ge0$. Any normalized positive combination lies on the shorter spherical arc from $a$ to $b$. Its input angles to the endpoints add to the original angle. Map the three outputs to square roots using a common dominating measure. Neither of the two subangles can increase, yet their sum must be at least the endpoint angle by the triangle inequality. Both are unchanged. The unit sphere has a unique shortest arc between these nonantipodal endpoints. The middle square root must therefore be the same normalized positive combination, with no extra singular mass. Induction from the translates proves the result on $\mathcal C$. This is the usual equality argument for a nonexpanding map on a geodesic.

## 2. A single comparison confines the difference to three functions

Put $s=u+v$ and $f=u-v$. The three ordinary functions $u^2,uv,v^2$ are linearly independent. Otherwise a nonzero polynomial of degree at most two would vanish almost everywhere on the range of $u/v$. This ratio is continuous, positive and nonconstant so its range contains a real interval. In particular $P_s$ cannot lie on the line through $P_u,P_v$ since it contains a nonzero cross term. Equation (1) therefore has $w>0$. It forces $P_f$ to have a density belonging to

$$
\operatorname{span}\{u^2,uv,v^2\}
=\operatorname{span}\{f^2,fs,s^2\}.
$$

This conclusion follows from equality of **whole laws**. Assigning separate mixture probabilities on each bin would lose it. A single segment comparison by itself is ambiguous. For instance at $w=1$ any convex combination of $P_u,P_v$ satisfies that comparison for the unknown response. This is an algebraic ambiguity of one test, without a claim that every candidate extends to a global nonexpanding detector.

## 3. Moving a shared background makes the intersection one-dimensional

First take a nonzero signed real finite sum $f=u_0-v_0$ of translates, with each group of coefficients positive. If one group is empty the answer is already known. Real Gaussian translates at distinct centers are independent, so after combining duplicate centers the two groups are independent.

Use comparison (1) twice. First use $u_0,v_0$. Then use $u_0+g_z,v_0+g_z$. Both have the identical signed difference $f$. Denote $s=u_0+v_0$. If $D$ is the unknown density, it lies both in the preceding span and in

$$
\operatorname{span}\{f^2,\ f(s+2g_z),\ (s+2g_z)^2\}.
$$

Every product $g_i g_j$ is a positive constant times $e^{-x^2/2}e^{(i+j)x/2}$, where $i,j$ denote **centers**. Distinct center sums give independent functions, as follows by dividing out the common Gaussian and using independence of distinct real exponentials. Choose $z$ sufficiently far to the right that all new center sums $z+i$ exceed every old sum, and $2z$ exceeds those. Such a choice is always possible for a finite list.

In the second span the coefficient of $e^{-x^2/2}e^{zx}$ can vanish only if the coefficient of $(s+2g_z)^2$ vanishes. It must vanish since $D$ is also in the old span. Next the terms from $fg_z$ force the coefficient of $f(s+2g_z)$ to vanish since $f\ne0$. Thus $D$ is a multiple of $f^2$. Normalization supplies exactly $1/\|f\|^2$. No weight value was used. For the example with centers $\pm0.56$ the choice $z=4$ has the required separations. Separating the center sums is sufficient. Accidental overlaps need their own check.

## 4. Real completion and the complex law

The signed real span is dense in the real $L^2$ space. Indeed a real vector orthogonal to every translate has convolution with $g_0$ identically zero. Fourier transformation and the nowhere-zero Gaussian transform force that vector to vanish. Continuity of the laws in total variation and of normalized squares in $L^1$ gives the result on the real space.

In particular **every** narrow real Gaussian's law is now fixed mathematically, even though only one width was calibrated. Apply [the approximate identity argument](narrow-proof.md#narrow-widths-suffice) to compare any complex input with these real rays. The square root of the absolutely continuous part of its output must dominate its pointwise modulus almost everywhere. Normalization again gives equality, excluding all additional outcomes on the ideal premises. This is the place where the result uses the full continuous coordinate family.

## 5. The weights and the converse

Substitute the known four densities in (1). Equality of coefficients of $uv$ gives $(1-w)/\|u+v\|^2=w/\|u-v\|^2$. Matching the coefficients of the squares then gives $p$ as displayed in the claim. Positivity and independence give strict interior probabilities. Conversely the ordinary coordinate law obeys (1) with these weights by the parallelogram identity. It obeys the metric bound by the triangle inequality and has the prescribed calibration.

The weight inference is limited to this family of preparations. In particular no general distribution for unknown inputs in other apparatuses was inferred. The continuous coordinate meter was calibrated on its own family and the input Hilbert structure was supplied. We have not derived that structure from a physical minimum over light histories.

## Operational meaning of (1)

One possible implementation starts with a two-level label and the wave, in a common pure state proportional to $|0\rangle u+|1\rangle v$. Two readout bases for the label are the original one and its balanced sum/difference. Require that conditional **rays** on the other side are respectively $u,v$ or $u+v,u-v$, that directly prepared and conditional rays have identical local response, and that the unconditional readings are unchanged by the distant basis. Then total probability gives (1), with the two marginal tag frequencies unknown. This explanation assumes that the prescribed joint preparations and steering of rays actually exist. It does not use a rule for those tag frequencies. No-signalling alone cannot supply the conditional rays, the complete source description or their equivalence to direct preparations.

[Cavendish's preprint and other comparisons](intersect-protocol.md#screen-before-derivation) address general quantum effects with different assumptions. Here the restricted mixture requirement together with a calibrated family and a global distinguishability principle determines one readout. A classical mixture with an extra preparation label can violate the required identifications. Testing operational equivalence only on the same coordinate histogram whose response one wishes to infer risks circularity. Independent steering and state controls are essential for an experimental claim.
