# 27N · Proof for four equally spaced quadratures

[Reader first](four.md) · [Originality screen](four-protocol.md) · [Calibration and data](four-test.md)

## Assumptions

After an earlier tag, let the oscillator have any random vector $z\in\mathbb R^2$ in vacuum RMS units. After preparation, choose $j$ uniformly and independently among $0,1,2,3$. An ideal reading is $X_j=z\cdot v(j\pi/4)$, where $v(t)=(\cos t,\sin t)$. This includes arbitrary earlier dynamics, orientation, amplitude, tag back-action, latent classical mixtures and arbitrarily heavy tails. The four potential responses must be projections of the **same** vector. The experiment observes only the selected one. No assumption of four simultaneous measurements is made. Opposite choices agree under absolute value.

## The identity that determines the slopes

Write the sorted absolute readings in units of $s=1.5$ as $a\le b\le c\le d$. Let $k=\sqrt2-1$. By reflection and rotation through multiples of $\pi/4$, take $z/s=(u,v)$ with $0\le v\le ku$. Then

$$
a=v,\qquad b=(u-v)/\sqrt2,\qquad c=(u+v)/\sqrt2,\qquad d=u.
$$

This includes sector edges and ties. Substitution gives

$$
a+b=k(c+d),\qquad c\ge d/\sqrt2 .
$$

The letter $v$ in this sector is a coordinate. Define $f(r)=\max(0,\min(r,\sqrt2-k r))$ on $r\ge0$ and $h(x)=f(|x|/s)$. Its sole peak is one at $r=1$. The descending line reaches zero at $D=2+\sqrt2$.

If $d\le D$, take the ascending bound for the two shorter lengths and the descending bound for the other two. Their sum satisfies

$$
\sum_{j=0}^3 h(X_j)\le a+b+2\sqrt2-k(c+d)=2\sqrt2 .
$$

If $d>D$, that last score vanishes and $c>D/\sqrt2=1+\sqrt2$, so $f(c)\le k$. The sum is at most $2+k<2\sqrt2$. This separate case is necessary because the descending line has become negative. Equality in the first case holds whenever $b\le1\le c$ and $d\le D$, for example for length $2s$ at angle $\pi/8$. Thus the sharp ideal mean is $1/\sqrt2$. The proof is pointwise and survives arbitrary mixtures. No uniqueness of the extremal arrow or optimality over other score shapes is asserted.

## Arbitrarily long arrows under small angular errors

Permit each axis to move by at most $\alpha=0.001$ radians and then each signed reading by at most $\epsilon=0.01$. Treat rotations and errors as adverse, even if correlated with $z$. Conditional on $z$, potential errors for different setting choices can be coupled arbitrarily. The result holds for every such tuple under uniform independent choice. Let $R=|z|$ and

$$
R_*=\frac{sD+\epsilon}{\sin(\pi/4-\alpha)} .
$$

For $R\le R_*$, each projection changes by at most $\epsilon+R_*\alpha$, using the chord bound. As $h$ has Lipschitz constant $1/s$, the new mean is at most

$$
C=\frac1{\sqrt2}+\frac{\epsilon+R_*\alpha}{s}=0.7186161482\ldots .
$$

For $R>R_*$ at most two scores are positive. Otherwise three axes include a nominally orthogonal pair. As unoriented lines that pair is still separated by at least $\pi/2-2\alpha$. At least one of the two lies at line angle at least $\pi/4-\alpha$ from the line perpendicular to $z$, by the triangle inequality for angular distances modulo $\pi$. Its absolute projection is at least $R\sin(\pi/4-\alpha)>sD+\epsilon$, so its score must vanish. The large-radius mean is thus at most $1/2$. This proves the conservative ceiling without a hidden power cap. A common phase rotation by itself does not affect the ideal inequality.

## Standard prediction and a separate calculation

For pure loss from a single excitation, the normalized quadrature density is $p_\eta(x)=(1-\eta+\eta x^2)\varphi(x)$, with $\varphi$ the standard normal. [Derivation](shadow-proof.md#statements-and-domains). Put $H(r)=E_{p_\eta}[(|X|-r)_+]$, given by the [truncated Gaussian moments](three-proof.md#quantum-mean-and-verification-of-the-small-excess). Expanding at the two slope changes gives

$$
Q(\eta)=\frac{H(0)-(1+k)H(s)+kH(sD)}s .
$$

It is affine in survival. $Q(0.95)=0.7499792618\ldots$, 0.04287248 above the ideal ceiling. The numerical script integrates the wavefunction densities against the score directly as a separate check. The quantum comparison has one specified state mixture, a measured survival and the quadrature rule. There are no fitted parameters in either prediction. The geometric bound uses two real coordinates with a completely free distribution and the assumption of linear readout. It delivers a restriction, not a generative account of that state.

## How the search avoided a hidden radius cutoff

For any finite knots including zero and constant tail, the mean score is affine on each polygon cut out by the lines where a signed projection reaches a positive or negative knot. Every cell closure contains a vertex and has no full straight line, since at least two independent projections have fixed sign inside the cell. Its recession rays cannot increase the bounded affine function. Consequently the maximum is attained at an intersection of two nonparallel knot lines. Equivalently, a pointed polyhedron is the sum of the convex hull of its vertices and the cone of its recession rays. This argument handles unbounded cells, boundary ties and all simultaneous crossings.

For fixed knots, the mean at each intersection and the ideal quantum mean are linear in the unknown knot values. The [design script](four_design.py) maximizes their guaranteed difference by linear programming with scores between zero and one. The solver uses rounded duplicate constraints and finite feasibility tolerance, so values in the [search table](four-search.csv) are numerical diagnostics. The held-out test uses a [simplification](four-choice.md) with the analytic proof above. In particular the proof is independent of optimizer accuracy.
