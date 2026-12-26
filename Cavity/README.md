# Can shared phase explain the factor of four in a cavity?

Research note 09 · 26 December 2026 · [Operational phase test](../PhaseReference/README.md) · [Earlier literature review](../PRIOR_ART.md)

**Result.** A shared continuous phase action on the time-shifted pair of maps would freeze the standing wave. More fundamentally, the displayed maps miss an open set of their target. Their ordinary relative degree cannot give a nonzero photon count. A separate obstruction inside the cavity applies even before folding the maps. It gives a quantitative lower bound on the uniform error of a smooth single-map representation.

These are deductions about [A. F. Rañada, arXiv:quant-ph/0303033v1](https://arxiv.org/pdf/quant-ph/0303033), using the equations as printed there. I could verify the [journal record](https://doi.org/10.1016/S0375-9601(03)00443-2) but could not compare the publisher's full text line by line. The conclusions apply to the equations specified here. The physical Maxwell modes themselves are ordinary solutions. The issue is how they are represented.

## 1. The proposed extension

Equation (35) expresses the mode energy as $U=(d/4)\hbar\omega$. The paper asks why the integer $d$ would have to be divisible by four. For an explanation of the first nonzero excitation we would require both $4\mid d$ and the existence of a physical mode with $d=4$. Zero alone would satisfy divisibility vacuously.

[Note 06](../IndependentSources/README.md) identifies two local quarter-turn generators on a selected tensor-product subspace. The two cavity scalars label one field and its dual. There is no given tensor-product identification. To test the proposed connection, take the operational meaning of a phase rotation to be that a time shift acts on the current phase data by a single group action. This is an **added hypothesis** about what variables suffice to track the oscillation.

Let the period be $\tau=2\pi/\omega$. At fixed position $\mathbf x$, the lifted pair actually used in (27) is

$$
Z_{\mathbf x}(t)=(\phi'(\mathbf x,t),\theta'(\mathbf x,t+\tau/4)).
$$

**Phase hypothesis.** There is a circle action $R$ on the pair of target spheres such that $Z_{\mathbf x}(t+s)=R_{\omega s} Z_{\mathbf x}(t)$ for all $s,t$. A shared complex rotation would be a special case. The existence of an action is unchanged under a fixed invertible relabeling of the pair.

**Counterargument.** In [equations (23) and (27)](https://arxiv.org/pdf/quant-ph/0303033#page=10) both angular coordinates are independent of time. Both radial coordinates depend only on $\cos\omega t$. Consequently $Z_{\mathbf x}(t)=Z_{\mathbf x}(-t)$, even before folding. The proposed action would imply

$$
Z_{\mathbf x}(2t)=R_{\omega t}Z_{\mathbf x}(t)
                 =R_{\omega t}Z_{\mathbf x}(-t)=Z_{\mathbf x}(0).
$$

The orbit is constant. Applied at every point this contradicts (24) for a nonzero standing mode. Even allowing a separate autonomous action at each position does not help. The two shifted labels have lost the distinction between the rising and falling parts of an oscillation. Adding their time derivatives would be a different phase space. Ordinary common time translation of the whole solution is already allowed and provides no degree selection.

## 2. Does the proposed nonzero degree exist?

### The range of the first coordinate

Equation (5) gives $p=1/(1+|\phi|^2)$, so $0\le p\le1$. The first line of (23) reads

$$
P=\frac{1+(p(\mathbf x,0)-1/2)\cos\omega t}{2},
\qquad \frac14\le P\le\frac34.
$$

By the inverse relation in (5), $|\phi'|=\sqrt{(1-P)/P}$. Reflection identifies $z$ with $1/\bar z$. Its disk representative has modulus $\min(|z|,1/|z|)$. Hence the first folded coordinate has modulus at least $1/\sqrt{3}$ throughout the cell. No choice of the arguments of the scalars can fill the missing central disk.

The underlying cells in (28)–(32) are $X=C\times[0,\tau/4]$ and $Y=D^2\times D^2$, where $C=[0,\pi]^3$. Both are topological four-balls. For any continuous $\chi$ as displayed, there are two cases.

- If $\chi(\partial X)\subseteq\partial Y$, collapse each boundary to a point. The induced map $S^4\to S^4$ misses an interior point of the original target, so its degree, equivalently the relative degree, is **zero**.
- Otherwise $\chi$ does not define this map of pairs. Ordinary relative degree is **undefined**. For example, at $t=0$ the first coordinate is interior wherever $p(\mathbf x,0)\ne1/2$ and the second is interior wherever $v(\mathbf x,\tau/4)>0$. A time reflection fixing the face need not put its image on the target boundary.

This range problem survives restricting the maps to any subclass, including a subclass satisfying duality. If a change of variables makes the map discontinuous, ordinary topological degree also loses its premise.

**A second check independent of the radial normalization.** At $t=\tau/4$ both folded coordinates have radius one. If the first angular direction is independent of time, that slice supplies a continuous unit direction $\alpha(\mathbf x)$ everywhere. Write the first folded coordinate as $r(\mathbf x,t)\alpha(\mathbf x)$. The homotopy $r\mapsto(1-u)r+u$, $0\le u\le1$, preserves any boundary-to-boundary condition and ends in $\partial Y$. The relative degree again vanishes. This only requires one globally extendible angular direction.

**Orbifold qualification.** A different notion of degree would need its own hypotheses and proof of the integral identity in (32). Both quotients have reflection mirrors. [Pasquotto and Rot, §2, §3 and example 5.1](https://arxiv.org/pdf/1907.02411) explain the role of orientability, codimension-one strata and surjectivity. In particular a value-independent degree computed by counting regular preimages would also have to vanish at a regular value in the omitted open set. The range argument alone does not say that the integral of a four-form on this cell must vanish when the boundary condition fails.

### An explicit check on the integral

Take the dimensionless time variable $w=\omega t$. Use the following folded-cell data with $0<a<1/2$ and $0<h<b<1-h$.

$$
P=(1+a\sin x\sin y\sin z\cos w)/2,\quad S=\cos x,
$$

$$
V_{\rm Ad}=(1+(b+h\cos z)\cos w)/2,\quad U=\cos y.
$$

They extend by the reflection and time rules of (23), (27). Here $p_0=1/2+a\sin x\sin y\sin z$ and $v_{\tau/4}=b+h\cos z$ are in the required range. Both selected representatives are in the disks on the quarter cell. In the normalization of (5)–(6),

$$
\left|4\int_X dP\wedge dS\wedge dV_{\rm Ad}\wedge dU\right|
=\frac{ah\pi^3}{8}.
$$

The determinant up to sign is $a\sin^2x\sin^2y\,(b\cos z+h)\sin w\cos w$. Taking $a=h=1/4$ and $b=1/2$ gives $\pi^3/128$. These maps check only the implication from symmetry and normalization to integrality. They do **not** impose the Maxwell duality condition (2) and therefore cannot serve as a physical counterexample. The next two arguments use the actual Maxwell modes.

## 3. An independent regularity test at a cube edge

Suppose the lifted $\phi'$ is continuously differentiable up to the walls. By (18) it has modulus one on each wall, so $P=1/2$ there. At the intersection of two walls, the derivative of $P$ vanishes on both tangent planes, which together span three-space. Thus $\nabla P=0$. The argument $S$ has a regular local branch there because $\phi'$ is finite and nonzero. Equation (24) forces $\mathbf B=\nabla P\times\nabla S=0$ at every edge, also by a limit from the interior.

But the actual separated mode (9) at time zero has

$$
B_i\big|_{t=x_j=x_k=0}=\omega A e_{2i}\sin(k_i x_i)
$$

on the edge parallel to axis $i$ with the other coordinates zero. Some $k_i e_{2i}$ must be nonzero for a nonzero magnetic mode. Thus the smooth reflection prescription cannot realize that mode.

Regularity matters. On a transverse plane the map $(r,\varphi)\mapsto(r/\sqrt2)(\cos2\varphi,\sin2\varphi)$ obeys the two reflections with the same target reflection and has area Jacobian one off the origin. It is continuous but not differentiable at the origin. It illustrates the loophole in this edge argument and is not a cavity solution.

## 4. An interior obstruction with a uniform error bound

This argument is independent of the primed variables, mirrors and degree in (32). It tests the **original** condition (1), which represents the dual field $G=\star F$ as the pullback of a sphere area form by a single scalar $\theta$. Work in the paper's natural units. Any fixed nonzero multiplier of the area form can be absorbed into the form. The result uses a full neighborhood of a time-symmetric instant, available in the original periodic spacetime. It would not follow from a one-sided quarter period alone.

### Lemma on a three-dimensional ball

Let $B$ be a closed three-ball in three Euclidean coordinates with volume form $\nu$. For a two-form $H$ write $\iota_X\nu=H$ to identify its three coefficients with a vector $X$. Suppose $X$ is continuous and nonzero on the bounding sphere $\Sigma$ and $X/\|X\|$ has nonzero degree there.

Let $\theta:B\to S^2$ be continuous and $C^1$ near $\Sigma$, and let $\iota_Y\nu=\theta^*\sigma$ there for an area form $\sigma$. Then

$$
\sup_{\Sigma}\|X-Y\|\ \ge\ \min_{\Sigma}\|X\|.
$$

**Proof.** A strictly smaller error would keep the straight-line interpolation between $X$ and $Y$ nonzero on $\Sigma$. Their unit directions would have the same nonzero degree.

Where $Y$ is nonzero, $D\theta$ has rank two and kernel spanned by $Y$. Restricting $D\theta$ to $Y^\perp$ therefore identifies that plane with the tangent plane to the target sphere at $\theta$. Since $\theta$ extends over the ball, the pullback tangent bundle over the ball is trivial. A nonvanishing section on the boundary pulls back through the plane isomorphism to a continuous unit vector $v$ perpendicular to $n=Y/\|Y\|$.

Now $\cos(\pi u)n+\sin(\pi u)v$ for $0\le u\le1$ deforms $n$ into $-n$. The antipodal map on $S^2$ has degree $-1$, so $\deg n=-\deg n$ and $\deg n=0$. This contradicts the first paragraph. The lemma requires neither a global angular coordinate nor a regular derivative at the central zero.

For an exact representation, even deleting just the central point does not help if the map remains smooth around the enclosing sphere and the original two-form is smooth and closed across the ball. Stokes' theorem gives $\int_\Sigma\theta^*\sigma=\int_\Sigma H=0$. Then the map on $\Sigma$ has degree zero, hence extends continuously over a ball up to a choice of filling. This restores the same trivialization on $\Sigma$. This extra argument concerns equality, not the approximate case.

### Apply the lemma to a standing mode

Take a nonzero single separated mode of [equation (9)](https://arxiv.org/pdf/quant-ph/0303033#page=6). Let $k_\ell$ be nonnegative integer mode indices, $\omega=\|\mathbf k\|$, and $\mathbf e_1,\mathbf e_2,\mathbf k/\omega$ an orthonormal frame with the electromagnetic sign convention of (8)–(9). For cyclic $(i,j,k)$, its components are

$$
E_i=\omega A e_{1i}\sin(\omega t)\cos(k_i x_i)\sin(k_j x_j)\sin(k_k x_k),
$$

$$
B_i=\omega A e_{2i}\cos(\omega t)\sin(k_i x_i)\cos(k_j x_j)\cos(k_k x_k).
$$

Choose $i$ with $e_{1i},\, k_j e_{2j},\, k_k e_{2k}$ all nonzero. Such a choice exists. Since $\mathbf k\cdot\mathbf e_2=0$ and the mode has a magnetic field, at least two products $k_\ell e_{2\ell}$ are nonzero. If exactly two are nonzero, choose the remaining $i$. The two nonzero terms cancel in the dot product, so $e_{2j}k_k-e_{2k}k_j\ne0$ and the cross product gives $e_{1i}\ne0$. If all three are nonzero, any nonzero component of $\mathbf e_1$ suffices.

Fix an interior $x_i$ with $\cos(k_i x_i)\ne0$. On the three-dimensional slice with coordinates $(t,x_j,x_k)$ take $\nu=dt\wedge dx_j\wedge dx_k$. By (6)–(7), the restricted dual two-form corresponds to

$$
X=(-E_i,B_k,-B_j).
$$

The three coordinates include time. The Euclidean norm below is a norm of these numerical coefficients in this chosen frame with $c=1$. No Lorentz-invariant detector error is asserted.

Define

$$
w=(\omega t-\pi,\ k_j x_j-\pi/2,\ k_k x_k-\pi/2),
\qquad a=(|e_{1i}|,|e_{2k}|,|e_{2j}|),\qquad s=\sum_{\ell=1}^3 a_\ell^2.
$$

On $|w_\ell|<\pi/2$, put $y_\ell=a_\ell\tan w_\ell$. These variables parameterize points while the components of $X$ remain in the original coordinates. Direct substitution gives

$$
X=\omega A\cos(k_i x_i)\left(\prod_\ell\cos w_\ell\right)D y,
$$

where $D$ is diagonal with entries $\pm1$. The center is an isolated nondegenerate zero on the slice. On the surface $\Sigma$ defined by $\sum y_\ell^2=s/2$ the direction is a fixed orthogonal transformation of $y/\|y\|$, of degree $+1$ or $-1$. This entire sphere and the ball it encloses lie strictly inside the spacetime cell of the original periodic mode.

On $\Sigma$ the three positive numbers $a_\ell^2+y_\ell^2$ sum to $3s/2$. The arithmetic-geometric mean inequality gives

$$
\prod_\ell \cos w_\ell
=\frac{\prod_\ell a_\ell}{\sqrt{\prod_\ell(a_\ell^2+y_\ell^2)}}
\ge \left(\frac2s\right)^{3/2}\prod_\ell a_\ell.
$$

For any candidate single $C^1$ sphere map on the full mode domain, let $Y$ be the corresponding triple of coefficients of its pullback on these slices. The lemma and $\|y\|=\sqrt{s/2}$ give a lower bound on each sphere. Taking the supremum over interior slices, where $|\cos(k_i x_i)|$ can approach one, yields

$$
\boxed{\displaystyle
\sup_{\mathbf x,t}\|X-Y\|_2\ \ge\
\omega |A|\,\frac{2a_1a_2a_3}{a_1^2+a_2^2+a_3^2}>0.}
$$

**Example.** For $\mathbf k=(1,1,1)$ take $\mathbf e_2=(1,-1,0)/\sqrt2$ and $\mathbf e_1=(-1,-1,2)/\sqrt6$. Use $i=3$. Then $a=(2/\sqrt6,1/\sqrt2,1/\sqrt2)$ and $s=5/3$. The lower bound is $(\sqrt6/5)\omega|A|$, about $0.490\,\omega|A|$. This is a worst-point error relative to the mode's amplitude scale. It is neither a percentage error in energy nor a bound on mean-square error. No optimality is claimed.

In particular a smooth scalar satisfying (1) cannot exactly reproduce the dual of any such nonzero mode. This precedes the construction of the primed pair. It holds without any additional phase assumption. It leaves open superpositions in degenerate eigenspaces, sums of several pullbacks, fields specified only patchwise, singular sets crossing the test surface, and weaker notions of approximation. Each would require its own argument for quantization.

## 5. How much appears to be new?

| Part | Closest prior work | Assessment |
|---|---|---|
| Degree and the open factor of four | [Rañada (2003), (23)–(35)](https://arxiv.org/pdf/quant-ph/0303033) and [Arrayás, Trueba & Rañada (2012), (11)](https://inspirehep.net/files/940ede489620d03fc03c0350db0430c7#page=5) | The question and proposed expression are already explicit |
| Missing target values, homotopy and mirrors | [Hatcher, §2.2](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=143) and [Pasquotto & Rot, example 5.1](https://arxiv.org/pdf/1907.02411#page=13) | Standard topological facts. I found no direct application to the printed radial range or the time face of this cavity |
| Regularity of potentials | [Graham & Henyey (2000)](https://doi.org/10.1063/1.870331) on generic zeros and [Chern et al. (2017), §4.2](https://doi.org/10.1145/3072959.3073591) on spherical Clebsch maps | The general obstruction is known. A regular patch of constant rank is a different setting, as in [Gralla & Jacobson, §3.2.6](https://arxiv.org/pdf/1401.6159#page=6) |
| Perpendicular frames and robustness of zeros | [Burby & Qin (2012), §§III–IV](https://arxiv.org/pdf/1312.3975#page=8) and [Chazal, Skraba & Patel (2012)](https://doi.org/10.1016/j.aml.2012.01.046) | General geometric and perturbation arguments have precedent |
| The edge contradiction, mixed time-space slice and explicit uniform bound for each separated mode | Equations (1), (6)–(9), (18), (23)–(24) tested above | No matching derivation located. The quantitative application in §4 is the strongest candidate for independent review |

The targeted search covered English and Spanish references to the cavity proposal, later summaries, mirror quotients, phase actions, electromagnetic knots, Euler potentials, spherical Clebsch maps, isolated zeros and uniform approximation. It cannot establish worldwide priority. None of the arguments derives the photon spectrum or a value for $\hbar$.

[Exact algebra checks](../checks_phase_cavity.py) verify the determinant, the example's Maxwell fields, the slice identity and the bound's coefficient. They do not replace the topological proof.
