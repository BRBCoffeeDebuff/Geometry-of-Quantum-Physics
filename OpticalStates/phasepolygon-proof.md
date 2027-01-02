# Positivity on a finite polygon

[Reader](phasepolygon.md) · [Comparison](phasepolygon-protocol.md) · [Tests](phasepolygon-check.md)

## What is assumed about mixtures

Let $V$ be the 24 unit vectors for the actual ideal inputs in [50F](turncut-proof.md), including antipodes. Extend the subprobability law of the classical record by random mixing. Assume equal barycenters give identical extended laws. This imposes preparation noncontextuality for these mixture relations, including the branch flag. It is stronger than observing equal rates at selected settings.

For any event in the record, its probability is then an affine function on the convex hull, since mixtures implement convex combinations. In measure form the law is $\mu+u_x\nu_x+u_y\nu_y$. The two signed measures can be obtained by taking differences at two independent antipodal pairs. They are absolutely continuous with respect to the center law $\mu$, since a zero there forces zeros at every vertex by opposite-pair mixing. Hence the law is $(1+h\cdot u)d\mu$. Only
$$h\in V^\circ=\{h\mid h\cdot v\le1\ \text{for every } v\in V\}$$
is required by positivity. In particular $0\le1+h\cdot v\le2$. The same [conditional nonsignalling assumption](separatecut-proof.md) applies to each classical message. The rest contributes nonnegative probabilities.

## A finite correction

Write $A=\pi/6$ and $\beta=\arctan(2\sqrt3/15)$. The two sets of reference inputs together are at $jA$, and the mixed inputs are at $jA-\beta$, for $j=0,\ldots,11$, by the computed signs of the trine effects. The mixed inputs for each fixed sign and origin sum to zero.

Use the [50F proof](turncut-proof.md) unchanged except for the coverage constant. The relevant quantity is
$$K_V=2-\max_{h\in V^\circ,\,n,m} h\cdot(n+m)$$
where $n,m$ come from different reference hexagons. For fixed $h$ the two closest representatives can always be chosen adjacent. By rotation take them at $0,A$. Their sum has length $2\cos(A/2)$ and angle $A/2$. Since $0<\beta<A/2$, this direction is between the marked normals at $0$ and $A-\beta$. The supporting corner is their tangent intersection, at angle $(A-\beta)/2$ with length $\sec((A-\beta)/2)$. Therefore
$$K_V=2-\frac{2\cos(A/2)\cos(\beta/2)}{\cos((A-\beta)/2)}
=0.05926654577\ldots >0.$$
Strict positivity follows from the positive sine product in the cosine of a difference. For each origin use $\min(1,\kappa_a/K_V)$ as before. This gives $c\le\sum_a(L_a+U_a/K_V)$, with the same ideal $4P$ since $U_a=0$. The [calibrated quantum trial](triadtrial-proof.md) is a separate guarantee and does not apply unchanged to the polygon.

## Simpler drawing and controls

Choose the nearest 15-degree marks for the mixed inputs. Now each bisector is itself a marked normal, so $K_V=2-2\cos(A/2)$. The mixed record score becomes
$$\frac{16-15\cos(A/2)-2\sqrt3\sin(A/2)}{32}=0.01920428542\ldots.$$
In contrast, the twelve reference points on their own permit a corner simultaneously saturating both reference normals. This disables that coverage argument. A nonsingular affine chart change sends centered vectors to $Mv$ and dual coefficients to $M^{-T}h$, preserving every probability and all barycentric equations.

If a classical surface transmits the entire preparation label instead, it can choose the [49T local law](allangles-proof.md) rotated to the labeled phase and realize all the target probabilities. This violates the stated mixture premise maximally for two distinct equal-weight antipodal pairs. If only the measurement statistics matter, that violation is unobservable on the target readouts. Neither this example nor the bound supplies a physical law enforcing the mixture premise.
