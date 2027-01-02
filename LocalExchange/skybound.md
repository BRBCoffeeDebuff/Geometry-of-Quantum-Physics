# 70R · Six lines bound the worst hidden direction

[Index](README.md) · [Prior work and test design](skybound-protocol.md) · [Program](skybound.py) · [Data](skybound-data.csv) · [Grid](skybound-grid.csv) · [Random profiles](skybound-random.csv) · [Tilt](skybound-tilt.csv) · [Trials](skybound-trials.csv) · [Replay](README.md#replay)

**Four lines can settle an exact question. With noise, six are worth using.** Take the six axes through opposite vertices of a regular icosahedron. For the transverse curvature defined in [70Q](fourrays.md), the largest value anywhere is at most four times the average over those lines. An explicit wave reaches four. No choice of angular weights improves the worst-case factor, even with infinitely many measurements. At least six lines are needed to attain it.

The factor four applies to the curvature trace. Turning noisy detector counts into a bound on individual frequencies costs further factors. The test is useful for a specified alternative even when a general error bound is loose.

![An extremal directional pattern and the effect of rotating it relative to four or six lines](skybound.png)

## Why the factor is four

Let P be any positive semidefinite Hermitian matrix whose entries are homogeneous quartics in three real coordinates, with $P(k)k=0$. Write $p(n)=\operatorname{tr}P(n)$ on the unit sphere and $\bar p$ for its uniform average. This includes the curvature matrix of [70Q](fourrays.md).

Fix a pole. Rotate the coordinates so it is the z axis and average P over rotations about this axis and reflections in planes containing it, transforming the tensor with the coordinates. This preserves the pole trace, the sky mean, positivity and transversality. Taking the real part also preserves those properties. At $n=(s,0,z)$ on the unit sphere put $x=z^2$. In the meridional and azimuthal directions the resulting two transverse entries have the forms
$$
 M=a x+b(1-x),\qquad
 A=a x^2+d x(1-x)+f(1-x)^2 .
$$
To see this before restriction to the sphere, the meridional two-by-two block kills $(s,z)$, so is a quadratic form times $(z,-s)(z,-s)^T$. This follows by polynomial divisibility in the two null equations. Symmetry makes that form even in s and z. The azimuthal entry is an even quartic. They agree at the pole. Positivity gives $a,b,f\ge0$ and $d\ge-2\sqrt{af}$.

The averages of $x,x^2,x(1-x),(1-x)^2$ are $1/3,1/5,2/15,8/15$. Thus
$$
 \bar p\ge a/3+a/5-4\sqrt{af}/15+8f/15
 = a/2+(8/15)(\sqrt f-\sqrt a/4)^2 .
$$
Since the pole trace is $2a$, this proves $p(n)\le4\bar p$ at every direction. The argument uses the matrix constraint, beyond the usual [scalar polynomial and antenna bounds](skybound-protocol.md).

## A wave attaining the bound

For unit pole u let $z=u\cdot k$, $l=u\times k$ and take
$$
 P_*(k)=z^2(|k|^2I-kk^T)+\frac{|k|^2-25z^2}{16}ll^T .
$$
On the unit sphere the two entries are x and $(5x-1)^2/16$. Both lie in [0,1]. The trace $p_*=(1+6x+25x^2)/16$ has maximum 2 and mean .5. This is attainable within the causal response class. In [70Q's two-speed construction](fourrays.md) assign slow weight $P_*/|k|^2$ and the rest to speed c. The same spherical integral proves locality. The curvature matrix is $(1-v^2/c^2)P_*$ for slow speed v. Thus the extremizer is a response allowed by the hypotheses.

## Why six lines, and why those six?

For any probability distribution of measurement directions, rotate the extremizer uniformly. The mean of its measured averages over rotations is .5, so some rotation gives at most .5. Since its peak is always 2, the worst ratio is at least four. To reach four the average must be exactly .5 for **every** pole by continuity.

Write $y=n\cdot u$. For this to hold, the average of $6y^2+25y^4$ must equal the sky average for all u. Homogenize the identity in u to degree four using $|u|^2$ and apply the three-dimensional Laplacian in u. The Laplacian of $|u|^2(n\cdot u)^2$ is $14(n\cdot u)^2+2|u|^2$ and that of $(n\cdot u)^4$ is $12(n\cdot u)^2$. Thus the second moments agree and substitution gives all fourth moments by polarization. Conversely these moments integrate every trace p exactly.

The space of homogeneous quadratics has dimension six. Fewer lines miss some nonzero quadratic, whose square would then have zero sampled mean and strictly positive sky mean. Six suffice. For $\phi=(1+\sqrt5)/2$ take the six normalized vectors obtained by cyclic permutation of $(0,1,\pm\phi)$ with equal weights. Signs of entire vectors do not matter for p. Odd mixed moments vanish by the signs and zero coordinates. The fourth powers average to $1/5$ and the pairwise squared products to $1/15$ using $\phi^2=1+\phi$. This recovers the classical icosahedral quadrature. The new question here is the minimax comparison for the transverse response. No priority claim.

## What if the instrument has four directions?

Take the four body diagonals of a cube. Symmetrize P over the full signed permutation group and take the real part. This preserves both the four-line mean and the uniform mean. With coordinates $x,y,z$, its 11 entry is
$$
 B(y^4+z^4)+B x^2(y^2+z^2)+D y^2z^2 .
$$
Indeed the axial $x^4$ coefficient is zero by transversality. The off-diagonal 12 entry has form $xy(E(x^2+y^2)+Fz^2)$ by symmetry. The null relation forces both B coefficients equal to $-E$. Nonnegativity at $(0,1,1)$ gives $D\ge-2B$ with $B\ge0$. Summing cyclic entries yields sky mean $(8B+D)/5$ and four-line mean $(4B+D)/3$. The former is at most $9/5$ times the latter. This step is sharp, as witnessed by summing the outer products of $k\times(0,z,y)$ and its two cyclic versions. The full peak guarantee is therefore at most $36/5$ times the tetrahedral mean. We have not proved that combined factor sharp. The pole example aligned to a coordinate axis already needs $72/13>4$. Dropping a single icosahedral line and pointing the same example there gives ratio 10 for the remaining five.

## From a measured mean to frequencies

Let e be the average real return across the six probes and their two polarizations at radius r and time $\pi/(2cr)$. In the notation of [70P](threedirections.md), $\bar p\le12e/\pi$ since each polarization return is at least $\pi/6$ times its curvature. At any direction and unit transverse polarization its curvature is at most the trace, hence at most $48e/\pi$. The temporal comparison and moment minorant of [70O](onequarter.md) give
$$
 E\left(\frac{\omega}{c|k|}-1\right)^2
 \le \frac{24\lceil r/|k|\rceil^2}{(1-1/\pi^2)(1-\pi/4)}e.
$$
Use an upper confidence bound on e. This general number can be large. The optimum proved here concerns angular coverage for the trace alone. In particular it assumes exact directions and the full local normalization. [Tilting one line](skybound-tilt.csv) can break the angular factor. A separate angular error budget is essential.

At $c=r=1,v=.5$ the slow fraction averaged across the six lines and both polarizations is .25 for any orientation of the extremizer. In a reference-arm measurement the ideal bright probability is .588388 instead of .5. Independently calibrate timing, angular weights, polarization gain, front and background. At gain .8 with absolute bias .005, reject the pure fast response at 2,610 or more bright events in 6,000 launches keeping all misses. The [one prospective test](skybound-protocol.md) gives worst false alarm $1.28\times10^{-6}$ and miss $8.35\times10^{-7}$ or less. These risks apply only to this pair.

[Simulation](skybound.py), seed 70018, compares direct matrices with the meridional formula, tests 500 rotated positive mixtures and checks the spherical moments, tetrahedral equality and omitted-line control to $10^{-9}$. Sky grids from 18 to 4,608 nodes illustrate why a sampled peak can be too low. Two sizes of independent polarization and count draws meet five standard errors. The results are model calculations shared by classical coherence and quantum projection. A physical basis for the normalization and static leading term is still needed.
