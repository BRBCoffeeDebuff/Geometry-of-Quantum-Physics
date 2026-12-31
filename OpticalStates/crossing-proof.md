# A geometric criterion for an entire two-reader channel

[Reader](crossing.md) · [Screen](crossing-protocol.md) · [Independent checks](crossing-check.md)

## Domain

Given all sign probabilities for one unknown real-plane qubit input $u=(z,x)$ in the unit disk and two local output qubits with trusted $Z,X$ circles, assume nonnegativity, normalization, consistent marginals, reversal of answers under a half turn and affine dependence separately on the input and each planar question. The visible Pauli coefficients are then affine in $u$. Let $S(u)$ be one quarter the sum of these coefficients times the nine strings from $\{I,X,Z\}^2$, including identity.

Define an interval for each unit input $v$,
$$J_v=\{y\in[-1,1]\mid 4S(v)+yY\otimes Y\succeq0\}.$$
It is closed and convex. A real completion has only this coefficient left, since any Pauli string with one $Y$ is imaginary. Taking real parts preserves every measured probability and positivity. [Calderón's theorem](statecut-proof.md) ensures a nonempty interval for each individually positive planar table. In applications an empty interval immediately rejects a state model.

## The theorem

For every four distinct rim points $a,b,c,d$ in cyclic order, write their crossing as
$$x=(1-s)a+sc=(1-t)b+td.$$
There exists a single quantum channel for all preparations and both sets of dials **if and only if**
$$((1-s)J_a+sJ_c)\cap((1-t)J_b+tJ_d)\ne\varnothing$$
at all such crossings. Interval arithmetic here means taking all corresponding convex combinations of endpoint choices.

**Necessity.** A quantum channel is affine on the input. Take its real output part. Its $YY$ coefficient is one affine function $f$ on the disk. Both interpolations must contain $f(x)$.

**Four at a time.** For any unit $v$ the constraint $f(v)=p+qv_z+rv_x\in J_v$ defines a closed convex slab of coefficient triples $(p,q,r)$. Any three distinct rim points admit arbitrary assigned values since they are noncollinear. Four chosen values come from one plane exactly when the two interpolated values at the crossing agree. Indeed the first three determine a plane and the single affine dependence among the four vertices is the chord equation, with all coefficients nonzero. Overlapping interpolated intervals therefore mean exactly that the four slabs intersect.

**All phases.** By Helly's theorem in three dimensions every finite subfamily of slabs intersects if every four do. Fix any three distinct anchors. Their slab intersection is compact, being the inverse image of a compact box under an invertible linear evaluation map. The finite intersection property inside this compact set supplies a single $f$ on the entire circle. No regularity of individually chosen completions is needed.

**From the plane to a channel.** Set $\rho(u)=S(u)+f(u)YY/4$. It is real, affine, trace one and positive at the rim, hence positive inside by convexity. The [real bilinear factorization](phasecompletion-proof.md) with output dimension four gives a trace-preserving quantum channel. This is the step that turns a mixture constraint into a physical realization within the assumed qubit model.

## Exact tolerance in interval coordinates

For two closed intervals write $\operatorname{gap}$ for zero if they meet and their nearest endpoint distance otherwise. Then
$$\inf_{f\ \mathrm{affine}}\ \sup_{|v|=1}\operatorname{dist}(f(v),J_v)
=\tfrac12\sup_{\rm crossings}\operatorname{gap}((1-s)J_a+sJ_c,(1-t)J_b+tJ_d).$$
Enlarge each rim interval by $\epsilon$ at both ends, without clipping. Each interpolated interval expands by exactly $\epsilon$. All crossings pass precisely when twice that enlargement covers every gap. Apply the preceding slab argument to obtain the equality and attainment. This number measures how much the allowed **unmeasured coefficient intervals** must expand to admit an affine function. It is neither an operational distance between channels nor a universal calibration tolerance.

## What four points mean

Four points can certify that the full table cannot come from a channel. Passing a particular four-point test cannot certify the continuum. On a finite polygon the same formula tests the affine assignment on that polygon. Positivity on the rest of the disk is an additional requirement for the channel construction. An empty crossing on a measured quadruple is informative only after propagating experimental uncertainty to compatible intervals. Without the assumed response laws, interpolation from two axes per reader is itself an untested extrapolation.
