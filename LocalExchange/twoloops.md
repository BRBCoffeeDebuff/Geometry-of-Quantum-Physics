# 68S · Six transmissions predict the light from reversing two loops

[Index](README.md) · [Prior work and test design](twoloops-protocol.md) · [Program](twoloops.py) · [Data](twoloops-data.csv) · [Axes](twoloops-axes.csv) · [Controls](twoloops-controls.csv) · [Grid](twoloops-grid.csv) · [Trials](twoloops-trials.csv) · [Replay](README.md#replay)

**Six power readings predict a seventh, coherent reading under explicit assumptions.** Take four filters A, B, C and D. In one arm of an interferometer follow A → C → B → A and then A → D → B → A. In the other, perform the same two loops in reverse order, keeping their individual directions. Combine both arms at a balanced splitter with equal path phases. How much of the launched light comes out where identical waves cancel?

Say every pair passes half the light in every admitted direction. Either order by itself passes one part in 64. If all the turns at A were ordinary phase shifts they would add in either order and the difference port would be dark. The geometry of projections predicts **one part in 256** there, a quarter of the surviving light. The turn inside A can be a rotation of several components. Two rotations about different axes can depend on order.

![Tilting C toward D removes the signal. The largest fraction of survivors and the largest amount of launched power occur at different settings](twoloops.png)

This is a statement about settings in a wave model. Four perpendicular settings here need more modes than the two of a single polarization qubit. No extra spatial dimension or unusual number system is required. A four-component complex wave suffices. Ordinary linear optics gives the same prediction as quantum mechanics for the specified propagation and readout.

## From recorded transmissions to a prediction

Let $P_i$ be orthogonal projectors of rank $r$ in finite dimension $2r$. Suppose
$$
 P_iP_jP_i=c_{ij}P_i .
$$
This means equal transmission from every admitted direction. Uniform illumination of the first subspace gives $c_{ij}=\operatorname{tr}(P_iP_j)/r$. One can check the assumption in exact arithmetic by verifying that the total return through j then i equals $c_{ij}^2$. The [excess over that value](backfilter.md) is a variance. A biased source can [defeat that check](biasedbeam.md).

Make the symmetric four by four matrix $G$ with entries $g_{ij}=2c_{ij}-1$ and ones on the diagonal. The prediction as a fraction of power launched from A is
$$
 \boxed{p_-=\frac{(1-g_{AB}^2)\det G}{256}} .
$$
There is no fitted phase. The formula applies to **every** input in A. The determinant is the squared volume spanned by four unit vectors with the given dot products. Dependence forces zero and four perpendicular directions attain the absolute maximum. Orthogonality here means $g=0$, or transmission $1/2$. Perpendicular *subspaces* would instead block transmission.

For ordinary recorded runs a simple procedure works for all schedules. Starting with a known sign at i, draw the next sign at j with probability $(1+st g_{ij})/2$ of getting $t$ given $s$. Forget the previous settings. This follows from the scalar compressions below, also for complementary outputs. It remains true with adaptive choices. **These histories alone do not test coherent transport.** One could attach a different rotation within the admitted space after each pass, without changing any of these probabilities. Even a path phase alone is invisible to them. The coherent prediction requires the undisturbed projections.

## Calculation

Use $R_i=2P_i-I$. The two diagonal blocks of $R_j$ in the splitting of $R_i$ are $g_{ij} I,-g_{ij}I$. For the second block use that the off-diagonal block of $P_j$ times its adjoint is $c(1-c)I$. For $0<c<1$ it is invertible and the projection identity forces the lower block to be $(1-c)I$ for $P_j$. For $c=0,1$ use the ranks. Hence the [known reflection relation](../ProjectionGeometry/README.md) gives
$$
 \{R_i,R_j\}=2g_{ij}I .
$$
It follows that G is positive semidefinite, since a real linear combination of the reflections squares to the associated scalar quadratic form times the identity. Null combinations vanish. We can write the reflections as $\Gamma(a),\Gamma(b),\Gamma(c),\Gamma(d)$ with unit vectors of Gram matrix G and $\Gamma$ real-linear on their span. Products obey
$\Gamma(u)\Gamma(v)=u\cdot v\,I+K(u,v)$ with $K=[\Gamma(u),\Gamma(v)]/2$.

Work inside A. Put $u=b-(a\cdot b)a$, $v=c-(a\cdot c)a$, $w=d-(a\cdot d)a$. Single perpendicular factors swap the two A subspaces and vanish under compression. Pairs preserve them. The two actual loop amplitudes are
$$
 T_c=P_A P_B P_C P_A|_A
 =\tfrac14\big[(1+a\cdot b+a\cdot c+b\cdot c)I+K(u,v)\big],\qquad
 T_d=T_c\ \text{with }c\text{ replaced by }d .
$$
For $h=\|u\|^2>0$, remove components parallel to u from v and w to get $v',w'$. Then $K(u,v)=\Gamma(u)\Gamma(v')$. Moving the middle $\Gamma(u)$ past $\Gamma(v')$ gives
$$
 [T_c,T_d]=-\tfrac h8 K(v',w'),\quad
 K(v',w')^\dagger K(v',w')=(\|v'\|^2\|w'\|^2-(v'\cdot w')^2)I.
$$
The second identity follows by subtracting the scalar part of the product and multiplying by its adjoint. The parenthesis times h equals $\det G$ by orthogonal elimination of a and u. Each splitter contributes $1/\sqrt2$ to amplitude. Squaring the commutator divided by two gives the box. If $h=0$ both loops are scalar or blocked, with no division needed. The sum of powers at both exits is $c_{AB}^2 c_{AC} c_{BC} c_{AD} c_{BD}$, including the possibility of zero.

**Criterion for the whole family.** All closed projection paths based at A commute there if the settings span at most three real dimensions. Expand their products into factors parallel and perpendicular to a. Parallel factors can be moved to the end, and odd numbers of perpendicular factors vanish on compression. With at most two tangent directions every surviving product belongs to the span of the identity and a single quarter-turn made from two perpendicular unit factors. Conversely a family spanning at least four dimensions permits completing a to four independent members. The box supplies a nonzero comparison. This is a rank criterion for commuting loops. It leaves multiplicity, the choice of complex orientation and the physical action scale open.

## Why sending everything to one port can be worse

One can make the two products opposite, sending **all surviving light** to the difference output. Take every off-diagonal entry $-1/3$ except $g_{CD}=g_{DC}=1/3$. Then both scalar parts vanish and $v',w'$ are orthogonal. Each loop passes only $1/27$, leaving $1/729$ overall.

In fact for full reversal as operators with nonzero transmission, the two skew parts must be independent, since otherwise the loops commute. The skew part of their anticommutator then forces both scalar parts to vanish. Thus the three transmissions of each triangle sum to one. Their product is at most $1/27$ by the arithmetic-geometric mean inequality. The example is optimal for complete reversal, yet gives less useful light than the perpendicular setting. For the general bound use $\det G\le1$ for a unit Gram matrix.

## Implementation and attacks

The [script](twoloops.py) uses the five reflections $X\otimes I,Y\otimes I,Z\otimes X,Z\otimes Y,Z\otimes Z$ made from Pauli matrices. It propagates waves one projection at a time and measures the recombined norm. The prediction separately reads pair powers. It tests 1,400 random tuples in dimensions two to five of the setting vectors, a pure biased input, a direct sum with the conjugate, common basis changes, a blocked edge and all output strings of three schedules up to length nine. The largest random absolute discrepancy was below $10^{-16}$. Seed 68019, algebra tolerance $10^{-9}$. Grid refinement reduces the peak deficit from .0000427 to roundoff. These are numerical checks.

**One proposed test.** Use the four orthogonal settings. With 20,000 independent single-excitation preparations and ideal terminal binary readout, reject commuting loops if at least 40 difference-port detections occur. Count every launch, including all blocked trials. This test assumes an independently established absolute endpoint bias at most .0003. At the cut $q=1/512$, the binomial Chernoff bound $\exp[-N D_{\rm KL}(q\Vert p)]$ evaluated at .0003 and $1/256-.0003$ gives both risks below .000108. In 20,000 simulated batches per case all means agree within five standard errors. This is one primary comparison. Power measurements in a bright beam can test the same fraction with a separately calibrated error budget. They do not count photons.

Measure arm transmission, internal mode alignment, splitter balance, delay, coherence and dark background separately. Use identical loops in both arms and exchange paths. In the rank-three control with C equal to D and all other distinct pairs passing half, an extra $\pi/3$ in one arm yields the entire .00390625 signal. Complete loss of coherence gives .0078125 for both arrangements. Uncontrolled mismatch invalidates the comparison. A successful null test would constrain this multimode projection model with its calibrated preparation and transport. The [literature](twoloops-protocol.md) already establishes noncommuting gates and optical order interference. The point here is how little geometric information the ideal comparison needs.
