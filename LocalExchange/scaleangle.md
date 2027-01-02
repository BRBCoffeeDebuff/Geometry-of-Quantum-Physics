# 72P · When an angle controls calibration

[Index](README.md) · [Prior work and test design](scaleangle-protocol.md) · [Program](scaleangle.py) · [Data](scaleangle-data.csv) · [Covariance](scaleangle-scan.csv) · [Hidden directions](scaleangle-hidden.csv) · [Trials](scaleangle-trials.csv) · [Replay](README.md#replay)

**With imperfect meters, the angle matters.** Two lines meet only at the origin, yet a point far away can be close to both if the lines are almost parallel. The exact result about [two laboratories](commonvector.md) has the same limitation. A useful numerical test must quantify the angle or replace it with something measured.

There is a simpler option. Measure the covariance between the two local scores and independently check their amplitude errors. A small covariance then bounds the possible fluctuation of the common gain. This works with noisy reporting even when a raw correlation coefficient would be misleading.

![Nearly parallel local responses weaken the angle guarantee. A covariance bound remains usable with a calibrated amplitude error.](scaleangle.png)

## The geometric error budget

Use the real inner product given by the real part of the quantum inner product. Put $w=(V-I)\Omega$, so $\|w\|=\sqrt{m_2-1}$, the standard deviation of the squared gain. Let a and b be the centered local first-moment vectors from calibrated scores. Assume
$$
 \frac{\|w-a\|^2+\|w-b\|^2}{2}\le E^2.
$$
This controls vector error. A calibrated mean on one preparation alone does not supply E.

If the centered real local spaces have absolute cosine at most $c<1$, then
$$
 \|w\|\le E\sqrt{\frac{2}{1-c}} .
$$
Indeed let P and Q project onto them in the real Hilbert space. The synthesis map $(u,v)\mapsto u+v$ has squared norm at most $1+c$, by bounding the cross term. Its adjoint has the same norm, so $\|Pw\|^2+\|Qw\|^2\le(1+c)\|w\|^2$. Subtract from twice the squared length and use that distances to the spaces are at most the stated errors. This is the [classical projection norm estimate](scaleangle-protocol.md). It also works for just the two lines spanned by a and b, using their own cosine. Zero vectors need no normalization and give the corresponding one-space distance bound.

**Why a separation estimate is insufficient.** [71G](meterdistance.md) and [71I](realangle.md) bound the components after removing all spatially invariant vectors. The fluctuation w lies precisely in that removed space. Removing only the vacuum line in our present estimate leaves possible invariant directions. Substituting the earlier distance formula here would beg the question. Also, a measured pair with correlation .4 may coexist with a second pair at .998, as in the [independent pair control](scaleangle-hidden.csv). One pair need not determine the full angle.

## A version without an angle

Let $s=\operatorname{Re}\langle a,b\rangle$. For commuting product readouts in distinct laboratories this is the cross covariance of the reported scores. Write $m=(a+b)/2$ and $d=(a-b)/2$. Then
$$
 \|w-m\|^2+\|d\|^2\le E^2,\qquad \|m\|^2=s+\|d\|^2.
$$
Maximize $\sqrt{s+t}+\sqrt{E^2-t}$ over $\max(0,-s)\le t\le E^2$. The maximum occurs at $t=(E^2-s)/2$ if nonnegative and at zero otherwise. Hence
$$
 \|w\|\le
 \begin{cases}
 \sqrt{2(s+E^2)} & -E^2\le s\le E^2,\\
 \sqrt s+E & s\ge E^2 .
 \end{cases}
$$
A covariance below $-E^2$ contradicts the error premise. Both branches are sharp for vectors alone. Take m and d perpendicular with the indicated lengths, and place w along m as far away as the error allows. At $s=-E^2$ take $m=w=0$. Use upper confidence bounds on both covariance and E, including a joint allowance for systematic error. For example $s\le0$ and $E\le.02$ give standard deviation at most .02829. The inequality does not assert that every saturating geometry is a physical field model.

### What could supply E?

For a bounded approximation $X',Y'$ to [72O's field pair](commonvector.md), define $R_X=\|X'\|$, $\varepsilon_Y=\|(Y'-Y)\Omega\|$, $\eta_{X|Y}=\|(X'-X)Y\Omega\|$ and their counterparts. If the product and commutator are in the apparatus algebra then
$$
 \left\|\left(\frac{[X',Y']}{i\gamma}-V\right)\Omega\right\|
 \le \frac{R_X\varepsilon_Y+R_Y\varepsilon_X+\eta_{X|Y}+\eta_{Y|X}}{|\gamma|}.
$$
Expand each product on the vacuum, acting with the bounded factor on the error. Centering can only reduce the vector distance. This estimate needs calibrated transition amplitudes on crossed inputs as well as the vacuum, control of the cutoff and a nonzero known bracket. Large pointer cutoffs can magnify tiny vacuum errors. A measured implementation of the Hermitian commutator score is a separate premise. The exact weak convergence argument of 72O does not by itself bound any finite calibration error.

## Counterexamples and finite check

Let A and B be fair signs with mismatch e in $(0,1/2]$. Their individual centered spaces are lines with cosine $1-2e$. All four joint values have positive probability, so the local algebras share only constants and the state is faithful. Choose w as the normalized sum of the signs, and a,b its projections onto them. Then $\|w\|=1$ and $E=\sqrt e$, saturating the angle bound. As e tends to zero there is no uniform stability. The example concerns the geometry, without requiring $1+w$ to be a nonnegative gain. At e exactly zero the shared bit is accessible.

If both signs suffer independent ten percent flips, the observed correlation is multiplied by .64. Both first-moment vectors shrink by .8, so their normalized angle is unchanged. Substituting the smaller observed correlation into the angle bound while keeping the original line errors at $e=.1$ would falsely force a unit vector to have norm below .7. Calibrate effect norms or use the covariance formula with the actual score errors. A raw pointer second moment includes its own noise.

The program checks the projection formula by diagonalization, random directions, a scan of both covariance branches and held-out mismatch probabilities. At e=.1 the 20,000 simulated clean pairs gave .1011 mismatch, rising to .24235 with reporting noise (seed 72016). For the single clean decision reject e at most .05 above .075. Under independent trials and at most .01 absolute bias the Hoeffding risks under the null and e=.1 are each at most $e^{-9}$. Check flips, bias and omitted reports independently. These measurements would test a bit correlation. No estimate on all possible field operations follows.

**Decision.** Use covariance when vector errors are independently known. A more direct bounded probe could avoid the growing cutoff factors. A loop of two phase-space displacements is a candidate, provided its phase and conversion from field strength are physically justified.
