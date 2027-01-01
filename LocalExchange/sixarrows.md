# 80M · Six preparations and a moving analyzer

[Index](README.md) · [Prior work and test design](sixarrows-protocol.md) · [Program](sixarrows.py) · [Data](sixarrows-data.csv) · [Null functions](sixarrows-grid.csv) · [Indistinguishable rules](sixarrows-trials.csv) · [Design](sixarrows-risk.csv) · [Replay](README.md#replay)

**Six starting directions are enough if we change the question at the end.** Pick a coordinate axis and its sign at random. Prepare the corresponding pure state. Let the device finish. Then choose the last analyzer by picking a point uniformly on a flat disk and lifting it onto the hemisphere facing the preparation. Record the sign.

For the arrow model this one count recovers a particular average displacement. It works even when the device implements a nonlinear rule. Three independent pairs of opposite preparations are necessary for a universal determination from the final sign table. Four corners of a regular tetrahedron cannot substitute, even with every possible final direction available.

![The randomized test follows the separately sampled target even for a cone and a twist. Pairs of indistinguishable rules give differing displacements for restricted tests.](sixarrows.png)

## A worked case

Take the intermediate device to be a projective measurement along the north axis $a$ with its result ignored. An input $s$ leaves the qubit with Bloch vector $(s\cdot a)a$. The randomized final axis $b$ has mean $2s/3$. Thus the usual quantum prediction is

$$
 E Z=E[(s\cdot a)(a\cdot b)]=2/9,\qquad P(Z=-)=7/18.
$$

The six directions have second moment $I/3$, so rotating all of them together does not matter. Without an intervention the sign mean is $2/3$. A different hidden device from [80L](returncost.md) sends the arrow to a ring .1 radian from its selected pole. On the six matched tests in the original coordinate frame the projection and the ring agree. Under this new test the ring gives $E Z=\cos(.1)/3$ or about .332, distinct from .222. The corresponding negative rates differ by about **5.47 percentage points**. This tests a particular alternative to the projective instrument.

## What the count measures

Let $\sigma$ denote uniform probability area. Keep the cosine preparation $f_s(x)=4(s\cdot x)_+$ relative to $\sigma$, a fixed transition $K(x,dx')$ independent of the label given $x$, and response $Z=\operatorname{sgn}(b\cdot x')$. Let $m(x)=E[x'\mid x]$. Define the reference dot product and chord cost by

$$
 M=\int x\cdot m(x)\,d\sigma(x),\qquad C=2-2M .
$$

The integration is for a **uniform incoming arrow** passed through this same device. The actual six-preparation mixture is generally nonuniform. Its own mean squared chord can be different.

The disk construction means $b$ has density $f_s$ independently of the arrow conditional on $s$. Consequently $E[Z\mid s,x']=s\cdot x'$ by the [hemisphere integral](../Receivers/hemisphere-proof.md). At the six signed coordinate directions,

$$
 E Z=\int \left[\tfrac16\sum_s f_s(x)s\right]\cdot m(x)\,d\sigma(x)
 =\tfrac23 M,\qquad \boxed{C=2-3E Z}.
$$

Opposite preparations cancel the absolute-value pieces because $f_s-f_{-s}=4s\cdot x$. The projected example therefore gives $C=4/3$ and the [same 52.71° minimum mean angle](returncost.md) for the reference ensemble. For the ring, $m(x)=\cos(.1)\operatorname{sgn}(a\cdot x)a$ and $M=\cos(.1)/2$. No quantum linearity has been used in these identities.

## Exactly which finite preparation menus suffice?

**Theorem.** For arbitrary such kernels, the full final sign tables at a finite list of pure inputs identify $C$ for every kernel if and only if the axes present in both signs span three dimensions. We allow arbitrary processing of ideal probabilities. Only the last sign is observed. The order of the quantifiers matters. Some particular data could provide more information under further restrictions.

1. Let $V$ be the real span of the input densities in $L^2(\sigma)$. The ideal table for an input $s$ gives $\int f_s(x)m(x)\,d\sigma(x)$, because averaging the final sign times $2b$ over uniform $b$ gives $x'$ for each fixed output. Thus it suffices that each coordinate $x_j$ belongs to $V$. Three linearly independent opposite pairs achieve this. Orthogonality is convenient for the simple binary count above.
2. If a coordinate $x_j$ lies outside $V$, subtract its orthogonal projection onto $V$ and normalize the resulting function $h$ to supremum one. It is continuous and bounded. Then $\int f_s h\,d\sigma=0$ for every listed input, while $\int x_j h\,d\sigma>0$. Consider two normalized nonnegative transition densities relative to $\sigma(dx')$,
   $$
   1\ \pm\ h(x)\operatorname{sgn}(x'_j).
   $$
   The output distribution is uniform for every listed input for either choice. However $m(x)=\pm h(x)e_j/2$, and the chord costs differ by $2\int x_j h\,d\sigma$. No processing of their identical data resolves that difference.
3. Which linear functions belong to $V$? Equality almost everywhere of the continuous functions gives equality everywhere and positive homogeneity extends it to all of $\mathbb R^3$. Group repeated directions. At a generic point on each plane $s\cdot x=0$ away from the other planes the normal derivative of a linear function cannot jump. Thus the coefficients of $(s\cdot x)_+$ and $(-s\cdot x)_+$ must sum to zero. Any unpaired direction has zero coefficient. The surviving terms give precisely the linear forms from paired axes. This is the familiar [slope-change argument](sixarrows-protocol.md).

This proves both directions and the minimum of six distinct inputs. In particular the four tetrahedral states, sufficient for ordinary linear qubit process tomography with suitable measurements, can fail in this larger class.

## Explicit counterexamples

For tetrahedral $s=(\pm1,\pm1,\pm1)/\sqrt3$ with positive product, choose $j=3$ and

$$
 h(x)=\frac{x_3-(8/\sqrt3)x_1x_2}{1+4/\sqrt3}.
$$

Indeed $E_{\mu_s}x=2s/3$ and $E_{\mu_s}xx^T=(I+ss^T)/4$ by integrating the axial height with density $2t$. These make $E_{\mu_s}h=0$. The two costs differ by $2/[3(1+4/\sqrt3)]=.201446$. For the six axial states with the south pole removed, take $h=1_{\{x_3<0\}}(x_3+4/(3\pi))$. Equatorial inputs have mean absolute vertical height $4/(3\pi)$ and are symmetric across the equator. The north input has no support below it. The separation is $1/3-2/(3\pi)=.121127$.

**The last setting has a different role.** No fixed finite list of final axes identifies $C$ exactly for arbitrary kernels, even with all preparations. Take distinct $u,v$ in one open sign cell. One rule returns $\operatorname{sgn}[(u-v)\cdot x]u$, the other uses the same sign times $v$. Every listed answer agrees for each $x$. The two chord costs differ by $\|u-v\|$ since $2E_\sigma|(u-v)\cdot x|=\|u-v\|$. The simulation uses $(3,1,1)$ and $(1,3,1)$ normalized, with six axial final settings.

## Reproduction and calibration

Run `python3 -B LocalExchange/sixarrows.py` in the [replay environment](README.md#replay), seed 80013. With 270,000 draws per model and frame the randomized signs agreed with two thirds of the separate reference mean dot product within .0031. The base projected sign was .220489 versus .223593 by a conventional spinor calculation, target $2/9$. Individual sign standard errors are in the data. The nonlinear control twists longitude by $4x_3^3+1.5x_1$ radians. Independent quadrature for the two null functions used 4,096 to 1,048,576 points, reducing maximum absolute input residuals below $3.2\times10^{-9}$. These are quadrature checks, not trials.

One prospective test counts all 40,000 launches, treating unresolved outcomes separately and outside the negative count. Reject a 45° mean-angle cap for the uniform reference at 14,920 or more negatives. The [angular inequality](returncost.md) gives $M\ge1-\pi/(4c)$ under the cap with $c=1.38005014\ldots$. If total probability bias is at most .008, the highest null rate is .364370 and the lowest projective rate .380889. The binomial false rejection bound is .000175 and the miss bound .000561. This presumes independent trials and preselected controls. No apparatus has been calibrated.

Audit the six source orientations, their weights, intervention timing and isolation, the disk generator, final axis, detector confusion, losses and unresolved fraction. For example, a final-axis chord error at most $\delta$ changes a sign only within a band $|b\cdot x'|\le\delta$ under the ideal draw. Its probability is at most $2\delta$ by pairing antipodes under the cosine law. Input misorientation of chord $\eta$ contributes at most $\eta/2$ by [80L](returncost.md) if the same kernel is used and the programmed final distribution is unchanged. Include such errors in the budget.

**Decision.** Antipodal pairs explain exactly what the preparation stage has to control for this cost. The randomization burden shifts to the last analyzer. No such hardware burden is required for ordinary six-state fidelity on a linear channel. The single-arrow and isolation assumptions still do the physical work. Next quantify what an extra memory of the preparation can buy.
